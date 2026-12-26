"""Un même produit à deux prix (lot dp-a, 24/12/2026) : vraies pages du Jardin de Pascal et d'Aatreeshop (tests/pages/)."""
import os
import sys
import unittest
from collections import defaultdict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

from adapters import aatreeshop as A
from adapters import lejardindepascal as J
from core.bdd import Plante


def page(nom):
    with open(os.path.join(RACINE, "tests", "pages", nom), encoding="utf-8") as f:
        return f.read()


def deux_prix(offres):
    """{(contenant, hauteur ou forme, tronc, âge) : prix} des libellés vendus à plusieurs prix, comme le contrôle du site."""
    d = defaultdict(set)
    for l in (o.ligne() for o in offres):
        d[(l[7], l[15], l[20], l[21])].add(l[5])
    return {k: v for k, v in d.items() if len(v) > 1}


def pascal(nom, plante):
    ad = J.Adaptateur.__new__(J.Adaptateur)
    ad.pages, ad.http = {}, type("Http", (), {"get": lambda self, u: type("Rep", (), {"text": page(nom)})()})()
    offres, anomalies = ad._analyser(plante, J.BASE + "/x.html", ad._page(J.BASE + "/x.html"), "24/12/2026")
    assert not anomalies, anomalies
    return offres


class Pascal(unittest.TestCase):
    def test_tronc_et_age(self):
        o = pascal("jdp_montmorency.html", Plante("P999", "Griottier", [], [], "Prunus", "cerasus", []))
        lignes = {(l[7], l[15], l[20], l[21]) for l in (x.ligne() for x in o)}
        self.assertEqual(len(o), 21)
        for tronc in ("12-14 cm", "14-16 cm"):  # même pot, même tronc de 90-110 cm, deux prix
            self.assertIn(("Pot 90 à 110 L", "Tige, tronc 90-110 cm", tronc, ""), lignes)
        self.assertIn(("Pot 10 à 12 L", "Gobelet", "", "2 ou 3 ans"), lignes)

    def test_libelles_identiques_sur_le_site(self):
        """Le site écrit deux fois le même format à deux prix : rien n'est inventé, la référence va dans Notes."""
        o = pascal("jdp_montmorency.html", Plante("P999", "Griottier", [], [], "Prunus", "cerasus", []))
        d = deux_prix(o)
        self.assertEqual(sorted(map(sorted, d.values())), [["115,50", "98,21"], ["135,45", "143,50"], ["66,15", "66,50"], ["74,55", "87,50"]])
        for x in o:
            l = x.ligne()
            if (l[7], l[15], l[20], l[21]) in d:
                self.assertRegex(l[13], r"Réf\. \d+")

    def test_formes_taillees(self):
        """Spirale, pompons, bonsaï, trois boules, tête de la boule sur tige : 28 formats, plus aucun libellé à deux prix."""
        o = pascal("jdp_leyland.html", Plante("P999", "Cyprès de Leyland", [], [], "Cupressocyparis", "leylandii", []))
        self.assertEqual((len(o), deux_prix(o)), (28, {}))
        self.assertIn("Tige, tronc 90-110 cm, tête 40-50 cm", {x.hauteur_forme for x in o})


class Aatreeshop(unittest.TestCase):
    def test_age(self):
        t = page("aatreeshop_belle_de_louvain.html")
        ad = A.Adaptateur.__new__(A.Adaptateur)
        o, _ = ad._analyser(Plante("P388", "Prunier", [], [], "Prunus", "domestica", []), {"url": A.BASE + "/x/a-1-1", "slug": "prunier-x"},
                            "Prunier 'Belle du Louvain'", t, "", "24/12/2026")
        self.assertEqual(deux_prix(o), {})
        ages = {(l[5], l[21]) for l in (x.ligne() for x in o) if l[7] == "Racines nues" and l[15] == "Gobelet"}
        self.assertEqual(ages, {("25,50", "2 ans"), ("28,50", "3 ans")})


if __name__ == "__main__":
    unittest.main()
