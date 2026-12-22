"""La Pépinière du Fruitier : porte-greffe lu dans les vraies déclinaisons du site (22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import lapepinieredufruitier as L
from core.bdd import Plante

CERISIER = Plante("P471", "Cerisier", [], [], "Prunus", "avium", [])


def releve(titre, declinaisons, plante=CERISIER):
    """Offres d'une fiche, sans visiter le site ; declinaisons : [(libellé, prix, en stock)]."""
    ad = L.Adaptateur.__new__(L.Adaptateur)
    ad.declinaisons = {1: [{"libelle": l, "prix": (p, ""), "stock": s} for l, p, s in declinaisons]}
    fiche = {"id": 1, "url": "https://lapepinieredufruitier.fr/produit/x/", "titre": titre, "court": "", "texte": "",
             "categories": [], "prix": ("19.50", ""), "stock": True, "achetable": True, "variable": True}
    return ad._analyser(plante, fiche, "22/12/2026")[0]


SCION = "Forme de l'arbre: Scion ~ 1 à 2m., Porte-greffe du cerisier: "


class PorteGreffe(unittest.TestCase):
    def test_nom_court(self):
        for lu, attendu in [("GiselA 5, taille adulte 2,5m.", "GiselA 5"), ("Franc, taille adulte, plus de 6m.", "Franc"),
                            ("Cognassier BA29, taille adulte 3m.", "Cognassier BA29"), ("Colt, taille adulte 4.5m ", "Colt"),
                            ("Scion racine nue greffé sur D. lotus", "D. lotus"),
                            ("Plant en pot de 4.5L greffé sur D. virginiana (Plant environ 50cm)", "D. virginiana"),
                            ("Greffé sur châtaignier de semis", "châtaignier de semis"), ("", "")]:
            self.assertEqual(L._nom_greffe(lu), attendu)

    def test_deux_porte_greffes_deux_prix(self):
        o = releve("Cerisier ‘Burlat’", [(SCION + "Franc, taille adulte plus de 6m.", "19.50", True),
                                         (SCION + "GiselA 5, taille adulte 2,5m.", "22.00", True)])
        self.assertEqual([(x.prix, x.contenant, x.hauteur_forme) for x in o],
                         [("19,50", "Racines nues", "1-2 m, greffé sur Franc"),
                          ("22,00", "Racines nues", "1-2 m, greffé sur GiselA 5")])

    def test_libelle_stable_quand_l_autre_est_en_rupture(self):
        o = releve("Cerisier ‘Burlat’", [(SCION + "Franc, taille adulte plus de 6m.", "19.50", True),
                                         (SCION + "GiselA 5, taille adulte 2,5m.", "22.00", False)])
        self.assertEqual([x.hauteur_forme for x in o], ["1-2 m, greffé sur Franc"])

    def test_un_seul_porte_greffe_inchange(self):
        o = releve("Cerisier ‘Burlat’", [(SCION + "Franc, taille adulte plus de 6m.", "19.50", True)])
        self.assertEqual([x.hauteur_forme for x in o], ["1-2 m"])


class Groupes(unittest.TestCase):
    def test_collection_ecartee(self):
        self.assertEqual(releve("Collection de 3 cerisiers", [(SCION + "Franc", "50.00", True)]), [])


if __name__ == "__main__":
    unittest.main()
