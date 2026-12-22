"""Attitude Jardin : option « Fruits garantis » des agrumes (vraies fiches du site, 22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import attitudejardin as A
from core.bdd import Plante

FRUITS = {"nom": "Option fructification", "taxo": "pa_option-fructification",
          "termes": {"fruits-garantis": "Fruits garantis", "sans-garantie-de-fruits": "Sans garantie de fruits"}}
CACHE_POT = {"nom": "Cache-pots adaptés", "taxo": "pa_cache-pots-adaptes", "termes": {"sans-cache-pot": "Aucun", "cache-pot-osier": "Osier"}}


def analyse(variantes, attributs=(FRUITS,)):
    """variantes : [(attributs, prix, en stock)]"""
    a = A.Adaptateur.__new__(A.Adaptateur)
    a.variantes = {i: ((prix, ""), stock) for i, (_, prix, stock) in enumerate(variantes)}
    p = {"url": "https://attitudejardin.fr/produit/kumquat-120-cm/", "titre": "Kumquat (Citrus japonica) ↕ 120-130 cm",
         "court": "Diamètre du pot (ø) : 24 cm", "texte": "", "type": "variable", "prix": ("85.95", ""), "stock": True,
         "attributs": list(attributs), "variantes": [{"id": i, "attrs": v[0]} for i, v in enumerate(variantes)]}
    offres = a._analyser(Plante("P071", "Kumquat", [], [], "Citrus", "japonica", []), p, "22/12/2026")[0]
    return [(o.prix, o.disponibilite, o.notes) for o in offres]


def fructif(v, cache_pot=None):
    return {"Option fructification": v, **({"Cache-pots adaptés": cache_pot} if cache_pot else {})}


class FruitsGarantis(unittest.TestCase):
    def test_une_seule_ligne(self):
        self.assertEqual(analyse([(fructif("fruits-garantis"), "95.95", True), (fructif("sans-garantie-de-fruits"), "85.95", True)]),
                         [("85,95", "En stock", "Option fructification : Sans garantie de fruits ; avec fruits garantis : 95,95 €")])

    def test_option_vide(self):   # citronnier caviar rouge : l'option sans garantie est laissée vide par le site
        self.assertEqual([x[0] for x in analyse([(fructif("fruits-garantis"), "349.95", True), (fructif(""), "329.95", True)])], ["329,95"])

    def test_avec_cache_pot(self):
        r = analyse([(fructif("sans-garantie-de-fruits", "sans-cache-pot"), "59.95", True), (fructif("sans-garantie-de-fruits", "cache-pot-osier"), "79.95", True),
                     (fructif("fruits-garantis", "sans-cache-pot"), "69.95", True)], (FRUITS, CACHE_POT))
        self.assertEqual([x[0] for x in r], ["59,95"])
        self.assertIn("avec fruits garantis : 69,95 €", r[0][2])

    def test_un_seul_des_deux_en_stock(self):
        r = analyse([(fructif("fruits-garantis"), "95.95", True), (fructif("sans-garantie-de-fruits"), "85.95", False)])
        self.assertEqual([(x[0], "Fruits garantis" in x[2]) for x in r], [("95,95", True)])
        r = analyse([(fructif("fruits-garantis"), "95.95", False), (fructif("sans-garantie-de-fruits"), "85.95", True)])
        self.assertEqual([(x[0], "fruits garantis" in x[2]) for x in r], [("85,95", False)])

    def test_rupture(self):
        r = analyse([(fructif("fruits-garantis"), "95.95", False), (fructif("sans-garantie-de-fruits"), "85.95", False)])
        self.assertEqual([x[:2] for x in r], [("", "Rupture")])


class Groupes(unittest.TestCase):
    """Aucun groupe au catalogue du 22/12/2026 : titres écrits pour l'essai, sauf les gardés, vrais."""
    def test_ecartes(self):
        for t in ("Duo de citronniers (Citrus limon) ↕ 40 cm", "Pack agrumes : citronnier, oranger et kumquat",
                  "Collection de 3 agrumes", "Lot de 2 : Ficus lyrata et Monstera deliciosa"):
            self.assertTrue(A.GROUPE.search(t), t)

    def test_gardes(self):
        for t in ("Composition de Noël Orchidée blanche (Phalaenopsis) ↕ 70 cm", "Kumquat (Fortunella margarita) ↕ 120-130 cm",
                  "Lot de 3 lavandes (Lavandula angustifolia)", "Lavandes en mélange (Lavandula angustifolia)"):
            self.assertFalse(A.GROUPE.search(t), t)


if __name__ == "__main__":
    unittest.main()
