"""Synonyme latin revendiqué par deux fiches (29/12/2026) : l'adresse du vendeur l'emporte (data/hors_plante.csv)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from adapters import ripaud as R   # noqa: E402
from core import bdd as B   # noqa: E402
from core import matching as M   # noqa: E402

URL = "https://www.ripaudpepinieres.com/fruitiers/1735-malus-communis-reine-des-reinettes.html"
POIRIER = B.Plante("P390", "Poirier", [], ["Malus communis"], "Pyrus", "communis", [])
POMMIER = B.Plante("P470", "Pommier", [], ["Malus communis"], "Malus", "domestica", [])


class SynonymePartage(unittest.TestCase):
    def test_ripaud_pommier(self):
        fiche = {"nom": "Pommier Reine des reinettes", "retiree": False,
                 "decls": [{"libelle": "Racines nues Scion", "prix": 20.0, "dispo": True, "choisie": True}]}
        a = R.Adaptateur.__new__(R.Adaptateur)
        offres, ecarts = a._analyser(POIRIER, URL, fiche, "29/12/2026")
        self.assertEqual(offres, [])
        self.assertTrue(ecarts)
        offres, _ = a._analyser(POMMIER, URL, fiche, "29/12/2026")
        self.assertEqual([o.id for o in offres], ["P470"])

    def test_les_poires_restent(self):
        url = "https://www.ripaudpepinieres.com/fruitiers/1-pyrus-communis-williams.html"
        self.assertTrue(M.latin_sur_fiche(POIRIER, ["PYRUS communis Williams"], url=url, titre="PYRUS communis Williams"))

    def test_bergamotier(self):
        url = "https://www.ripaudpepinieres.com/agrumes/991-citrus-bergamia.html"
        citron = B.Plante("P302", "Citronnier", [], ["Citrus bergamia"], "Citrus", "× limon", [])
        berga = B.Plante("P723", "Bergamotier", [], [], "Citrus", "bergamia", [])
        self.assertFalse(M.latin_sur_fiche(citron, ["CITRUS bergamia"], url=url, titre="CITRUS bergamia"))
        self.assertTrue(M.latin_sur_fiche(berga, ["CITRUS bergamia"], url=url, titre="CITRUS bergamia"))


if __name__ == "__main__":
    unittest.main()
