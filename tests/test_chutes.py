"""Pannes silencieuses (core/chutes.py) : offres disparues d'un coup dans un relevé « Complet » (Arborescence, 26/11/2026)."""
import csv
import json
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

import run
from core import chutes
from core.formatting import Offre

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def offre(pid, prix="5,00", lien="https://x.test/u", dispo="En stock"):
    return Offre(pid, "Nom", "", "Pép", lien, prix, "EUR", "", dispo if lien else "", "", "23/12/2026", "", "À vérifier",
                 "" if lien else "Non trouvé", "Genre espece", "")


class Regle(unittest.TestCase):
    def juger(self, avant, apres):
        return chutes.juger({p: (n, "2026-11-24") for p, n in avant.items()}, apres)

    def test_tout_disparu(self):
        c = self.juger({"P1": 4, "P2": 2, "P3": 9, "P4": 0}, {"P1": 0, "P2": 0, "P3": 0, "P4": 0})
        self.assertTrue(c.panne)
        self.assertEqual((c.perdues, c.avant, c.apres, c.date), (["P1", "P2", "P3"], 15, 0, "24/11/2026"))

    def test_moitie_des_plantes_ne_suffit_pas(self):
        self.assertFalse(self.juger({f"P{i}": 1 for i in range(6)}, {f"P{i}": i % 2 for i in range(6)}).panne)

    def test_deux_plantes_ne_suffisent_pas(self):
        self.assertFalse(self.juger({"P1": 2, "P2": 1}, {"P1": 0, "P2": 0}).panne)

    def test_formats_regroupes_simple_baisse(self):
        c = self.juger({"P1": 20, "P2": 20}, {"P1": 5, "P2": 6})
        self.assertEqual((c.panne, c.baisse), (False, True))

    def test_plante_absente_du_releve_precedent(self):
        self.assertFalse(self.juger({}, {"P1": 0, "P2": 0, "P3": 0}).panne)

    def test_offre(self):
        self.assertTrue(chutes.est_offre("u", "", "Rupture"))
        self.assertFalse(chutes.est_offre("u", "", "En stock"))   # prix devenu illisible
        self.assertFalse(chutes.est_offre("", "", ""))

    def test_offre_deplacee_comptee_a_l_origine(self):
        r = {"ID": "P1041", "Notes": "Déplacé depuis P614", "Lien du produit": "u", "Prix": "5", "Disponibilité": "En stock"}
        self.assertEqual(chutes.compter([r]), {"P614": 1})


class VraisReleves(unittest.TestCase):
    def test_arborescence_26_novembre(self):
        """Lot 1 du 26/11 : 54 plantes sur 54 vidées, marqué alors comme réussi."""
        dossier = os.path.join(ICI, "releves")
        def lire(i):
            with open(os.path.join(dossier, i + ".tsv"), encoding="utf-8", newline="") as f:
                return chutes.compter(csv.DictReader(f, delimiter="\t"))
        avant = {}
        for n in range(1, 7):
            avant.update({p: (k, "2026-11-24") for p, k in lire(f"ARB-2026-11-24-AUTO-L{n}").items()})
        c = chutes.juger(avant, lire("ARB-2026-11-26-AUTO-L1"))
        self.assertTrue(c.panne)
        self.assertEqual((len(c.perdues), c.plantes_avant, c.apres), (54, 54, 0))


class Relevé(unittest.TestCase):
    """run.py de bout en bout, avec un faux adaptateur, dans un dossier vide."""
    PLANTES = ["P001", "P002", "P003", "P004", "P005"]

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        ancien = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, ancien)
        with open("plantes.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([[p, "Nom", "", "", "Genre", "espece", ""] for p in self.PLANTES])

    def lancer(self, rid, vendues):
        class Adaptateur:
            http = types.SimpleNamespace(nb_requetes=0)

            def releve(self, plante, jour):
                return [offre(plante.id) if plante.id in vendues else offre(plante.id, "", "")], []
        module = types.SimpleNamespace(NOM="Pép", PREFIXE="ZZZ", Adaptateur=Adaptateur)
        argv = ["run.py", "--pepiniere", "arborescence", "--plantes", "plantes.csv", "--releve", rid, "--silencieux"]
        env = {k: v for k, v in os.environ.items() if not k.startswith("GITHUB_")}
        with mock.patch.dict(sys.modules, {"adapters.arborescence": module}), mock.patch.object(sys, "argv", argv), \
                mock.patch.dict(os.environ, env, clear=True), mock.patch.object(run, "journal", lambda s: "journal"):
            run.main()
        fiche = json.load(open(f"releves/{rid}.json", encoding="utf-8"))
        with open(f"releves/{rid}.tsv", encoding="utf-8", newline="") as f:
            ids = [r["ID"] for r in csv.DictReader(f, delimiter="\t")]
        self.assertEqual(fiche["nb_lignes"], len(ids))   # l'import refuse un relevé dont le nombre de lignes diffère
        return fiche, ids

    def test_panne_puis_correction(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES[:4])
        for jour in ("2026-11-26", "2026-12-01"):   # signalée à chaque relevé, pas seulement au premier
            fiche, ids = self.lancer(f"ZZZ-{jour}-AUTO-L1", ["P004"])
            self.assertEqual(fiche["resultat"], "Partiel")
            self.assertIn("Panne probable : 4 offres au relevé du 24/11/2026, 1 aujourd'hui", fiche["erreurs"])
            self.assertEqual((fiche["plantes"], ids), (["P004", "P005"],) * 2)   # P001-P003 gardées dans la Sheet
        fiche, ids = self.lancer("ZZZ-2026-12-23-AUTO-L1", self.PLANTES[:4])
        self.assertEqual((fiche["resultat"], fiche["erreurs"], ids), ("Complet", "", self.PLANTES))

    def test_disparition_acceptee(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES)
        os.makedirs("data")
        with open("data/chutes_acceptees.txt", "w", encoding="utf-8") as f:
            f.write("# commentaire\nAAA 2027-01-01\nZZZ 2026-11-25  # boutique vidée, vu sur le site\n")
        fiche, ids = self.lancer("ZZZ-2026-11-26-AUTO-L1", [])
        self.assertEqual((fiche["resultat"], ids), ("Complet", self.PLANTES))

    def test_essai_non_concerne(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES)
        self.assertEqual(self.lancer("ZZZ-2026-11-26-ESSAI", [])[0]["resultat"], "Complet")


if __name__ == "__main__":
    unittest.main()
