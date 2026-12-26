"""Un nom de variété d'une autre fiche du même genre, pris en partie, ne rapproche pas le produit (26/12/2026)."""
import unittest

from core import bdd as B, matching as M


def plante(pid, nom, genre, espece, varietes):
    return B.Plante(pid, nom, [], [], genre, espece, B.lire_varietes("\n".join(varietes)), [])


class NomTronque(unittest.TestCase):
    def setUp(self):
        self.avant = M._VARIETES_PAR_GENRE
        M._VARIETES_PAR_GENRE = {"agapanthus": [("P583", "midnight sky"), ("P998", "sky")]}

    def tearDown(self):
        M._VARIETES_PAR_GENRE = self.avant

    def test_nom_plus_long_d_une_autre_fiche(self):
        p = plante("P998", "Agapanthe", "Agapanthus", "inapertus", ["Sky = x"])
        self.assertEqual(M.autre_espece(p, "Agapanthe EverPanthus Midnight Sky"), "P583")
        self.assertIsNone(M.autre_espece(p, "Agapanthe 'Sky'"))

    def test_espece_ecrite_ou_nom_long_aussi_present(self):
        p = plante("P998", "Agapanthe", "Agapanthus", "inapertus", ["Sky = x"])
        self.assertIsNone(M.nom_tronque(p, "Agapanthus inapertus Midnight Sky"))
        q = plante("P583", "Agapanthe hybride", "Agapanthus", "Hybrides", ["Midnight Sky = x"])
        self.assertIsNone(M.nom_tronque(q, "Agapanthe Midnight Sky"))



class Obtenteur(unittest.TestCase):
    def test_nom_d_obtenteur_en_synonyme(self):
        p = plante("P639", "Rosier", "Rosa", "Hybrides de thé", ["Madame A. = x ; Synonymes : Meilland"])
        self.assertIsNone(M.variete_fiches(p, "Rosier Meilland 'Leo Ferré'"))
        self.assertEqual(M.variete_fiches(p, "Rosier Madame A. Meilland"), "Madame A.")


if __name__ == "__main__":
    unittest.main()
