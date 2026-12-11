"""Rapprochement par la variété refusé quand le produit est une autre espèce (remarque 190, 10/12/2026).
Lancer : python -m unittest tests.test_autre_espece"""
import unittest
from unittest import mock

import core.matching as M
from core.bdd import Plante, Variete

ESPECES = {"cornus": {"alba": ("P747", {"aurea"}), "mas": ("P731", {"aurea", "golden glory"})},
           "tamarix": {"tetrandra": ("P589", {"africana"}), "africana": ("P081", set())},
           "hosta": {"sieboldiana": ("P999", {"frances williams"})},
           "clematis": {"montana": ("P774", set())},
           "picea": {"pungens": ("P463", {"glauca", "glauca globosa"}), "glauca": ("P613", {"conica"})}}


def plante(pid, genre, espece, varietes):
    return Plante(pid, "", [], [], genre, espece, [Variete(v) for v in varietes])


class AutreEspece(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(M, "_ESPECES", ESPECES)
        p.start()
        self.addCleanup(p.stop)

    def test_cultivar_d_une_autre_fiche(self):
        self.assertEqual(M.autre_espece(plante("P747", "Cornus", "alba", ["Aurea"]), "Cornus mas ‘Aurea’"), "mas")

    def test_variete_au_nom_d_une_autre_espece(self):
        self.assertEqual(M.autre_espece(plante("P589", "Tamarix", "tetrandra", ["Africana"]), "TAMARIX africana"), "africana")
        self.assertIsNone(M.variete_fiches(plante("P589", "Tamarix", "tetrandra", ["Africana"]), "TAMARIX africana"))

    def test_groupe_hybride(self):
        p = plante("P845", "Hosta", "Hybrides horticoles", ["Frances Williams", "Francee"])
        self.assertEqual(M.autre_espece(p, "Hosta sieboldiana frances williams"), "sieboldiana")
        self.assertIsNone(M.autre_espece(p, "Hosta fortunei Francee"))

    def test_nom_du_groupe_accepte(self):
        p = plante("P1037", "Clematis", "Groupe Montana", ["Mayleen"])
        self.assertIsNone(M.autre_espece(p, "Clematis montana Mayleen"))

    def test_espece_de_la_fiche_citee(self):
        p = plante("P463", "Picea", "pungens", ["Glauca Globosa"])
        self.assertIsNone(M.autre_espece(p, "Picea pungens Glauca Globosa"))

    def test_raccourci_commercial_garde(self):
        # « Picea conica » = Picea glauca 'Conica' : la fiche P613 garde son offre
        self.assertIsNone(M.autre_espece(plante("P613", "Picea", "glauca", ["Conica"]), "PICEA conica Sander's Blue"))


class HorsPlante(unittest.TestCase):
    def test_regles(self):
        self.assertTrue(M.hors_plante("P754", ["Spiraea arguta 'Graciosa'"]))
        self.assertTrue(M.hors_plante("P934", ["Rosa x alba 'Suaveolens'"]))
        self.assertIsNone(M.hors_plante("P934", ["Rosa rugosa 'Alba'"]))
        self.assertEqual(M.hors_plante("P695", ["R. banksiae lutea"])[0], "P245")
        self.assertIsNone(M.hors_plante("P908", ["Iris germanica 'Accent'"]))


if __name__ == "__main__":
    unittest.main()
