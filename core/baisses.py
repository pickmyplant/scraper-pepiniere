"""Garde-fou des fausses baisses de prix (remarque de la BDD du 01/12/2026, demande d'Ugo).

Si le prix d'une offre baisse de plus de moitié par rapport au relevé précédent de la même pépinière,
la page est relue (nouvel adaptateur, sans cache de pages) avant d'écrire :
- même prix à la relecture : l'offre est gardée, la vérification est notée dans Notes ;
- autre prix à la relecture : l'offre relue remplace la première, avec une note ;
- offre absente à la relecture : l'offre est gardée avec la note « non confirmée, à vérifier ».
Le relevé précédent est lu dans releves/<PREFIXE>-*.tsv (le plus récent qui contient l'offre).
Offres comparées : lignes à l'unité seulement (pas de « lot de N », pas de colonne Lot), même plante, même
lien (sans paramètres), même contenant, même hauteur ou forme, même variété, même circonférence du tronc et même âge, même couleur
(22/12/2026 : calculés d'après Notes pour les relevés d'avant ces colonnes ; sans eux, comparaison comme avant).
"""
import csv
import glob
import logging
import os
import re

from core.formatting import age_de, circonference_de

log = logging.getLogger("scraper")

_VENDU = re.compile(r"(?:^|; )Vendu sous : ([^;]+)")
SEUIL = 0.5          # nouveau prix < 50 % de l'ancien
_LOT = re.compile(r"\b(?:lot|set) de \d+\b(?!\s*:)", re.I)


def _nombre(x):
    try:
        return float(str(x).replace(" ", "").replace(" ", "").replace(",", "."))
    except ValueError:
        return None


def cle(pid, lien, contenant, hauteur, variete, tronc="", age="", couleur=""):
    return (pid, re.sub(r"[?#].*$", "", lien or "").rstrip("/"), contenant or "", hauteur or "", variete or "",
            tronc or "", age or "", couleur or "")


def cle_offre(o):
    return cle(o.id, o.lien, o.contenant, o.hauteur_forme, o.variete,
               o.circonference or circonference_de(o.notes, o.hauteur_forme), o.age or age_de(o.notes, o.hauteur_forme),
               o.couleur)


def _ordre(chemin):
    """Tri du plus récent au plus ancien : date de l'identifiant, puis nom (L2 après L1, A2 après A1)."""
    nom = os.path.basename(chemin)[:-4]
    m = re.search(r"(\d{4}-\d{2}-\d{2})", nom)
    return (m.group(1) if m else "", nom)


def precedents(prefixe, releve_courant=None, dossier="releves", ids=None):
    """{clé: (prix, date du relevé)} : dernier prix à l'unité connu de chaque offre de la pépinière."""
    if not prefixe:
        return {}
    fichiers = [f for f in glob.glob(os.path.join(dossier, f"{prefixe}-*.tsv"))
                if not f.endswith("_anomalies.tsv")
                and os.path.basename(f)[:-4] != (releve_courant or "")]
    res = {}
    for f in sorted(fichiers, key=_ordre, reverse=True):
        try:
            with open(f, encoding="utf-8") as fh:
                lignes = list(csv.reader(fh, delimiter="\t"))[1:]
        except OSError:
            continue
        for r in lignes:
            r = r + [""] * (23 - len(r))
            if ids is not None and r[0] not in ids:
                continue
            prix = _nombre(r[5])
            if not prix or r[16].strip() or "Vendu seulement par lot" in r[13] or _LOT.search(r[13]):
                continue
            detail = (r[20] or circonference_de(r[13], r[15]), r[21] or age_de(r[13], r[15]))
            res.setdefault(cle(r[0], r[4], r[7], r[15], r[2], *detail, r[22]), (prix, r[10]))
            vendu = _VENDU.search(r[13])   # l'adaptateur donne le nom du vendeur (« Alba »), corrigé seulement ensuite
            if vendu:
                res.setdefault(cle(r[0], r[4], r[7], r[15], vendu.group(1).strip(), *detail), (prix, r[10]))
    return res


def suspectes(offres, anciens):
    """[(offre, ancien prix, date)] des offres à l'unité dont le prix a baissé de plus de moitié."""
    res = []
    for o in offres:
        p = _nombre(o.prix)
        if not p or _LOT.search(o.notes or "") or o.lot:
            continue
        k = cle_offre(o)
        a = anciens.get(k) or anciens.get(k[:5] + ("", "", k[7]))   # tronc ou âge pas encore noté au relevé précédent
        if a and p < a[0] * SEUIL:
            res.append((o, a[0], a[1]))
    return res


def _fr(x):
    return ("%.2f" % x).replace(".", ",")


def _ajoute(o, note):
    o.notes = " ; ".join(x for x in [o.notes, note] if x)


def verifier(offres, anciens, relire):
    """Contrôle les baisses de plus de moitié ; `relire()` renvoie les offres de la plante relues sans cache.
    Rend (offres, nombre de baisses vérifiées)."""
    sus = suspectes(offres, anciens)
    if not sus:
        return offres, 0
    try:
        relues = {cle_offre(o): o for o in relire()}
    except Exception as e:  # relecture impossible : on garde le premier passage, signalé
        log.warning("Relecture impossible (%r) : baisses non vérifiées", e)
        relues = None
    for o, ancien, date in sus:
        debut = f"Baisse de plus de moitié depuis le relevé du {date} ({_fr(ancien)} € → {o.prix} €)"
        r = relues.get(cle_offre(o)) if relues is not None else None
        if relues is None:
            _ajoute(o, f"{debut} : page non relue, à vérifier")
        elif r is None:
            _ajoute(o, f"{debut} : offre absente à la relecture, non confirmée, à vérifier")
        elif abs((_nombre(r.prix) or 0) - (_nombre(o.prix) or 0)) < 0.005:
            _ajoute(o, f"{debut} : page relue, prix confirmé")
        else:
            for champ in ("prix", "disponibilite", "notes"):
                setattr(o, champ, getattr(r, champ))
            _ajoute(o, f"{debut} au premier passage : page relue, prix corrigé à {r.prix} €")
        log.warning("%s %s : %s", o.id, o.lien, o.notes.rsplit(" ; ", 1)[-1])
    return offres, len(sus)
