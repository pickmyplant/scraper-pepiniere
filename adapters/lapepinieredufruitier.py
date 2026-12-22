"""Adaptateur La Pépinière du Fruitier (https://lapepinieredufruitier.fr, WooCommerce, arbres fruitiers
et petits fruits ; à ne pas confondre avec La Pépinière des Fruitiers, PFR).

Étude du 12/12/2026 : robots.txt n'interdit que le panier et l'administration ; l'API Store publique de
WooCommerce (/wp-json/wc/store/v1/products, 100 fiches par page, environ 614 fiches) donne tout le
catalogue en 7 requêtes (index mis en cache 1 jour). Titres « Abricotier ‘Bergeron’ » (nom commun + variété
entre guillemets) ou « Bouleau – Betula pendula » ; nom latin parfois en italique dans la description.
Déclinaisons (forme de l'arbre x porte-greffe, pot, âge…) : lues par lots de 40 fiches avec
?type=variation&parent[]=… (prix et stock de chaque combinaison), sans ouvrir les pages.
Une ligne par déclinaison en stock ; le porte-greffe va en note, et dans « Hauteur ou forme » quand une même taille
est vendue sur plusieurs porte-greffes à des prix différents (distinguer_greffes). Les arbres sans contenant dans le libellé
(scion, basse-, demi-, haute-tige) sont vendus en racines nues (page « Livraison et commande des arbres »).
Catégories écartées : porte-greffes vendus seuls, accessoires, carte cadeau, pluots (« Prunier X … »).
"""
import datetime as dt
import glob
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "La Pépinière du Fruitier"
PREFIXE = "LPF"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://lapepinieredufruitier.fr"
API = BASE + "/wp-json/wc/store/v1/products"
DUREE_CACHE_JOURS = 1
PAR_LOT = 40  # fiches par requête de déclinaisons
CATEGORIES_EXCLUES = {"porte-greffe", "accessoires-de-larbre", "pluots-hybrides-prunus"}  # pluots : hybrides sans fiche BDD
# Nom commun suivi d'un qualificatif d'une autre espèce (« Cerisier japonais » = Prunus serrulata)
# (texte normalisé par M.norm) ; « Prunier X ‘Splash’ » = pluot (hybride), « Pommier pollinisateur » = Malus d'ornement
AUTRE_ESPECE = re.compile(r"^(?:japonais|du japon|de chine|de virginie|du canada|a fleurs?|d ?ornement|"
                          r"sauvage|des osages|a miel|pollinisateur|rustique|x)\b")
LOT = re.compile(r"^(?:lot|pack|collection)\b|\blot de\b", re.I)


def _texte(x):
    t = html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))
    return re.sub(r"\s+", " ", t).replace("\xa0", " ").strip()


def _prix(p):
    """Montants de l'API (en centimes) -> (« 29.00 », prix barré ou « »)."""
    pr = p.get("prices") or {}
    try:
        d = 10 ** int(pr.get("currency_minor_unit", 2))
        v = int(pr.get("price") or 0) / d
        r = int(pr.get("regular_price") or 0) / d
    except (TypeError, ValueError):
        return "", ""
    return (f"{v:.2f}" if v else ""), (f"{r:.2f}" if r > v + 0.005 else "")


def _hauteur(txt):
    """« Scion ~ 1 à 2m. » -> « 1-2 m » ; « Jeune plant 40-60cm » -> « 40-60 cm » ; « ~1m40 » -> « 1,4 m »."""
    m = re.search(r"(?i)(?<!tronc )(?<![\d,.])(\d+(?:[.,]\d+)?)\s*(m|cm)?\s*(?:à|-)\s*(\d+(?:[.,]\d+)?)\s*(m|cm)\b", txt)
    if m and not re.search(r"(?i)tronc\s*$", txt[:m.start()]):
        return f"{m.group(1)}-{m.group(3)} {m.group(4)}".replace(".", ",")
    m = re.search(r"~\s*(\d)m(\d{2})\b", txt)
    if m:
        return f"{m.group(1)},{m.group(2).rstrip('0') or '0'} m".replace(",0 m", " m")
    m = re.search(r"(?i)(?:~|environ)\s*(\d+)\s*cm\b", txt)
    if m:
        return f"{m.group(1)} cm"
    return ""


def _format(txt):
    """(contenant, hauteur, forme, racines nues par défaut) d'après le libellé d'une déclinaison."""
    cont = contenant(txt)
    m = re.search(r"(?i)\bpot\s*(?:de\s*)?([\d.,]+)\s*l\b", txt)
    if m and not cont.startswith("Pot "):
        cont = f"Pot {m.group(1).replace('.', ',')} L"
    f = forme(txt) or ""
    if not f and re.search(r"(?i)\bbaliveau\b", txt):
        f = "Baliveau"
    if not f and re.search(r"(?i)\btouffe\b", txt):
        f = "Touffe"
    defaut = False
    if not cont and re.search(r"(?i)\b(scion|tige|baliveau)\b", txt):
        cont, defaut = "Racines nues", True
    return cont, _hauteur(txt), f, defaut


def _nom_greffe(valeur):
    """« GiselA 5, taille adulte 2,5m. » -> « GiselA 5 » ; « Scion racine nue greffé sur D. lotus » -> « D. lotus »."""
    v = re.sub(r"(?i)^.*\bgreff[ée]e?\s+sur\s+", "", valeur or "")
    return re.split(r"\s*[,(]", v.strip(), maxsplit=1)[0].strip(" .")


def distinguer_greffes(lignes):
    """lignes : [(offre, porte-greffe)] de toutes les déclinaisons d'une fiche, ruptures comprises (le libellé ne change
    donc pas quand une déclinaison passe en rupture). Même arbre, même taille, plusieurs porte-greffes, chacun à son prix
    (« Franc » 19,50 €, « GiselA 5 » 22 €) : le porte-greffe est ajouté à la taille, « 1-2 m, greffé sur GiselA 5 »
    (22/12/2026 : 36 offres passaient pour un même produit à deux prix)."""
    formats = [(o.contenant, o.hauteur_forme) for o, _ in lignes]
    greffes = {}
    for f, (_, g) in zip(formats, lignes):
        greffes.setdefault(f, set()).add(g)
    for f, (o, g) in zip(formats, lignes):
        if g and len(greffes[f]) > 1:
            o.hauteur_forme = f"{o.hauteur_forme}, greffé sur {g}" if o.hauteur_forme else f"Greffé sur {g}"


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lapepinieredufruitier", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.declinaisons = {}  # id de la fiche -> [déclinaisons]

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS - 1)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_lpf_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for n in range(1, 100):
            lot = self.http.get(f"{API}?per_page=100&page={n}").json()
            if not lot:
                break
            for p in lot:
                produits.append({
                    "id": p["id"], "type": p.get("type"), "titre": _texte(p.get("name")),
                    "url": p.get("permalink"), "court": _texte(p.get("short_description")),
                    "texte": _texte(p.get("description"))[:5000],
                    "categories": [c.get("slug") or "" for c in p.get("categories") or []],
                    "prix": _prix(p), "stock": bool(p.get("is_in_stock")),
                    "achetable": bool(p.get("is_purchasable")),
                    "variable": bool(p.get("variations")),
                })
            if len(lot) < 100:
                break
        f = os.path.join(config.DOSSIER_CACHE, f"index_lpf_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def _noms(self, plante):
        return sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)

    @staticmethod
    def _en_tete(titre_norm, nom):
        """Nom commun en tête du titre (« Pêcher ‘Pêche de Vigne’ » n'est pas une vigne)."""
        n = M.norm(nom)
        return bool(n) and (titre_norm == n or titre_norm.startswith(n + " "))

    def candidats(self, plante):
        noms = self._noms(plante)
        res = []
        for p in self._index():
            if set(p["categories"]) & CATEGORIES_EXCLUES or "carte cadeau" in p["titre"].lower():
                continue
            tn = M.norm(p["titre"])
            if (any(self._en_tete(tn, n) for n in noms)
                    or any(M.contient(M.norm(f"{p['titre']} {p['court']} {p['texte']}"), n)
                           for n in M.noms_latins(plante))):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def _charger_declinaisons(self, fiches):
        """Prix et stock de toutes les déclinaisons des fiches, PAR_LOT fiches par requête."""
        ids = [p["id"] for p in fiches if p["variable"] and p["id"] not in self.declinaisons]
        for i in range(0, len(ids), PAR_LOT):
            paquet = ids[i:i + PAR_LOT]
            for pid in paquet:
                self.declinaisons[pid] = []
            par = "&".join(f"parent[]={x}" for x in paquet)
            for n in range(1, 50):
                lot = self.http.get(f"{API}?type=variation&per_page=100&page={n}&{par}").json()
                for v in lot:
                    self.declinaisons.setdefault(v.get("parent"), []).append({
                        "libelle": _texte(v.get("variation")), "prix": _prix(v),
                        "stock": bool(v.get("is_in_stock")) and bool(v.get("is_purchasable", True))})
                if len(lot) < 100:
                    break

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        fiches = self.candidats(plante)
        try:
            self._charger_declinaisons(fiches)
        except InterditParRobots:
            anomalies.append((API, "Déclinaisons interdites par robots.txt"))
        for p in fiches:
            try:
                o, a = self._analyser(plante, p, aujourdhui)
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                o, a = [], [(p["url"], f"Erreur de lecture : {e.__class__.__name__}")]
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, noms):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        m = re.search(r"‘(.+)’", titre) or re.search(r"[\"“]([^\"”]+)[\"”]", titre)
        if m:
            return m.group(1).strip(), False
        # « Cerisier GiselA 5 », « Bouleau – Betula pendula » : texte après le nom commun ou le nom latin
        for n in sorted(M.noms_latins(plante), key=len, reverse=True) + noms:
            r = M._apres(titre, n)
            if r is not None:
                r = re.sub(r"(?i)\bCOV\b", "", r).strip(" '\"‘’()®-–")
                if r and not M.contient(M.norm(r), plante.genre) and len(r.split()) <= 3:
                    return r[:1].upper() + r[1:], False
                return "", True
        return "", True

    def _analyser(self, plante, p, aujourdhui):
        url, titre = p["url"], p["titre"]
        noms = self._noms(plante)
        tn = M.norm(titre)
        tout = f"{titre} {p['court']} {p['texte']}"
        par_latin = M.latin_sur_fiche(plante, [titre, p["court"], p["texte"]])
        if not par_latin and not any(self._en_tete(tn, n) for n in noms):
            return [], [(url, f"Nom « {titre} » sans le nom commun de {plante.nom_latin} : non relevé")]
        if LOT.search(titre) or M.est_melange(titre):
            return [], [(url, f"Lot ou collection (« {titre} ») : aucun prix relevé")]
        for n in noms:
            r = M._apres(titre, n)
            if r is not None and (AUTRE_ESPECE.search(M.norm(r)) or re.match(r"(?i)x\b", r)):
                return [], [(url, f"Autre espèce (« {titre} ») : non relevé")]
        if not par_latin:
            autre = M.autre_espece(plante, tout)
            if autre:
                return [], [(url, f"Autre espèce citée sur la fiche « {titre} » ({autre}) : non relevé")]
        notes_page = []
        if par_latin:
            equiv = M.equivalence_utilisee(plante, [titre, p["court"], p["texte"]])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            notes_page.append("Nom latin absent de la fiche ; rapproché par le nom commun")
        variete, connue = self._variete(plante, titre, noms)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        variete_col = variete or "Espèce type"

        decl = self.declinaisons.get(p["id"]) if p["variable"] else None
        if not decl:
            decl = [{"libelle": "", "prix": p["prix"], "stock": p["stock"] and p["achetable"]}]

        lignes, greffes = [], []
        for d in decl:
            notes = list(notes_page)
            parts = [x.split(":", 1) for x in re.split(r",\s*(?=[A-ZÉ][^,:]{2,60}:)", d["libelle"]) if x]
            parts = [(k.strip(), v.strip()) for k, v in (x if len(x) == 2 else ("", x[0]) for x in parts)]
            greffe = [(k, v) for k, v in parts if re.search(r"(?i)greffe", k) and not re.search(r"(?i)diam", k)]
            format_ = " ".join(v for k, v in parts if (k, v) not in greffe)
            cont, h, f, defaut = _format(format_)
            if (not cont or defaut) and greffe:
                # « Porte-greffe du kaki » : le libellé porte aussi le conditionnement (« Scion racine nue
                # greffé sur D. lotus », « Plant en pot de 4.5L greffé sur D. virginiana (Plant environ 50cm) »)
                c2, h2, f2, d2 = _format(" ".join(v for k, v in greffe))
                if c2 and not d2:
                    cont, h, f, defaut = c2, h or h2, f or f2, False
            if not cont:
                notes.append(f"Contenant non précisé (« {format_ or 'sans option'} »)")
            elif defaut:
                notes.append("Racines nues (mode de vente des arbres indiqué par la pépinière)")
            if f and h:
                notes.append(f"Forme : {f}")
            m = re.search(r"(?i)tronc\s*([^)]*)", format_)
            if m:
                notes.append(f"tronc {m.group(1).strip(' .')}")
            m = re.search(r"(?i)\b(\d+)\s*ans?\b", format_)
            if m:
                notes.append(f"âge {m.group(1)} an{'s' if m.group(1) != '1' else ''}")
            notes += [f"Porte-greffe : {v}" for k, v in greffe]
            notes += [f"{k} : {v}" for k, v in parts if (k, v) not in greffe and re.search(r"(?i)diam", k)]
            prix, barre = d["prix"]
            if not prix:
                notes.append("Prix non affiché")
            if barre:
                notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix) if prix else "", "EUR",
                      cont, "En stock" if d["stock"] and prix else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h or f)
            o.tri = taille_contenant(cont) * 1000 + float(prix or 0)
            lignes.append(o)
            greffes.append(_nom_greffe(greffe[0][1]) if greffe else "")
        distinguer_greffes(list(zip(lignes, greffes)))
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucune déclinaison en stock"]),
                          nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
