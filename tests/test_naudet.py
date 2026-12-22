"""Pépinières Naudet : kits haie, pots, scions, variétés et remises lus dans les vraies données du site (22/12/2026)."""
import html
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import naudet as N
from core.bdd import Plante
from core.lots import regrouper_lots


def releve(plante, h1, format_, prix, nom="", courte="", remises=()):
    d = {"name": nom or h1, "description_short": courte, "price_amount": prix, "price_without_reduction": prix,
         "availability": "available", "quantity_discounts": list(remises),
         "attributes": {"8": {"group": "Type de plant", "name": format_, "id_attribute": "1"}} if format_ else {}}
    page = f'<h1>{h1}</h1><div data-product="{html.escape(json.dumps(d), quote=True)}"></div>'
    ad = N.Adaptateur.__new__(N.Adaptateur)
    return ad._analyser(plante, "https://www.pepinieres-naudet.com/x/1-x.html", page, "nom latin", "22/12/2026")[0]


BUIS = Plante("P130", "Buis", [], [], "Buxus", "sempervirens", [])
CHENE = Plante("P306", "Chêne vert", [], [], "Quercus", "ilex", [])
SAUGE = Plante("P328", "Sauge de Graham", [], [], "Salvia", "microphylla", [])


class Naudet(unittest.TestCase):
    def test_kit_haie_au_prix_du_plant(self):
        o = releve(BUIS, "Haie de Buis Commun (Buxus Sempervirens)", "10 jeunes plants : taille 10cm", 49.9,
                   courte="Kit haie composé de 10 jeunes plants en godets 400cm3 pour 10 mètres en linéaire")
        l = regrouper_lots([o[0].ligne()])[0][0]
        self.assertEqual((l[5], l[7], l[15], l[16]), ("4,99", "Godet", "10 cm", "10 ; 49,90"))

    def test_collections_ecartees(self):
        """Vraies fiches : trois hortensias, neuf lavandes, vingt arbustes différents."""
        for t in ["Collection 3 Hortensias (Hydrangea Paniculata)", "Collection de 9 Lavandes", "Haie Fleurie - 20 arbustes",
                  "Kit Haie Truffière Uncinatum - 10 Plants"]:
            self.assertEqual(releve(Plante("P1", "X", [], [], "Hydrangea", "paniculata", []), t, "Godet 9cm", 19.9), [])
        for t in ["Haie de Buis Commun (Buxus Sempervirens)", "3 Balisiers panaché 'Mactro' ® Tropicana Gold",
                  "Clématite integrifolia SAPHYRA ® Duo Rose 'Cleminov29'"]:
            self.assertIsNone(N.GROUPE.search(t))

    def test_lot_de_vivaces_inchange(self):
        self.assertEqual(N._lot_naudet("Lot de 3 vivaces", ""), 3)
        self.assertIsNone(N._lot_naudet("Godet - Taille 20/40cm", "Chêne vert"))

    def test_pot_ecrit_dans_le_nom_du_produit(self):
        o = releve(CHENE, "Chêne Vert Melanosporum", "", 30, nom="Chêne Vert Melanosporum - Conteneur 2L (Quercus Ilex)")
        self.assertEqual(o[0].contenant, "Pot 2 L")

    def test_scion(self):
        pecher = Plante("P387", "Pêcher", [], [], "Prunus", "persica", [])
        for f, h in [("Scion de 100 à 150cm", "100-150 cm"), ("Scion de 100cm", "100 cm")]:
            o = releve(pecher, "Pêcher (Prunus persica)", f, 39.9)[0]
            self.assertEqual(o.hauteur_forme, h)
            self.assertIn("Forme : Scion", o.notes)

    def test_variete_entre_guillemets(self):
        o = releve(SAUGE, "Salvia microphylla 'Oriental Dove' ® (Sauge arbustive violette)", "Lot de 3 vivaces", 19.9)
        self.assertEqual(o[0].variete, "Oriental Dove")

    def test_remises(self):
        self.assertEqual(N._degressifs([{"price": "-1.000000", "reduction_type": "percentage", "real_value": 10, "quantity": "2"}]),
                         ["-10 % dès 2"])
        self.assertEqual(N._degressifs([{"price": "4.50", "reduction_type": "amount", "quantity": "10"}]), ["4,50 l'unité dès 10"])


if __name__ == "__main__":
    unittest.main()
