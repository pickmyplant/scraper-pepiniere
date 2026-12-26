"""Un nom commun qui n'est qu'un morceau du nom d'une autre fiche ne rapproche pas (26/12/2026) : « Citron caviar »."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import bdd as B, matching as M   # noqa: E402

CITRONNIER = B.Plante("P302", "Citronnier", ["Citron"], [], "Citrus", "× limon", [])
CAVIAR = B.Plante("P600", "Citron caviar", ["Citronnier caviar"], [], "Citrus", "australasica", [])


class NomDUneAutreFiche(unittest.TestCase):
    def setUp(self):
        self.ancien = M._NOMS
        M._NOMS = [("P302", "citrus limon", "citron"), ("P600", "citrus australasica", "citron caviar"),
                   ("P600", "citrus australasica", "citronnier caviar"), ("P999", "citrus limon", "citron jaune")]

    def tearDown(self):
        M._NOMS = self.ancien

    def test_citron_caviar(self):
        self.assertFalse(M.candidat_nom_commun(CITRONNIER, "Citron Caviar Rose (Agrume rare) Jeune Plant"))
        self.assertTrue(M.candidat_nom_commun(CAVIAR, "Citron Caviar Rose (Agrume rare) Jeune Plant"))

    def test_meme_espece(self):
        self.assertTrue(M.candidat_nom_commun(CITRONNIER, "Citron jaune"))

    def test_citron_seul(self):
        self.assertTrue(M.candidat_nom_commun(CITRONNIER, "Citronnier 'Meyer' en pot"))
        self.assertTrue(M.candidat_nom_commun(CITRONNIER, "Citronnier 'Meyer', à côté du citron caviar"))


if __name__ == "__main__":
    unittest.main()
