"""Relevé des offres d'une pépinière pour les plantes de la BDD.

Exemple : python run.py --ids P006,P007,P013,P084,P116
"""
import argparse
import datetime as dt
import json
import logging
import os
import subprocess
import sys

import config
from core import baisses, chutes, doublons_prix
from core.bdd import lire_plantes
from core.export import ecrire_tsv
from core.http import Bloque


def _adaptateurs():
    """Tout fichier adapters/<nom>.py est un adaptateur : rien à déclarer ici (évite les conflits entre branches)."""
    dossier = os.path.join(os.path.dirname(os.path.abspath(__file__)), "adapters")
    return {f[:-3]: f"adapters.{f[:-3]}" for f in sorted(os.listdir(dossier))
            if f.endswith(".py") and not f.startswith("_")}


ADAPTATEURS = _adaptateurs()


def journal(silencieux=False):
    os.makedirs(config.DOSSIER_LOGS, exist_ok=True)
    fichier = os.path.join(config.DOSSIER_LOGS, f"releve_{dt.datetime.now():%Y-%m-%d_%H%M%S}.log")
    ecran = logging.StreamHandler()
    if silencieux:  # à l'écran : seulement avertissements et erreurs ; tout le détail reste dans logs/
        ecran.setLevel(logging.WARNING)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=[logging.FileHandler(fichier, encoding="utf-8"), ecran])
    return fichier


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pepiniere", default="promessedefleurs", choices=ADAPTATEURS)
    ap.add_argument("--ids", default="", help="IDs séparés par des virgules (défaut : toutes les plantes du CSV)")
    ap.add_argument("--plantes", default=config.FICHIER_PLANTES)
    ap.add_argument("--sortie", default=None, help="défaut : offres_<pepiniere>_test.tsv")
    ap.add_argument("--releve", default=None,
                    help="identifiant du relevé (ex. PLF-2026-11-06-A4) : écrit releves/<ID>.tsv et releves/<ID>.json "
                         "pour le bouton « Importer un relevé » de la Sheet")
    ap.add_argument("--par", default="Claude A", help="qui fait le relevé (pour le registre)")
    ap.add_argument("--remarques", default="", help="remarques pour le registre")
    ap.add_argument("--silencieux", action="store_true", help="n'afficher que les avertissements et erreurs")
    args = ap.parse_args()

    if args.releve:
        os.makedirs("releves", exist_ok=True)
        args.sortie = os.path.join("releves", f"{args.releve}.tsv")
    args.sortie = args.sortie or f"offres_{args.pepiniere}_test.tsv"
    fichier_log = journal(args.silencieux)
    log = logging.getLogger("scraper")
    ids = [x.strip() for x in args.ids.split(",") if x.strip()]
    plantes = lire_plantes(args.plantes, ids or None, config.FICHIER_EQUIVALENCES, config.FICHIER_EQUIVALENCES_LATIN)
    manquants = set(ids) - {p.id for p in plantes}
    if manquants:
        log.warning("IDs absents du fichier plantes : %s", ", ".join(sorted(manquants)))

    module = __import__(ADAPTATEURS[args.pepiniere], fromlist=["Adaptateur"])
    aujourdhui = dt.date.today().strftime("%d/%m/%Y")
    offres, anomalies, en_erreur = [], [], []
    # Garde-fou (01/12/2026) : baisse de plus de moitié depuis le relevé précédent -> page relue avant d'écrire
    anciens = baisses.precedents(getattr(module, "PREFIXE", ""), args.releve, ids={p.id for p in plantes})
    relecteur, nb_baisses, nb_doublons = [], 0, 0

    def relire(plante):
        if not relecteur:  # second adaptateur, sans les pages gardées en mémoire par le premier
            relecteur.append(module.Adaptateur())
        if isinstance(getattr(relecteur[0], "pages", None), dict):
            relecteur[0].pages.clear()
        # mêmes offres qu'au premier passage : sinon le prix de la jumelle retirée passerait pour le prix relu
        return doublons_prix.garder_moins_chere(relecteur[0].releve(plante, aujourdhui)[0])[0]

    try:
        ad = module.Adaptateur()
        for p in plantes:
            try:
                o, a = ad.releve(p, aujourdhui)
                o, a2 = hors_plante(p, o, adresse=not getattr(module, "TITRE_CONTROLE", False))
                # Même offre à deux prix : avant le contrôle des baisses, qui reconnaît une offre à son libellé
                o, doubles = doublons_prix.garder_moins_chere(o)
                a = a + a2 + [(x.lien, doublons_prix.raison(x, g)) for x, g in doubles]
                o, n = baisses.verifier(o, anciens, lambda: relire(p))
                nb_baisses += n
                nb_doublons += len(doubles)
                for x, g in doubles:
                    log.warning("%s %s : %s", p.id, x.lien, doublons_prix.raison(x, g))
            except Bloque:
                raise
            except Exception as e:
                # Erreur propre à une plante (page en erreur 500, fiche inattendue...) : le lot continue ;
                # la plante est retirée du relevé, ses anciennes lignes restent donc dans Offres.
                log.warning("ERREUR sur %s (%s) : %r ; plante non relevée", p.id, p.nom_latin, e)
                en_erreur.append((p.id, nature_erreur(e)))
                anomalies.append((p.id, "", f"Plante non relevée : {e.__class__.__name__} {e}"[:300]))
                continue
            offres += o
            anomalies += [(p.id, url, raison) for url, raison in a]
    except Bloque as e:
        log.error("ARRÊT : le site bloque l'accès (%s). Aucun contournement tenté.", e)
        ecrire_tsv(args.sortie, [] if args.releve else offres)
        if e.temporaire and args.releve:
            # 429/503 resté après les pauses (core/http.py) : code 3, sans fiche « Échec » ; outils/actualiser.sh
            # reporte le lot à l'étape suivante, et ne le déclare en échec que s'il est refusé une seconde fois.
            log.error("Refus temporaire persistant : lot à reprendre plus tard (code 3).")
            sys.exit(3)
        if args.releve:
            # Trace de l'échec pour l'onglet Relevés (01/12/2026) : fiche sans aucune offre (rien n'est remplacé dans
            # Offres), Résultat « Échec ». Le relevé manuel (outils/lot.sh) ne la commite pas ; le relevé automatique
            # (outils/actualiser.sh) la transmet à la Sheet avec les lots réussis.
            args.remarques = (args.remarques + " " if args.remarques else "") + "Lot arrêté : le site bloque l'accès."
            ecrire_fiche_releve(args, module, [], [], resultat="Échec",
                                erreurs=f"{e} ; lot arrêté, {len(plantes)} plante(s) non relevée(s)"
                                        + (f" ({plantes[0].id} à {plantes[-1].id})" if plantes else ""))
        sys.exit(2)

    plantes, offres, panne = garde_chute(args, getattr(module, "PREFIXE", ""), plantes, offres, {p for p, _ in en_erreur}, anomalies)
    ecrire_tsv(args.sortie, offres)
    with open(os.path.splitext(args.sortie)[0] + "_anomalies.tsv", "w", encoding="utf-8") as f:
        f.write("ID\tURL\tRaison\n")
        for a in anomalies:
            f.write("\t".join(a) + "\n")
    log.info("%d ligne(s) écrite(s) dans %s ; %d anomalie(s) ; %d requête(s) ; journal : %s",
             len(offres), args.sortie, len(anomalies), ad.http.nb_requetes, fichier_log)
    if nb_doublons:
        log.warning("%d offre(s) retirée(s) : même libellé, autre prix sur la même page (détail ci-dessus et dans _anomalies.tsv)", nb_doublons)
        args.remarques = (args.remarques + " " if args.remarques else "") + \
            f"{nb_doublons} offre(s) au même libellé retirée(s), la moins chère gardée."
    if nb_baisses:
        log.warning("%d offre(s) en baisse de plus de moitié : pages relues (voir Notes)", nb_baisses)
        args.remarques = (args.remarques + " " if args.remarques else "") + \
            f"{nb_baisses} offre(s) en baisse de plus de moitié, pages relues (voir Notes)."
    ids_erreur = [pid for pid, _ in en_erreur]
    if en_erreur:
        log.warning("Plantes en erreur, non relevées (anciennes lignes gardées) : %s", ", ".join(ids_erreur))
        plantes = [p for p in plantes if p.id not in ids_erreur]
        args.remarques = (args.remarques + " " if args.remarques else "") + \
            "Non relevées (erreur, à relancer) : " + ", ".join(ids_erreur) + "."
    if args.releve:
        ecrire_fiche_releve(args, module, plantes, offres, resultat="Partiel" if en_erreur or panne else "Complet",
                            erreurs=" ; ".join(x for x in [panne, erreurs_texte(en_erreur)] if x))


def garde_chute(args, prefixe, plantes, offres, en_erreur=(), anomalies=()):
    """Panne silencieuse (core/chutes.py) : rend (plantes, offres, texte de la panne ou ""). Les plantes dont toutes les offres
    ont disparu d'un coup sont retirées du relevé, l'import garde donc leurs anciennes offres. Une plante vidée exprès (mélange, autre
    plante…) y reste : l'import retire ses offres. Relevés d'essai non concernés."""
    if not args.releve or "-ESSAI" in args.releve:
        return plantes, offres, ""
    apres = {p.id: 0 for p in plantes if p.id not in en_erreur}
    for o in offres:
        apres[o.id] = apres.get(o.id, 0) + chutes.est_offre(o.lien, o.prix, o.disponibilite)
    pages = {}
    avant = chutes.precedents(prefixe, args.releve, ids=set(apres), depuis=chutes.acceptee_depuis(prefixe), pages=pages)
    chute = chutes.juger(avant, apres, chutes.ecartees_expres(pages, anomalies))
    if chute.voulues:
        args.remarques = (args.remarques + " " if args.remarques else "") + \
            f"Offres retirées exprès (mélange, groupe ou autre plante) : {', '.join(chute.voulues)}."
    if not (chute.panne or chute.baisse):
        return plantes, offres, ""
    texte = chute.texte()
    logging.getLogger("scraper").warning("%s : %s", args.releve, texte)
    if os.environ.get("GITHUB_ACTIONS"):   # visible en tête du run et dans son résumé
        print(f"::warning title=Offres disparues::{args.releve} : {texte}", flush=True)
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                f.write(f"- ⚠️ **{args.releve}** : {texte}\n")
    if not chute.panne:
        args.remarques = (args.remarques + " " if args.remarques else "") + texte + "."
        return plantes, offres, ""
    perdues = set(chute.perdues)
    return [p for p in plantes if p.id not in perdues], [o for o in offres if o.id not in perdues], texte


def melange_ecarte(o, adresse=True):
    """Mot qui fait de l'offre un mélange de couleurs ou de variétés (M.est_ecarte), d'après la variété, les titres notés par
    l'adaptateur (« … », Vendu sous, Variété trouvée) et la fin de l'adresse, sinon None. « Mélange » seul comme variété
    ne suffit pas : des adaptateurs l'écrivent aussi pour un kit ou un nom de gamme."""
    import re
    from core import matching as M
    from core.formatting import TYPE_GRAINES, type_produit_de
    textes = [o.variete] + re.findall(r"« (.*?) »", o.notes) + \
        re.findall(r"(?:Vendu sous|Variété trouvée) : ([^;(]*)", o.notes)
    textes = [t for t in textes if M.norm(t) != "melange"]
    if adresse:
        textes.append(re.sub(r"\.html?$", "", re.sub(r"[?#].*$", "", o.lien).rstrip("/").rsplit("/", 1)[-1]))
    return M.est_ecarte(*textes, graines=type_produit_de(o.contenant, o.notes, o.variete, o.lien) == TYPE_GRAINES,
                        plante=f"{o.plante} {o.nom_latin}")


def hors_plante(plante, offres, adresse=True):
    """Filet (04/12/2026) : retire les offres qu'une règle de data/hors_plante.csv range dans une autre plante
    (nom latin faux sur le site de la pépinière), quel que soit le chemin pris par l'adaptateur.
    Retire aussi les mélanges de couleurs ou de variétés (décision du propriétaire, 22/12/2026). adresse=False : l'adaptateur
    (TITRE_CONTROLE = True) a déjà jugé le vrai titre du produit, l'adresse, parfois ancienne, n'est pas relue."""
    from dataclasses import replace
    from core import matching as M
    garde, anomalies = [], []
    for o in offres:
        r = M.hors_plante(plante.id, [o.variete, o.nom_latin, o.lien]) if o.lien else None
        if r:
            vers, _, raison = r
            anomalies.append((o.lien, f"Écarté de {plante.id} ({raison})" + (f" : relevé sous {vers}" if vers else "")))
            continue
        m = melange_ecarte(o, adresse) if o.lien else None
        if m:
            anomalies.append((o.lien, f"Mélange de couleurs ou de variétés (« {m} ») : aucun prix relevé"))
        else:
            garde.append(o)
    if offres and not garde:   # plus aucune offre : ligne « Non trouvé », comme l'adaptateur
        o = offres[0]
        garde = [replace(o, variete="", lien="", prix="", contenant="", disponibilite="", frais_port="",
                         lien_affilie="", statut="À vérifier", notes="Non trouvé", nom_latin=plante.nom_latin,
                         hauteur_forme="", lot="", expedie_de="", quantite="", type_produit="")]
    return garde, anomalies


def nature_erreur(e):
    """Code court d'une erreur de plante : « HTTP 500 » si la page a répondu en erreur, sinon le type d'erreur."""
    reponse = getattr(e, "response", None)
    if getattr(reponse, "status_code", None):
        return f"HTTP {reponse.status_code}"
    import re
    m = re.search(r"\b(4\d\d|5\d\d) (?:Client|Server) Error", str(e))
    return f"HTTP {m.group(1)}" if m else e.__class__.__name__


def erreurs_texte(en_erreur):
    """[(P109, "HTTP 500"), (P110, "HTTP 500"), (P118, "ReadTimeout")] -> « HTTP 500 : P109, P110 ; ReadTimeout : P118 »
    (colonne Erreurs de l'onglet Relevés)."""
    par_code = {}
    for pid, code in en_erreur:
        par_code.setdefault(code, []).append(pid)
    return " ; ".join(f"{code} : {', '.join(ids)}" for code, ids in par_code.items())


def ecrire_fiche_releve(args, module, plantes, offres, resultat="", erreurs=""):
    """Fiche lue par le bouton d'import de la Sheet (Apps Script)."""
    try:
        branche = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True,
                                 text=True, check=True).stdout.strip()
    except Exception:
        branche = ""
    fiche = {
        "releve": args.releve,
        "pepiniere": getattr(module, "NOM", args.pepiniere),
        "date": dt.date.today().strftime("%d/%m/%Y"),
        "par": args.par,
        "plantes": [p.id for p in plantes],
        "nb_lignes": len(offres),
        "fichier": args.sortie.replace(os.sep, "/"),
        "branche": branche,
        "remarques": args.remarques,
        # Onglet Relevés, colonnes Résultat et Erreurs (01/12/2026, page /admin/comparateur/ du site) :
        # Complet, Partiel (des plantes en erreur, anciennes lignes gardées) ou Échec (site bloqué, rien d'importé)
        "resultat": resultat,
        "erreurs": erreurs,
    }
    with open(os.path.join("releves", f"{args.releve}.json"), "w", encoding="utf-8") as f:
        json.dump(fiche, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
