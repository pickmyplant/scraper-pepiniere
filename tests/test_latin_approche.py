"""Nom latin à 1 ou 2 lettres près : faute de frappe gardée, espèce d'une autre fiche refusée (22/12/2026).
Lancer : python -m unittest tests.test_latin_approche"""
import unittest
from unittest import mock

import core.matching as M
from core.bdd import Plante

ESPECES = {"prunus": {"serrula": ("P625", set()), "serrulata": ("P614", set())},
           "citrus": {"limon": ("P302", set()), "limonia": ("P952", set())},
           "acer": {"saccharum": ("P1195", set()), "saccharinum": ("P1181", set())},
           "vinca": {"minor": ("P865", set()), "major": ("P1232", set())},
           "tropaeolum": {"majus": ("P220", set()), "minus": ("P046", set())},
           "olea": {"europaea": ("P109", set())}}


def plante(pid, genre, espece, synonymes=(), equivalences=()):
    return Plante(pid, "", [], list(synonymes), genre, espece, [], list(equivalences))


class LatinApproche(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(M, "_ESPECES", ESPECES)
        p.start()
        self.addCleanup(p.stop)

    def test_espece_d_une_autre_fiche_refusee(self):
        for pid, genre, espece, ecrit in [("P625", "Prunus", "serrula", "Prunus serrulata 'Kanzan'"),
                                          ("P614", "Prunus", "serrulata", "Prunus serrula"),
                                          ("P952", "Citrus", "× limonia", "Citrus x limon"),
                                          ("P1195", "Acer", "saccharum", "Acer saccharinum"),
                                          ("P1181", "Acer", "saccharinum", "Acer saccharum"),
                                          ("P865", "Vinca", "minor", "Vinca major 'Variegata'"),
                                          ("P046", "Tropaeolum", "minus", "Tropaeolum majus")]:
            with self.subTest(ecrit=ecrit, plante=pid):
                self.assertIsNone(M.latin_approche(plante(pid, genre, espece), [ecrit]))

    def test_faute_de_frappe_gardee(self):
        self.assertEqual(M.latin_approche(plante("P109", "Olea", "europaea"), ["Olivier", "Olea europea"]), "Olea europea")
        self.assertEqual(M.latin_approche(plante("P614", "Prunus", "serrulata"), ["Prunus serulata"]), "Prunus serulata")
        self.assertEqual(M.latin_approche(plante("P302", "Citrus", "× limon"), ["Citrus lemon"]), "Citrus lemon")

    def test_faute_de_frappe_apres_une_autre_espece(self):
        # la recherche continue après le nom refusé
        self.assertEqual(M.latin_approche(plante("P865", "Vinca", "minor"), ["Vinca major", "Vinca minnor"]), "Vinca minnor")

    def test_synonyme_ou_equivalence_de_la_plante(self):
        self.assertIsNone(M.latin_approche(plante("P952", "Citrus", "× limonia", ["Citrus limon var. limonia"]), ["Citrus limon"]))
        self.assertEqual(M.latin_approche(plante("P952", "Citrus", "× limonia", ["Citrus limon"]), ["Citrus limon"]), "Citrus limon")
        self.assertEqual(M.latin_approche(plante("P046", "Tropaeolum", "minus", (), ["Tropaeolum majus"]),
                                          ["Tropaeolum majus"]), "Tropaeolum majus")

    def test_fiche_inconnue_de_la_base(self):
        with mock.patch.object(M, "_ESPECES", {}):
            self.assertEqual(M.latin_approche(plante("P625", "Prunus", "serrula"), ["Prunus serrulata"]), "Prunus serrulata")


if __name__ == "__main__":
    unittest.main()
