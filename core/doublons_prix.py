"""Même offre affichée à deux prix sans que la page dise la différence : seule la moins chère est gardée
(décision du propriétaire, 26/12/2026). Appliqué par run.py à toutes les pépinières, une fois la plante relevée.

Deux offres sont « la même » si tous leurs champs publiés sont égaux (plante, variété, lien, contenant, hauteur ou forme,
port, lot, lieu d'expédition, quantité, type, tronc, âge, couleur, notes…), sauf le prix et la disponibilité.
Dans Notes, seul ce qui parle du prix ou n'a de sens que pour le vendeur est ignoré : référence interne (« Réf. 36856 »),
prix barré, prix dégressifs, contrôle des baisses, « autres formats disponibles ».
- Le lien est comparé en entier : deux pages, ou deux formats qui ont chacun leur lien, ne sont jamais regroupés.
- Prix vide, nul ou illisible : offre gardée, jamais comparée.
- Rupture contre disponible : la disponible l'emporte, quel que soit son prix. Deux ruptures : la moins chère.
- Prix égaux : rien n'est retiré ici (vrais doublons : outils/corriger_offres.py).
Chaque offre retirée est rendue à l'appelant, qui l'écrit au journal : une vraie différence non lue reste visible.
"""
import re
from collections import OrderedDict

from core.formatting import COLONNES

RUPTURE = "Rupture"
_LIEN, _PRIX, _NOTES = (COLONNES.index(c) for c in ("Lien du produit", "Prix", "Notes"))
_DISPO = COLONNES.index("Disponibilité")
_NOTE_IGNOREE = re.compile(r"Réf\. \S+$|Promotion (?:\(prix barré|-\d)|Prix barré\b|Prix réduit$|Prix dégressifs? : |Tarif dégressif\b"
                           r"|Baisse de plus de moitié\b|autres formats disponibles$")


def _nombre(prix):
    try:
        return float(re.sub(r"\s", "", str(prix)).replace(",", "."))
    except ValueError:
        return 0.0


def _cle(ligne):
    notes = (n.strip() for n in ligne[_NOTES].split(" ; "))
    notes = tuple(n for n in notes if n and not _NOTE_IGNOREE.match(n))
    return tuple(str(v).strip() for i, v in enumerate(ligne) if i not in (_PRIX, _DISPO, _NOTES)) + (notes,)


def garder_moins_chere(offres):
    """Rend (offres gardées, dans leur ordre ; [(offre retirée, offre gardée)])."""
    groupes = OrderedDict()
    for i, o in enumerate(offres):
        ligne = o.ligne()
        if ligne[_LIEN] and _nombre(o.prix) > 0:
            groupes.setdefault(_cle(ligne), []).append(i)
    retirees = {}
    for idx in groupes.values():
        if len(idx) < 2:
            continue
        rang = lambda i: (offres[i].disponibilite == RUPTURE, _nombre(offres[i].prix))
        mieux = min(idx, key=rang)   # à égalité, la première
        retirees.update({i: mieux for i in idx if rang(i) > rang(mieux)})
    return [o for i, o in enumerate(offres) if i not in retirees], [(offres[i], offres[m]) for i, m in sorted(retirees.items())]


def raison(retiree, gardee):
    """Texte du journal et du fichier d'anomalies."""
    def dire(o):
        ref = re.search(r"Réf\. \S+", o.notes or "")
        return f"{o.prix} {o.devise}" + (" en rupture" if o.disponibilite == RUPTURE else "") + (f" ({ref.group(0)})" if ref else "")
    libelle = ", ".join(x for x in (retiree.variete, retiree.contenant, retiree.hauteur_forme) if x)
    return f"Même offre à deux prix (« {libelle} ») : {dire(retiree)} retirée, {dire(gardee)} gardée"
