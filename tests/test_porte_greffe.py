"""Aatreeshop et La Ferme de Margaux : porte-greffe dans la taille quand il sépare deux offres (22/12/2026), d'après les vraies
déclinaisons des sites (Gloster, Gieser Wildeman, Canada blanc de la Creuse)."""
import html
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import aatreeshop as A
from adapters import lafermedemargaux as F
from core.bdd import Plante

POMMIER = Plante("P470", "Pommier", [], [], "Malus", "domestica", [])


def aatreeshop(titre, decl):
    """decl : [(nom, prix, hauteur)]"""
    page = f"<h1>{titre}</h1>" + "".join(
        f'<div class="prod variant"><h4>{n}</h4><div class="price-container">€ {p}</div><span class="measure">{h}</span>'
        f'<input name="prod_qty"></div>' for n, p, h in decl)
    ad = A.Adaptateur.__new__(A.Adaptateur)
    return ad._analyser(POMMIER, {"url": A.BASE + "/x/a-1-1", "slug": "pommier-x"}, titre, page, "", "22/12/2026")[0]


def margaux(variations):
    """variations : [(porte-greffe, prix, en stock)]"""
    v = [{"attributes": {"attribute_pg": k}, "display_price": p, "display_regular_price": p, "is_in_stock": s} for k, p, s in variations]
    page = f'<p>mesure entre 90 et 142 cm</p><form data-product_variations="{html.escape(json.dumps(v), quote=True)}"></form>'
    c = {"titre": "Pommier Canada blanc de la Creuse", "url": F.BASE + "/x/", "latin": "Malus domestica", "variete": "Canada blanc de la Creuse",
         "rubriques": [], "prix": 20, "devise": "EUR", "stock": True}
    return F.Adaptateur.__new__(F.Adaptateur)._analyser(POMMIER, c, page, "22/12/2026")[0]


class Aatreeshop(unittest.TestCase):
    def test_noms(self):
        for nom, attendu in [("Pommier 'Gloster' - Scion, 1 an sur porte-greffe Bitterfeld", "Bittenfelder"),
                             ("Pommier 'Adersleber Calville - Scion 1 an sur Bitt., cont.", "Bittenfelder"),
                             ("Pommier 'Gloster'- Scion 1 an sur MM106", "MM106"), ("Pommier 'X' - Scion, 1 ans B9 cont.", "B9"),
                             ("Prunier 'X' - Scion, 1 ans sur St. Juliens, en cont.", "Saint-Julien"),
                             ("Poirier 'X' - Scion 1 ans en conteneur, semis", "semis"),
                             ("Groseillier 'Rovada' - 100 CM sur tige, en pot", ""), ("Pommier 'Gloster' - Demi-tige, 2-ans", "")]:
            self.assertEqual(A.porte_greffe(nom), attendu, nom)

    def test_deux_porte_greffes(self):
        o = aatreeshop("Pommier 'Gloster'", [("Pommier 'Gloster'- Scion 1 an sur MM106", "18,95", "80-100 cm"),
                                             ("Pommier 'Gloster' - Scion, 1 an sur porte-greffe Bitterfeld", "17,50", "80-100 cm"),
                                             ("Pommier 'Gloster' - Scion 1 an sur MM106 en cont.", "18,95", "80-100 cm")])
        self.assertEqual([(x.prix, x.contenant, x.hauteur_forme) for x in o],
                         [("17,50", "Racines nues", "80-100 cm, greffé sur Bittenfelder"),
                          ("18,95", "Racines nues", "80-100 cm, greffé sur MM106"), ("18,95", "Conteneur", "80-100 cm")])

    def test_l_age_reste_dans_les_notes(self):
        """1 an et 2 ans : la colonne « Âge » les distingue, le porte-greffe n'est pas ajouté."""
        o = aatreeshop("Poirier 'Gieser Wildeman'", [("'Gieser Wildeman' - Scion, 1 ans sur porte-greffe semis", "18,50", ""),
                                                     ("Poirier 'Gieser Wildeman' - Scion, 2 ans", "23,50", "")])
        self.assertEqual([x.hauteur_forme for x in o], ["Scion", "Scion"])
        self.assertIn("Forme : Scion, 1 an", o[0].notes)
        self.assertIn("Forme : Scion, 2 ans", o[1].notes)

    def test_meme_age_porte_greffe_non_ecrit(self):
        o = aatreeshop("Pommier 'Holstein'", [("Pommier 'Holstein' - Scion 2 ans", "23,50", ""), ("Pommier 'Holstein' - Scion, 2 ans sur Bitterfeld", "23,50", "")])
        self.assertEqual({x.hauteur_forme for x in o}, {"Scion", "Scion, greffé sur Bittenfelder"})


class Margaux(unittest.TestCase):
    def test_deux_porte_greffes(self):
        o = margaux([("Petit arbre (2 à 3 m) (m26)", 20, True), ("Grand arbre (5 à 6 m et +) (franc bit.)", 12, True)])
        self.assertEqual([(x.prix, x.hauteur_forme) for x in o],
                         [("12,00", "90-142 cm, greffé sur Franc bit."), ("20,00", "90-142 cm, greffé sur M26")])

    def test_un_seul_porte_greffe(self):
        self.assertEqual([x.hauteur_forme for x in margaux([("(m26)", 20, True)])], ["90-142 cm"])


if __name__ == "__main__":
    unittest.main()
