"""Type de produit et quantité (colonnes T et S d'Offres, 20/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.formatting import COLONNES, Offre, TYPE_BULBES, TYPE_GRAINES, TYPE_PLANTS, quantite_de, type_produit_de
from core.lots import regrouper_lots


class TypeProduit(unittest.TestCase):
    def test_types(self):
        self.assertEqual(type_produit_de("Sachet de graines"), TYPE_GRAINES)
        self.assertEqual(type_produit_de("Sachet de graines 10 g"), TYPE_GRAINES)
        self.assertEqual(type_produit_de("Bulbe"), TYPE_BULBES)
        self.assertEqual(type_produit_de("Rhizome"), TYPE_BULBES)
        self.assertEqual(type_produit_de("", "Lot de bulbilles", "Rocambole"), TYPE_BULBES)
        self.assertEqual(type_produit_de("", "", "", "https://plantes-avenue.fr/graines/12-graines-de-carotte.html"), TYPE_GRAINES)

    def test_plants_restent_plants(self):
        self.assertEqual(type_produit_de("Racines nues"), TYPE_PLANTS)
        self.assertEqual(type_produit_de("Pot", "bulbe en pot ; Lot/mélange (« set de 2 »)"), TYPE_PLANTS)
        # un plant vendu sur une page rangée sous « graines » reste un plant (contenant renseigné)
        self.assertEqual(type_produit_de("Godet", "", "", "https://x.fr/graines-de-thym/thymus"), TYPE_PLANTS)
        self.assertEqual(type_produit_de(""), TYPE_PLANTS)


class Quantite(unittest.TestCase):
    def test_graines(self):
        self.assertEqual(quantite_de(TYPE_GRAINES, "10 Graines (AB)"), "10 graines")
        self.assertEqual(quantite_de(TYPE_GRAINES, "1 000 graines"), "1000 graines")
        self.assertEqual(quantite_de(TYPE_GRAINES, "Sachet de graines 2,5 g"), "2,5 g")
        self.assertEqual(quantite_de(TYPE_GRAINES, "Sachet de graines 1 kg"), "1 kg")
        self.assertEqual(quantite_de(TYPE_GRAINES, "Paquet de 25"), "25 graines")
        self.assertEqual(quantite_de(TYPE_GRAINES, "Paquet de 2"), "")  # 2 = sachets, pas graines
        self.assertEqual(quantite_de(TYPE_GRAINES, "bio (AB)"), "")

    def test_jamais_devinee_hors_graines(self):
        self.assertEqual(quantite_de(TYPE_PLANTS, "10 graines"), "")
        self.assertEqual(quantite_de(TYPE_BULBES, "10 bulbes"), "10 bulbes")


class Export(unittest.TestCase):
    def test_colonnes_et_lignes(self):
        self.assertEqual(COLONNES[18:20], ["Quantité", "Type de produit"])
        o = Offre("P1", "Carotte", "", "Alsagarden", "u", "3,9", "EUR", "Sachet de graines", "En stock", "",
                  "20/12/2026", "", "À vérifier", "250 Graines (AB)", "", "")
        lignes, _ = regrouper_lots([[str(v) for v in o.ligne()]])
        self.assertEqual(len(lignes[0]), len(COLONNES))
        self.assertEqual(lignes[0][18:20], ["250 graines", "Graines"])


if __name__ == "__main__":
    unittest.main()
