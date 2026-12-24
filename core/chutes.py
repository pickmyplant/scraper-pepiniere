"""Garde-fou des pannes silencieuses (23/12/2026) : un relevé « Complet » dont les offres ont disparu.

Arborescence a renommé une variable de ses fiches vers le 25/11/2026 : 7 lots sont passés de 1 070 offres à 0, tous les
relevés suivants sont sortis « Complet » sans erreur, et l'import a remplacé les offres par des lignes « Non trouvé ».

Chaque plante du lot est comparée à son dernier relevé (releves/<PREFIXE>-*.tsv) :
- PANNE : au moins PLANTES_MIN plantes n'ont plus aucune offre, et c'est plus de la moitié de celles qui en avaient. Ces plantes
  sont retirées du relevé, comme une plante en erreur : l'import n'efface que les plantes de la fiche, leurs anciennes
  offres restent donc dans la Sheet. Le relevé devient « Partiel », avec la raison dans « Erreurs ».
  Les plantes qui ont encore des offres sont importées normalement ;
- BAISSE : plus de la moitié des offres perdues sans panne (formats regroupés, ruptures…) : tout est importé, une remarque
  le signale.
Plantes écartées exprès (23/12/2026) : une plante dont TOUTES les anciennes pages ont été lues puis refusées pour une raison voulue
(mélange, groupe, arbre greffé de plusieurs variétés, autre plante : voir voulue()) ne compte ni comme perdue ni comme vendue avant ; elle
reste dans le relevé (« Non trouvé »), donc l'import retire ses anciennes offres. Prix ou données introuvables, page illisible, non lue,
retirée du site, ou raison inconnue : panne, comme avant.
Une plante retirée n'est pas « relevée » : la comparaison suivante se fait encore avec ses dernières bonnes offres, et la
panne reste signalée à chaque relevé jusqu'à la correction, ou jusqu'à une ligne dans data/chutes_acceptees.txt (vraie
disparition : « <PREFIXE> <AAAA-MM-JJ> », les relevés d'avant cette date ne servent plus de référence).
"""
import csv
import glob
import os
import re
from dataclasses import dataclass, field

from core.baisses import _ordre
from core.matching import norm

PLANTES_MIN = 3      # plantes sans plus aucune offre
OFFRES_MIN = 10      # offres avant, pour signaler une simple baisse
PART = 0.5
FICHIER_ACCEPTEES = os.path.join("data", "chutes_acceptees.txt")
_DEPLACE = re.compile(r"Déplacé depuis (P\d+)")
# Raisons des adaptateurs et de run.py qui disent ce que la page vend d'autre. Liste fermée : une nouvelle formule compte comme une panne
# tant qu'elle n'est pas ajoutée ici.
_VOULUE = re.compile(
    r"(?:Mélange (?:de couleurs|ou collection)|Collection (?:ou mélange|de plusieurs espèces)|Composition ou collection|Lot ou (?:mélange|collection)"
    r"|Coloris ou variétés en mélange|Groupe de plantes|Plantes ou variétés différentes|Assortiment de plusieurs plantes|Terrarium ou kit"
    r"|Arbre greffé de plusieurs variétés|Autre espèce|Autre plante|Écarté de P\d+)\b|Fiche « .* » : le titre nomme la plante P\d+")
_SANS_NOM = re.compile(r"Nom « (.+) » sans le nom commun de ")


@dataclass
class Chute:
    avant: int = 0                  # offres des plantes comparées, au dernier relevé
    apres: int = 0
    plantes_avant: int = 0          # plantes qui avaient au moins une offre
    perdues: list = field(default_factory=list)   # celles qui n'en ont plus aucune
    date: str = ""                  # dernier relevé de référence
    voulues: list = field(default_factory=list)   # plantes vidées exprès, non comptées ailleurs

    @property
    def panne(self):
        return len(self.perdues) >= PLANTES_MIN and len(self.perdues) > PART * self.plantes_avant

    @property
    def baisse(self):
        return not self.panne and self.avant >= OFFRES_MIN and self.apres < PART * self.avant

    def texte(self):
        debut = f"{self.avant} offres au relevé du {self.date}, {self.apres} aujourd'hui"
        if self.panne:
            return (f"Panne probable : {debut} ; {len(self.perdues)} plantes sur {self.plantes_avant} n'ont plus aucune offre, "
                    f"anciennes offres gardées : {', '.join(self.perdues)}")
        return f"Baisse de plus de moitié : {debut} (importé, à vérifier)"


def est_offre(lien, prix, disponibilite):
    """Offre réelle : un lien, avec un prix ou une rupture annoncée (« Non trouvé » n'en est pas une)."""
    return bool(lien and (prix or disponibilite == "Rupture"))


def page(lien):
    """Adresse sans « ?… », « #… » ni « / » final : une page de produit, quel que soit le format choisi."""
    return re.sub(r"[?#].*$", "", lien or "").strip().rstrip("/")


def voulue(url, raison):
    """La page a-t-elle été lue, puis écartée exprès ? « Nom « Pommier Alfred Jolibois… » sans le nom commun de… » (Jarine) ne compte que
    si ce titre se retrouve dans l'adresse : un titre mal lu après un changement du site (vide, nom de la boutique) reste une panne."""
    if _VOULUE.match(raison):
        return True
    m = _SANS_NOM.match(raison)
    if not m or m.group(1).startswith("http"):
        return False
    mots = {x for x in norm(m.group(1)).split() if len(x) > 3 and not x.isdigit()}
    adresse = set(norm(page(url).rsplit("/", 1)[-1]).split())
    return bool(mots) and len(mots & adresse) * 2 > len(mots)


def ecartees_expres(anciennes, anomalies):
    """Plantes dont toutes les anciennes pages sont refusées par ce relevé, et seulement pour des raisons voulues.
    anciennes : {plante: pages de ses offres au dernier relevé} ; anomalies : [(plante, adresse, raison)] du relevé en cours."""
    raisons = {}
    for pid, url, raison in anomalies:
        raisons.setdefault((pid, page(url)), []).append(voulue(url, raison))
    return {pid for pid, pages in anciennes.items() if pages and all(all(raisons.get((pid, u), [False])) for u in pages)}


def compter(lignes, pages=None):
    """{plante: nombre d'offres} pour les plantes relevées (lignes = dictionnaires du TSV). Une offre rangée ensuite dans une
    autre fiche (« Déplacé depuis P614 », corriger_offres.py) compte pour la plante du relevé d'où elle vient.
    pages : dictionnaire à remplir, {plante: pages de ses offres}."""
    res = {}
    for r in lignes:
        m = _DEPLACE.search(r.get("Notes") or "")
        pid = m.group(1) if m else r["ID"]
        vendue = est_offre(r.get("Lien du produit"), r.get("Prix"), r.get("Disponibilité"))
        res[pid] = res.get(pid, 0) + vendue
        if vendue and pages is not None:
            pages.setdefault(pid, set()).add(page(r["Lien du produit"]))
    return res


def acceptee_depuis(prefixe, chemin=FICHIER_ACCEPTEES):
    """Date (AAAA-MM-JJ) la plus récente acceptée pour cette pépinière, '' si aucune."""
    try:
        with open(chemin, encoding="utf-8") as f:
            lignes = [l.split("#", 1)[0].split() for l in f]
    except OSError:
        return ""
    return max([l[1] for l in lignes if len(l) >= 2 and l[0] == prefixe], default="")


def precedents(prefixe, releve_courant=None, dossier="releves", ids=None, depuis="", pages=None):
    """{plante: (nombre d'offres, date)} au dernier relevé de chaque plante. Relevés d'essai ignorés (non importés) ; un
    relevé « Échec » n'a aucune ligne, donc ne compte pas. pages : dictionnaire à remplir, {plante: pages de ces offres}."""
    if not prefixe:
        return {}
    res = {}
    fichiers = [f for f in glob.glob(os.path.join(dossier, f"{prefixe}-*.tsv"))
                if not f.endswith("_anomalies.tsv") and "-ESSAI" not in os.path.basename(f)
                and os.path.basename(f)[:-4] != (releve_courant or "")]
    for f in sorted(fichiers, key=_ordre, reverse=True):
        date = _ordre(f)[0]
        if date < depuis:
            break
        try:
            with open(f, encoding="utf-8", newline="") as fh:
                vues = {}
                nombres = compter(csv.DictReader(fh, delimiter="\t"), vues)
        except (OSError, KeyError):
            continue
        for pid, n in nombres.items():
            if (ids is None or pid in ids) and pid not in res:
                res[pid] = (n, date)
                if pages is not None and pid in vues:
                    pages[pid] = vues[pid]
    return res


def juger(avant, apres, expres=()):
    """avant : {plante: (offres, date)} ; apres : {plante: offres} des plantes relevées sans erreur ; expres : ecartees_expres().
    Les plantes vidées exprès sortent aussi du total, sinon elles cacheraient une vraie panne du reste du lot."""
    voulues = [p for p in apres if p in avant and avant[p][0] and not apres[p] and p in expres]
    communes = [p for p in apres if p in avant and p not in voulues]
    c = Chute(voulues=voulues, avant=sum(avant[p][0] for p in communes), apres=sum(apres[p] for p in communes))
    avec = [p for p in communes if avant[p][0]]
    c.plantes_avant = len(avec)
    c.perdues = [p for p in avec if not apres[p]]
    c.date = "/".join(reversed(max([avant[p][1] for p in (c.perdues or avec)], default="").split("-")))
    return c
