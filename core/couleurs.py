"""Couleurs vendues comme variétés : décisions vérifiées, plante par plante (règle du propriétaire du 22/12/2026).

« Rosea » peut être une vraie variété pour une plante et une simple couleur pour une autre : chaque couple (ID, nom vendu)
est vérifié une seule fois auprès des sources officielles (outils/verifier_couleurs.py) et gardé dans
data/couleurs_varietes.csv, lue par outils/corriger_offres.py. Un couple absent de la liste est signalé, jamais décidé.
"""
import csv
import os
import re
import unicodedata

FICHIER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "couleurs_varietes.csv")
COLONNES = ["ID", "Nom vendu", "Décision", "Nom retenu", "Couleur", "Source", "Lien", "Détail", "Vérifié le"]
VARIETE, SYNONYME, ESPECE_TYPE = "variété", "synonyme", "espèce type"
# Accepté par la RHS sous l'espèce d'une autre fiche (Nom retenu : « P271:var. albus ») ; nom du vendeur gardé tel quel (espèce
# sans fiche chez nous, ou plus qu'une couleur) : décisions du propriétaire du 22/12/2026
AUTRE_FICHE, NOM_GARDE = "autre fiche", "nom gardé"
A_TRANCHER, NON_VERIFIE = "à trancher", "non vérifié"

# Radical latin -> couleur en français (accords -a, -us, -um ; « ruber », « niger »)
_LATIN = {"alb": "Blanc", "albiflor": "Blanc", "nive": "Blanc", "candid": "Blanc", "rose": "Rose", "carne": "Rose", "rubr": "Rouge",
          "coccine": "Rouge", "sanguine": "Rouge", "lute": "Jaune", "aure": "Doré", "violace": "Violet", "purpure": "Pourpre",
          "atropurpure": "Pourpre", "lilacin": "Lilas", "caerule": "Bleu", "coerule": "Bleu", "azure": "Bleu", "aurantiac": "Orange",
          "nigr": "Noir"}
_RUBER = {"ruber": "rubr", "niger": "nigr"}
# Mots de couleur français et anglais -> couleur en français
_MOTS = {}
for _c, _m in {
    "Blanc": "blanc blanche blancs blanches white", "Rose": "rose roses pink", "Rouge": "rouge rouges red",
    "Jaune": "jaune jaunes yellow", "Violet": "violet violette violets violettes violace violacee purple", "Orange": "orange oranges",
    "Bleu": "bleu bleue bleus bleues blue", "Mauve": "mauve mauves lila lilas", "Fuchsia": "fuchsia", "Saumon": "saumon",
    "Pourpre": "pourpre pourpres", "Noir": "noir noire noirs noires black", "Vert": "vert verte verts vertes green",
    "Doré": "dore doree dores dorees", "Argenté": "argente argentee argentes argentees", "Corail": "corail", "Crème": "creme",
    "Multicolore": "multicolore multicolores", "Bicolore": "bicolore bicolores"}.items():
    _MOTS.update({m: _c for m in _m.split()})
# Mots qui accompagnent une couleur sans en faire un nom de variété (« à fleurs roses », « rouge simple »)
_LIAISON = set("a au aux de du des la le les en et ou fleur fleurs fruit fruits feuillage flower flowers with coloris couleur simple simples "
               "double doubles clair claire fonce foncee vif vive pale".split())


def norm(texte):
    t = unicodedata.normalize("NFKD", (texte or "").lower()).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", re.sub(r"(^| )x(?= )", " ", t)).strip()


def _radical(mot):
    if mot in _RUBER:
        return _RUBER[mot]
    m = re.fullmatch(r"([a-z]+?)(a|us|um)", mot)
    return m.group(1) if m and m.group(1) in _LATIN else None


def latin(nom):
    """Radical du nom latin de couleur (« f. rosea », « Roseus » -> « rose »), sinon None."""
    return _radical(re.sub(r"^(f|var|subsp|forma) ", "", norm(nom)))


def couleur_de(nom):
    """Couleur en français si le nom n'est qu'une couleur (« Alba », « À fleurs roses », « White »), sinon « »."""
    r = latin(nom)
    if r:
        return _LATIN[r]
    mots = norm(nom).split()
    couleurs = list(dict.fromkeys(_MOTS[m] for m in mots if m in _MOTS))
    if couleurs and all(m in _MOTS or m in _LIAISON for m in mots):
        c = " et ".join([", ".join(couleurs[:-1]), couleurs[-1]] if couleurs[1:] else couleurs)
        for m, detail in (("double", ", fleurs doubles"), ("simple", ", fleurs simples")):
            if m in mots or m + "s" in mots:   # « Rouge simple » et « Rouge double » restent deux offres distinctes
                return c + detail
        return c
    return ""


def couleur_vendue(ajouts):
    """(couleur, autres notes) parmi les notes ajoutées par outils/corriger_offres.py : « Couleur : Blanc » va dans la colonne
    « Couleur ». À ne pas lire dans les Notes du relevé : Jardin Tropic y écrit la couleur des fleurs (« Couleur : jaune »)."""
    couleurs = [x[len("Couleur : "):].strip() for x in ajouts if x.startswith("Couleur : ")]
    return (couleurs or [""])[0], [x for x in ajouts if not x.startswith("Couleur : ")]


def mot_couleur(mot):
    """Mot de couleur ou mot qui l'accompagne (« fleurs », « simple »)."""
    return mot in _MOTS or mot in _LIAISON or _radical(mot) is not None


def motif_accord(nom):
    """Expression régulière du nom (normalisé), accords latins compris : « Albus » reconnaît « alba », « album »."""
    r = latin(nom)
    if not r:
        return re.escape(norm(re.sub(r"['’‘]", "", nom)))
    autres = [m for m, x in _RUBER.items() if x == r]
    if r in ("caerule", "coerule"):
        r = "c(?:ae|oe|e)rule"
    return "(?:" + "|".join([r + "(?:a|us|um)"] + autres) + ")"


def _cle(pid, nom):
    r = latin(nom)
    return pid.strip(), f"{r}-a/-us/-um" if r else norm(nom)   # « Rosea » (latin) reste distinct de « Rose »


class Liste:
    """data/couleurs_varietes.csv : (ID, nom vendu) -> décision vérifiée."""

    def __init__(self, chemin=FICHIER):
        self.chemin, self.lignes = chemin, {}
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8", newline="") as f:
                for l in csv.DictReader(f):
                    self.lignes[_cle(l["ID"], l["Nom vendu"])] = l

    def decision(self, pid, nom):
        return self.lignes.get(_cle(pid, nom))

    def ajouter(self, ligne):
        self.lignes[_cle(ligne["ID"], ligne["Nom vendu"])] = ligne
        with open(self.chemin, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLONNES, lineterminator="\n")
            w.writeheader()
            w.writerows(self.lignes[k] for k in sorted(self.lignes))
