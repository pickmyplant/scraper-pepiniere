"""Au coin du fruit : un pommier écrit « Pyrus communis » par le site reste un pommier (26/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from adapters import aucoindufruit as A   # noqa: E402
from core import bdd as B   # noqa: E402

FICHE = {"ld": {"name": "Pommier Akane"}, "h1": "",
         "produit": {"species": {"name": "Pommier", "latinName": "Pyrus communis"}, "variety": {"name": "Akane"}}}
URL = "https://aucoindufruit.fr/pepiniere/pommier/akane"


def plante(pid, nom, genre, espece):
    return B.Plante(pid, nom, [], [], genre, espece, [])


class Pommier(unittest.TestCase):
    def test_latin_faux(self):
        a = A.Adaptateur.__new__(A.Adaptateur)
        offres, ecarts = a._analyser(plante("P390", "Poirier", "Pyrus", "communis"), URL, FICHE, "26/12/2026")
        self.assertEqual(offres, [])
        self.assertIn("Malus domestica", ecarts[0][1])
        offres, _ = a._analyser(plante("P470", "Pommier", "Malus", "domestica"), URL, FICHE, "26/12/2026")
        self.assertEqual(offres[0].id, "P470")
        self.assertIn("Pyrus communis", offres[0].notes)

    def test_les_poiriers_ne_changent_pas(self):
        self.assertEqual(A.latin_corrige("poirier", "Pyrus communis"), "Pyrus communis")
        self.assertEqual(A.latin_corrige("nashi", "Pyrus pyrifolia"), "Pyrus pyrifolia")
        self.assertEqual(A.latin_corrige("pommier", "Malus domestica"), "Malus domestica")


if __name__ == "__main__":
    unittest.main()
