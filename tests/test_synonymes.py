"""Synonymes de l'onglet Variétés séparés par « , » ou « ; » (25/12/2026) : core/bdd.py, core/matching.py et outils/corriger_offres.py."""
import os
import sys
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402
from core import matching as M   # noqa: E402
from core.bdd import Plante, lire_synonymes, lire_varietes   # noqa: E402

O = " = (onglet Variétés) ; Synonymes : "


def plante(nom, genre, espece, *varietes):
    return Plante("P999", nom, [], [], genre, espece, lire_varietes("\n".join(varietes)))


class Synonymes(unittest.TestCase):
    def test_virgule_et_point_virgule(self):
        for texte, voulu in [("A, B", ["A", "B"]), ("A ; B ; C", ["A", "B", "C"]), ("Kadota, kadota ; Florentine", ["Kadota", "kadota", "Florentine"]),
                             ("Mûrier platane ; Morus kagayamae 'Fruitless' (nom du commerce)", ["Mûrier platane", "Morus kagayamae 'Fruitless' (nom du commerce)"]),
                             ("Goutte d or, Goutte d'or ; Dorée ; Figue d'or", ["Goutte d or", "Goutte d'or", "Dorée", "Figue d'or"]), ("A ;", ["A"])]:
            self.assertEqual(lire_synonymes("X" + O + texte), voulu, texte)
            self.assertEqual(lire_varietes("X" + O + texte)[0].synonymes, voulu, texte)

    def test_point_virgule_dans_un_nom(self):
        self.assertEqual(lire_synonymes("X" + O + "A (RHS ; Monrovia) ; « B ; C » ; D (jamais fermé ; E"),
                         ["A (RHS ; Monrovia)", "« B ; C »", "D (jamais fermé", "E"])

    def test_ligne_de_fiches(self):
        """Dans Fiches, « ; » sépare aussi les autres renseignements."""
        self.assertEqual(lire_synonymes("Rajapuri = bananier (Canarius ; IJCMAS) ; Synonymes : Raja Puri, Rajapuri Bale ; souche rustique en zone 8 ; Rusticité : -5 °C"),
                         ["Raja Puri", "Rajapuri Bale"])
        self.assertEqual(lire_synonymes("Bing = grosse cerise ; Fruits : rouge"), [])

    def test_vrai_nom_avant_le_synonyme_d_une_autre(self):
        f = K.Analyse._fiche("Alpenglühen" + O + "Glowing Embers\nGlowing Embers = (onglet Variétés)")
        self.assertEqual(f[K.cle("Glowing Embers")], "Glowing Embers")

    def test_synonyme_qui_decrit_la_plante(self):
        romarin = plante("Romarin", "Salvia", "rosmarinus", "Prostratus" + O + "Prostrata Group ; Romarin rampant", "Corsican Blue = x")
        self.assertEqual(M.variete_fiches(romarin, "Romarin rampant Corsican Blue"), "Corsican Blue")
        self.assertEqual(M.variete_fiches(romarin, "Romarin rampant en pot"), "Prostratus")
        prunier = plante("Prunier", "Prunus", "domestica", "Mirabelles" + O + "Mirabelle ; Mirabellier", "Mirabelle de Nancy = x",
                         "Saint-Julien" + O + "Prunus insititia ; St Julien")
        self.assertEqual(M.variete_fiches(prunier, "Mirabellier Mirabelle de Nancy"), "Mirabelle de Nancy")
        self.assertEqual(M.variete_fiches(prunier, "Mirabellier en pot"), "Mirabelles")
        self.assertIsNone(M.variete_fiches(prunier, "Prunier Madame Bonnard St Julien"))


if __name__ == "__main__":
    unittest.main()
