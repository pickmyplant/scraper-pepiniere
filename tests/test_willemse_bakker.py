"""Willemse et Bakker (même plateforme) : poids d'un sachet, bulbes, formats « #1 » (vraies déclinaisons, 22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import bakker as B
from adapters import willemse as W
from core.bdd import Plante
from core.lots import regrouper_lots


def releve(m, titre, latin, formats, genre, espece):
    """formats : (titre de la déclinaison, prix, référence) ; rend les lignes du relevé, lots regroupés."""
    pl = Plante(id="P001", nom_commun="Plante", autres_noms=[], synonymes_latins=[], genre=genre, espece=espece, varietes=[])
    p = {"handle": "x", "titre": titre, "variantes": [{"titre": t, "prix": x, "barre": None, "dispo": True,
                                                       "volumineux": False, "ref": r} for t, x, r in formats]}
    a = object.__new__(m.Adaptateur)   # sans réseau
    offres, _ = a._analyser(pl, m.BASE + "/products/x", p, latin, "22/12/2026")
    return regrouper_lots([o.ligne() for o in offres])[0]


class DeuxSites(unittest.TestCase):
    def pour_chaque(self, f):
        for m in (W, B):
            with self.subTest(m.NOM):
                f(m)

    def test_poids_du_sachet(self):
        def f(m):   # chou de Milan Gros des Vertus : 1,99 € le sachet, et non 0,66 €
            r = releve(m, "Chou de Milan Gros des Vertus 2", "Brassica oleracea",
                       [("Le sachet de 3g / ±900 graines", "1.99", "1")], "Brassica", "oleracea")
            self.assertEqual([(x[5], x[7], x[16], x[18], x[19]) for x in r],
                             [("1,99", "Sachet de graines", "", "900 graines", "Graines")])
        self.pour_chaque(f)

    def test_plusieurs_sachets(self):
        def f(m):   # carotte de Colmar : quatre sachets, quatre lignes
            r = releve(m, "Carotte De Colmar à coeur rouge 2", "Daucus carota",
                       [("Le sachet / ±500 graines enrobées", "7.58", "000372"), ("Le sachet de 60g / ±48000 graines", "15.12", "000349"),
                        ("Le sachet de 5g / ±4000 graines", "1.50", "000327"), ("Le sachet / ±200 graines enrobées", "3.99", "000833")],
                       "Daucus", "carota")
            self.assertEqual([(x[5], x[16], x[18]) for x in r],
                             [("1,50", "", "4000 graines"), ("3,99", "", "200 graines"),
                              ("7,58", "", "500 graines"), ("15,12", "", "48000 graines")])
        self.pour_chaque(f)

    def test_bulbes(self):
        def f(m):
            r = releve(m, "Canna Tropical Yellow", "Canna indica", [("Le sachet de 10 bulbes / circ. 10-11cm", "7.99", "1")],
                       "Canna", "indica")
            self.assertEqual([(x[5], x[7], x[16], x[19]) for x in r], [("0,80", "Bulbe", "10 ; 7,99", "Bulbes, racines et lots")])
            r = releve(m, "Oignon", "Allium cepa", [("Le sachet de 500g de bulbes / Ø 25-40mm", "10.50", "1")], "Allium", "cepa")
            self.assertEqual([(x[5], x[7], x[16], x[18]) for x in r], [("10,50", "Bulbe", "", "500 g")])
        self.pour_chaque(f)

    def test_nombre_de_plantes(self):
        for t, n in (("Le paquet de 20 racines nues", 20), ("Les 2 paquets de 20 racines nues", 40), ("Les 3 pots / 9cm", 3),
                     ("Le lot de 2", 2), ("Le sachet de 100g / ±70 graines", None), ("Le sachet de 0,2g / 6 graines", None), ("Le sachet de 7 graines", None),
                     ("Le sachet d'un bulbe / calibre I", None), ("Le pot / 9cm #1", None)):
            self.pour_chaque(lambda m: self.assertEqual(m._format(t)[2], n, t))

    def test_meme_format_deux_references(self):
        def f(m):   # verveine nodiflore : deux références du même pot, vrai écart de prix du site
            r = releve(m, "Verveine nodiflore Phyla rampant", "Phyla nodiflora",
                       [("Le pot / 9cm", "6.99", "026349"), ("Le pot / 9cm #1", "9.50", "029622"),
                        ("Le pot / 9cm #1, vendu par lot de 2", "18.05", "029622-2")], "Phyla", "nodiflora")
            self.assertEqual([(x[5], x[7]) for x in r], [("6,99", "Pot 9 cm"), ("9,50", "Pot 9 cm")])
            self.assertIn("Réf. 026349", r[0][13])
            self.assertIn("Réf. 029622", r[1][13])
        self.pour_chaque(f)


if __name__ == "__main__":
    unittest.main()
