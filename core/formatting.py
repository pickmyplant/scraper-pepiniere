"""Formatage des colonnes de l'onglet Offres."""
import csv
import os
import re
from dataclasses import dataclass, field, asdict
from functools import lru_cache

FICHIER_FRAIS_PORT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "frais_port.csv")


@lru_cache(maxsize=1)
def _frais_port():
    """Port minimum à domicile par pépinière (data/frais_port.csv) ; vide si non publié par le site."""
    try:
        with open(FICHIER_FRAIS_PORT, encoding="utf-8", newline="") as f:
            return {r["Pépinière"]: r["Port minimum (domicile)"].strip() for r in csv.DictReader(f)}
    except FileNotFoundError:
        return {}


def frais_port(pepiniere):
    return _frais_port().get(pepiniere, "")

COLONNES = [
    "ID", "Plante", "Variété", "Pépinière", "Lien du produit", "Prix", "Devise", "Contenant",
    "Disponibilité", "Frais de port", "Relevé le", "Lien affilié", "Statut", "Notes", "Nom latin",
    "Hauteur ou forme", "Lot", "Expédié de", "Quantité", "Type de produit", "Circonférence du tronc", "Âge", "Couleur",
]

# Type de produit (colonne T, 20/12/2026, décision du propriétaire : le comparateur sépare les plants, les graines
# et « Bulbes, racines et lots ») ; Quantité (colonne S) : nombre de graines (« 100 graines ») ou poids (« 10 g »)
# quand la page de la pépinière le donne, sinon vide (jamais devinée).
TYPE_PLANTS, TYPE_GRAINES, TYPE_BULBES = "Plants", "Graines", "Bulbes, racines et lots"
_RE_GRAINES = re.compile(r"graine|semence", re.I)
_RE_BULBES = re.compile(r"\b(?:bulbes?|bulbilles?|ca[iï]eux?|tubercules?|rhizomes?|griffes?|oignons?)\b", re.I)
_RE_CONTENANT_PLANT = re.compile(r"pot|godet|motte|racines? nues?|conteneur|plug", re.I)
_RE_URL_GRAINES = re.compile(r"/(?:graines?|semences?)(?:[-/])", re.I)
_RE_NB_GRAINES = re.compile(r"(\d[\d .\u202f\xa0]*?)\s*(?:graines?|semences?)\b", re.I)
_RE_NB_PAQUET = re.compile(r"(?:paquet|sachet|pochette)s?\s+(?:de|d')\s*(?:environ\s+|±\s*|~\s*)?(\d{1,5})\b(?!\s*(?:[.,]\d|g\b|kg\b|cm\b|l\b|€|sachets?|pots?|plants?|pi[eè]ces?))", re.I)
_RE_POIDS = re.compile(r"(?<![\d,.])(\d+(?:[.,]\d+)?)\s*(kg|g|gr|grammes?)\b", re.I)
_RE_NB_BULBES = re.compile(r"(\d+)\s*(bulbes?|bulbilles?|ca[iï]eux)\b", re.I)


def type_produit_de(contenant_, notes="", variete="", lien=""):
    """Plants, Graines ou « Bulbes, racines et lots » d'après le contenant (d'abord), puis les mots de Notes et de
    Variété (bulbe, bulbille, caïeu, tubercule, rhizome, griffe, oignon) hors pot, godet, motte et racines nues
    (« racines nues » reste un plant), enfin le lien de produit quand le contenant est vide (« /graines/… »)."""
    c = contenant_ or ""
    if _RE_GRAINES.search(c):
        return TYPE_GRAINES
    if _RE_BULBES.search(c):
        return TYPE_BULBES
    if not _RE_CONTENANT_PLANT.search(c):
        if _RE_BULBES.search(f"{notes} {variete}"):
            return TYPE_BULBES
        if not c and _RE_URL_GRAINES.search(lien or ""):
            return TYPE_GRAINES
    return TYPE_PLANTS


def quantite_de(type_, *textes):
    """« 100 graines » ou « 10 g » pour un sachet ; « 10 bulbes » pour des bulbes ; vide si le texte ne le dit pas."""
    t = " ; ".join(x for x in textes if x)
    if type_ == TYPE_GRAINES:
        m = _RE_NB_GRAINES.search(t)
        if m:
            n = re.sub(r"[^\d]", "", m.group(1))
            if n and int(n) > 0:
                return f"{int(n)} graines" if int(n) > 1 else "1 graine"
        m = _RE_NB_PAQUET.search(t)  # « paquet de 25 » : au moins 5, sinon c'est un nombre de sachets
        if m and int(m.group(1)) >= 5:
            return f"{int(m.group(1))} graines"
        m = _RE_POIDS.search(t)
        if m:
            u = m.group(2).lower()
            return f"{m.group(1).replace('.', ',')} {'kg' if u == 'kg' else 'g'}"
    elif type_ == TYPE_BULBES:
        m = _RE_NB_BULBES.search(t)
        if m and int(m.group(1)) > 1:
            return f"{int(m.group(1))} {m.group(2).lower()}"
    return ""

# Circonférence du tronc (colonne U) et Âge (colonne V) (22/12/2026, décision du propriétaire) : deux arbres de même pot
# et de même hauteur ne se distinguent souvent que par eux. Lus dans ce que l'adaptateur a noté (Notes, puis Hauteur ou
# forme) ; vides si la page ne le dit pas, jamais devinés. La hauteur du tronc reste dans « Hauteur ou forme ».
_SEGMENT_NOM = re.compile(r"^\s*(?:Variété trouvée|Vendu sous|Vendu aussi|Espèce absente|rapproché|Nom latin|Plante déplacée)", re.I)
_RE_CIRCONFERENCE = re.compile(
    r"(?:circonf[ée]rence|p[ée]rim[èe]tre)(?:\s+(?:du|de)\s+(?:tronc|stipe|la tige|tige))?\s*:?\s*"
    r"(\d+(?:[.,]\d+)?)(?:\s*(?:/|-|–|à)\s*(\d+(?:[.,]\d+)?))?\s*(cm|m)\b", re.I)
_CHIFFRES = {"un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5}
_N_AGE = r"(\d{1,3}|un|deux|trois|quatre|cinq)"
_RE_AGE = re.compile(rf"(?<![\w,.+/])(?:d')?{_N_AGE}(?:\s*(ou|à|/|-|–)\s*{_N_AGE})?[\s-]*ans?\b", re.I)
_PAS_UN_AGE = re.compile(r"garanti|r[ée]colte|fruct|production|expérience|depuis|d'ici|jusqu|tous les|au bout|après|avant|"
                         r"pendant|durée|croissance|atteint|reprise|p[ée]pini[èe]re|maison|centenaire de", re.I)


def _segments(notes, hauteur_forme):
    return [s for s in re.split(r"\s*;\s*", notes or "") if s and not _SEGMENT_NOM.match(s)] + [hauteur_forme or ""]


def circonference_de(notes, hauteur_forme=""):
    """« Circonférence du tronc 12/14 cm » -> « 12-14 cm » ; « Circonférence : 1 m » -> « 1 m » ; sinon vide."""
    for s in _segments(notes, hauteur_forme):
        m = _RE_CIRCONFERENCE.search(s)
        if m:
            a, b = (x.replace(".", ",") if x else "" for x in m.group(1, 2))
            return f"{a}{'-' + b if b and b != a else ''} {m.group(3).lower()}"
    return ""


def age_de(notes, hauteur_forme=""):
    """« âge 1-2 ans » -> « 1 ou 2 ans » ; « Scion d'un an » -> « 1 an » ; « 80 - 100 ans » -> « 80-100 ans » ; sinon vide."""
    for s in _segments(notes, hauteur_forme):
        # le mot piège n'est cherché que juste à côté du nombre (« garantie 5 ans », « récolte après 3 ans »)
        m = next((x for x in _RE_AGE.finditer(s) if not _PAS_UN_AGE.search(s[max(0, x.start() - 25):x.end() + 14])), None)
        if not m:
            continue
        a, b = (int(_CHIFFRES.get(x.lower(), x)) if x else 0 for x in m.group(1, 3))
        if not a:
            continue
        if b > a:
            return f"{a} ou {b} ans" if b == a + 1 else f"{a}-{b} ans"
        return f"{a} an{'s' if a > 1 else ''}"
    return ""


FORMES = [  # (motif, libellé) — du plus précis au plus général
    (r"1/4\s*de\s*tige|quart\s*de\s*tige", "1/4 de tige"),
    (r"demi[- ]?tige", "Demi-tige"),
    (r"mini[- ]?tige", "Mini-tige"),
    (r"tigette", "Tigette"),
    (r"haute[- ]?tige", "Haute-tige"),
    (r"\btige\b", "Tige"),
    (r"buisson", "Buisson"),
    (r"cépée|cepee", "Cépée"),
    (r"palissé|espalier", "Palissé"),
    (r"scion", "Scion"),
    (r"gobelet", "Gobelet"),
    (r"boule", "Boule"),
    (r"pyramide|cône|cone", "Cône"),
]


@dataclass
class Offre:
    id: str
    plante: str
    variete: str
    pepiniere: str
    lien: str
    prix: str
    devise: str
    contenant: str
    disponibilite: str
    frais_port: str
    releve_le: str
    lien_affilie: str
    statut: str
    notes: str
    nom_latin: str
    hauteur_forme: str
    lot: str = ""   # « N ; prix du lot » si vendu seulement par lot (rempli par core/lots.py à l'export)
    # Lieu d'expédition (colonne R, 20/11/2026) : Plantes Avenue expédie depuis plusieurs pépinières partenaires
    # (« Angers (49) », « Orleans (45) »…) et compte un port par lieu ; vide pour les autres pépinières.
    expedie_de: str = ""
    # Quantité et type de produit (colonnes S et T, 20/12/2026) : déduits à l'export si l'adaptateur ne les donne pas
    quantite: str = ""
    type_produit: str = ""
    # Circonférence du tronc et âge (colonnes U et V, 22/12/2026) : lus dans Notes et Hauteur ou forme à l'export
    circonference: str = ""
    age: str = ""
    # Couleur vendue sans être une variété (colonne W, 22/12/2026) : remplie par outils/corriger_offres.py (COULEURS.md)
    couleur: str = ""
    tri: float = field(default=0.0, repr=False)  # clé de tri interne (taille), non exportée

    def ligne(self):
        d = asdict(self)
        d.pop("tri")
        if not d["type_produit"]:
            d["type_produit"] = type_produit_de(self.contenant, self.notes, self.variete, self.lien)
        if not d["quantite"]:
            d["quantite"] = quantite_de(d["type_produit"], self.contenant, self.notes, self.variete)
        d["circonference"] = d["circonference"] or circonference_de(self.notes, self.hauteur_forme)
        d["age"] = d["age"] or age_de(self.notes, self.hauteur_forme)
        # port minimum de la pépinière ; ni sur les lignes « Non trouvé », ni pour une plante que le vendeur ne livre pas (26/12/2026)
        if not d["frais_port"] and d["prix"] and "Retrait sur place" not in self.notes:
            d["frais_port"] = frais_port(self.pepiniere)
        return list(d.values())


def prix_fr(valeur):
    if valeur in (None, ""):
        return ""
    return f"{float(valeur):.2f}".replace(".", ",")


def _nombre(txt):
    return txt.replace(",", ".")


def _fr(nb):
    s = f"{float(nb):g}"
    return s.replace(".", ",")


def contenant(desc):
    """« Pot de 2L/3L (…) » -> « Pot 2 à 3 L » ; « Godet de 8/9 cm » -> « Godet 8/9 cm »."""
    d = desc or ""
    dl = re.sub(r"\s*litres?\b", "l", d.lower())
    # « Coupe 7,5L / 10L », « Bac de 50 L » : contenant noté comme un pot
    m = re.search(r"\b(?:pot|coupe|bac)\s*(?:de\s*)?([\d.,]+)\s*l?(?:\s*(?:/|à|-)\s*([\d.,]+))?\s*l\b", dl)
    if m:
        a, b = m.group(1), m.group(2)
        return f"Pot {_fr(_nombre(a))} à {_fr(_nombre(b))} L" if b else f"Pot {_fr(_nombre(a))} L"
    # « ctr 4 L », « ctr 3/4L », « C.7,5L », « C3L » (conteneur de pépinière, notation Truffaut)
    m = re.search(r"\b(?:ctr|c)\.?\s*(?=\d)([\d.,]+)\s*(?:(?:/|à|-)\s*([\d.,]+)\s*)?l\b", dl)
    if m:
        a, b = m.group(1), m.group(2)
        return f"Pot {_fr(_nombre(a))} à {_fr(_nombre(b))} L" if b else f"Pot {_fr(_nombre(a))} L"
    m = re.search(r"diam[eè]tre du pot\s*:?\s*([\d.,]+)\s*cm", dl)
    if m:
        return f"Pot {m.group(1)} cm"
    m = re.search(r"pot\s*(?:de\s*)?([\d.,]+)\s*(?:/\s*([\d.,]+)\s*)?cm", dl)
    if m:
        return f"Pot {m.group(1)}{'/' + m.group(2) if m.group(2) else ''} cm"
    m = re.search(r"godet(?:\s*de)?\s*([\d.,]+(?:\s*/\s*[\d.,]+)?)\s*cm", dl)
    if m:
        return f"Godet {m.group(1).replace(' ', '')} cm"
    if "godet" in dl:
        return "Godet"
    if "conteneur" in dl:
        return "Conteneur"
    if "racines nues" in dl or "racine nue" in dl:
        return "Racines nues"
    if "motte" in dl:
        return "Motte"
    if "graine" in dl or "sachet" in dl:
        return "Sachet de graines"
    if "rhizome" in dl:
        return "Rhizome"
    if "bulbe" in dl:
        return "Bulbe"
    if re.search(r"\bpot\b", dl):
        return "Pot"
    return ""


def taille_contenant(c):
    """Valeur numérique approximative pour trier les formats (litres)."""
    m = re.search(r"Pot ([\d,]+)(?: à ([\d,]+))? L", c)
    if m:
        return float((m.group(2) or m.group(1)).replace(",", "."))
    if c.startswith("Godet"):
        return 0.3
    if c.startswith("Pot") and "cm" in c:
        return 0.8
    return 0.0


def hauteur(desc):
    """Hauteur livrée normalisée « 30-40 cm » (ou None)."""
    dl = (desc or "").lower()
    m = re.search(r"hauteur[^\d]{0,30}([\d.,]+)\s*(?:cm)?\s*(?:/|à|-)\s*([\d.,]+)\s*(cm|m)\b", dl)
    if m:
        return f"{m.group(1)}-{m.group(2)} {m.group(3)}"
    m = re.search(r"hauteur[^\d]{0,30}([\d.,]+)\s*(cm|m)\b", dl)
    if m:
        return f"{m.group(1)} {m.group(2)}"
    return None


def forme(desc):
    dl = (desc or "").lower()
    trouvees = []
    for motif, lib in FORMES:
        if re.search(motif, dl) and not any(lib.lower() in t.lower() or t.lower() in lib.lower() for t in trouvees):
            trouvees.append(lib)
    return ", ".join(trouvees) or None


def lot(desc):
    m = re.search(r"(?:lot|pack|botte)\s*de\s*(\d+)|\bpar\s*(\d+)\b|\bx\s*(\d+)\b|(\d+)\s*(?:plants|pieds|godets|pots)\b",
                  (desc or "").lower())
    if m:
        n = next(g for g in m.groups() if g)
        if int(n) > 1:
            return int(n)
    return None


def repartis(offres, plafond):
    """Garde `plafond` formats répartis du plus petit au plus grand."""
    if plafond is None or len(offres) <= plafond:
        return offres, False
    tri = sorted(offres, key=lambda o: o.tri)
    if plafond == 1:
        return [tri[0]], True
    idx = sorted({round(i * (len(tri) - 1) / (plafond - 1)) for i in range(plafond)})
    return [tri[i] for i in idx], True


def noter_references(lignes):
    """Deux lignes que rien ne distingue (même lien, variété, contenant, hauteur ou forme) mais de références (SKU)
    différentes : la référence va dans Notes (« Réf. 1028474 »), pour que deux offres réelles ne passent pas pour un
    doublon dans le comparateur. Les lignes portent leur référence dans l'attribut sku (vide = rien à noter)."""
    from collections import Counter
    cle = lambda o: (o.ligne()[4], o.ligne()[2], o.ligne()[7], o.ligne()[15], *o.ligne()[20:23])
    n = Counter(cle(o) for o in lignes)
    for o in lignes:
        if n[cle(o)] > 1 and getattr(o, "sku", ""):
            o.notes = " ; ".join(x for x in [o.notes, f"Réf. {o.sku}"] if x)
