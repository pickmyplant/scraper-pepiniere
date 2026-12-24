"""Recherches par variété limitées (24/12/2026), pour les sites où l'on interroge le moteur variété par variété quand la plante est introuvable.

Planfor a refusé l'accès (403) le 23/12/2026 après 4 h 30 : 1 031 plantes absentes du site donnaient jusqu'à 8 083 recherches de variétés, et ce
nombre grandit avec chaque variété créée dans la BDD. Règle : toutes les variétés déjà vendues par la pépinière (relevés enregistrés), sans
limite, puis au plus LIMITE autres, les plus vendues chez les autres pépinières."""
import csv
import glob
import os
import re

from core.matching import norm

LIMITE = 3
_DEPLACE = re.compile(r"Déplacé depuis (P\d+)")
_VENDU = re.compile(r"(?:Vendu sous|Variété trouvée) : ([^;(]*)")
_NOM = re.compile(r"([A-Z0-9]+)-(\d{4}-\d{2}-\d{2})-(.+)\.tsv$")


def _lignes(chemin):
    """(plante du relevé, variété, noms du vendeur) des offres d'un relevé."""
    try:
        with open(chemin, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r.get("Lien du produit") and r.get("ID"):
                    notes = r.get("Notes") or ""
                    m = _DEPLACE.search(notes)
                    yield m.group(1) if m else r["ID"], r.get("Variété") or "", [x.strip() for x in _VENDU.findall(notes)]
    except (OSError, csv.Error):
        return


def _fichiers(dossier, avant=""):
    """[(préfixe, date, reste du nom, chemin)] des relevés, essais exclus ; avant : seulement ceux d'avant cette date (mesures)."""
    res = []
    for f in glob.glob(os.path.join(dossier, "*.tsv")):
        m = _NOM.match(os.path.basename(f))
        if m and not f.endswith("_anomalies.tsv") and "ESSAI" not in f and not (avant and m.group(2) >= avant):
            res.append((*m.groups(), f))
    return sorted(res)


class Varietes:
    """Choix des variétés à chercher pour une pépinière (préfixe de ses relevés). Les relevés sont lus à la première demande."""

    def __init__(self, prefixe, dossier="releves", limite=LIMITE, avant=""):
        self.prefixe, self.dossier, self.limite, self.avant = prefixe, dossier, limite, avant
        self.vendues = self.ailleurs = None

    def _lire(self):
        self.vendues, self.ailleurs, derniers = {}, {}, {}
        for prefixe, date, lot, chemin in _fichiers(self.dossier, self.avant):
            if prefixe == self.prefixe:   # tous les relevés : une variété en rupture aujourd'hui peut revenir
                for pid, variete, vendus in _lignes(chemin):
                    for nom in [variete] + vendus:
                        if nom:
                            self.vendues.setdefault(pid, {}).setdefault(norm(nom), nom)
            elif os.path.getsize(chemin) > 400:   # dernier relevé non vide de chaque lot des autres pépinières
                derniers[prefixe, lot] = chemin
        for (prefixe, _), chemin in derniers.items():
            for pid, variete, _ in _lignes(chemin):
                self.ailleurs.setdefault(pid, {}).setdefault(norm(variete), set()).add(prefixe)

    def a_chercher(self, plante, utile=lambda nom: True):
        """(noms à chercher, nombre de variétés laissées de côté, plante déjà vendue ici ?). utile : filtre des noms trop généraux."""
        if self.vendues is None:
            self._lire()
        vendues, ailleurs = self.vendues.get(plante.id, {}), self.ailleurs.get(plante.id, {})
        connues, autres = [], []
        for v in plante.varietes:
            if utile(v.nom):
                (connues if any(norm(n) in vendues for n in [v.nom] + v.synonymes) else autres).append(v)
        noms = [v.nom for v in connues]
        noms += [n for k, n in vendues.items() if utile(n) and k not in {norm(x) for x in noms}]   # nom du vendeur, parfois absent de Fiches
        autres.sort(key=lambda v: -len(set().union(*(ailleurs.get(norm(n), set()) for n in [v.nom] + v.synonymes))))
        return noms + [v.nom for v in autres[:self.limite]], max(0, len(autres) - self.limite), bool(vendues)
