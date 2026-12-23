"""Nom commun ou variété d'un autre genre : « Pommier Winter Banana » n'est pas un bananier (22/12/2026).
Lancer : python -m unittest tests.test_autre_genre"""
import unittest

import core.matching as M
from core.bdd import Plante


def plante(genre, espece, nom, autres=()):
    return Plante("P000", nom, list(autres), [], genre, espece, [])


class AutreGenre(unittest.TestCase):
    def test_refuse(self):
        for p, titre in [(plante("Musa", "acuminata", "Bananier", ["Banana"]), "Pommier Winter Banana scion sur porte-greffe M106"),
                         (plante("Wisteria", "floribunda", "Glycine du Japon", ["Fuji"]), "Pommier Fuji"),
                         (plante("Olea", "europaea", "Olivier"), "Poirier Olivier de Serres"),
                         (plante("Vitis", "vinifera", "Vigne"), "Pêcher de vigne blanche"),
                         (plante("Brassica", "oleracea groupe Capitata", "Chou cabus", ["Chou blanc", "Blonde"]), "Laitue Batavia Blonde de Paris"),
                         (plante("Citrus", "× limon", "Citronnier", ["Citron"]), "Poirier Citron des Carmes")]:
            with self.subTest(titre=titre):
                self.assertIsNotNone(M.autre_espece(p, titre))
                self.assertFalse(M.candidat_nom_commun(p, titre))

    def test_garde(self):
        for p, titre in [(plante("Malus", "domestica", "Pommier"), "Pommier Winter Banana"),
                         (plante("Parthenocissus", "quinquefolia", "Vigne vierge"), "Vigne vierge de Virginie"),
                         (plante("Opuntia", "ficus-indica", "Figuier de Barbarie"), "Figuier de Barbarie sans épines"),
                         (plante("Gunnera", "manicata", "Gunnéra", ["Rhubarbe géante"]), "Rhubarbe géante du Brésil"),
                         (plante("Akebia", "quinata", "Akébie", ["Akebia"]), "Vigne chocolat Akebia quinata"),
                         (plante("Musa", "acuminata", "Bananier"), "Bananier Rajapuri")]:
            with self.subTest(titre=titre):
                self.assertIsNone(M.autre_genre(p, titre))
                self.assertTrue(M.candidat_nom_commun(p, titre))

    def test_nom_compose_sans_nom_commun_connu(self):
        for p, titre in [(plante("Parthenocissus", "tricuspidata", "Lierre japonais"), "Vigne vierge japonaise 'Lowii'"),
                         (plante("Pistia", "stratiotes", "Pistia"), "Laitue d'eau"),
                         (plante("Chaenomeles", "speciosa", "Pommier du Japon"), "Cognassier du Japon Nivalis"),
                         (plante("Elaeagnus", "angustifolia", "Chalef"), "Olivier de Bohême"),
                         (plante("Carissa", "macrocarpa", "Carissa"), "Prunier du Natal"),
                         (plante("Waldsteinia", "ternata", "Waldsteinia"), "Fraisier stérile")]:
            with self.subTest(titre=titre):
                self.assertIsNone(M.autre_genre(p, titre))


if __name__ == "__main__":
    unittest.main()
