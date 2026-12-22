"""Pépinière de la Jarine : plante, variété et format lus dans les vrais titres du site (22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import pepinieredelajarine as J
from core.bdd import Plante, Variete

MASSETTE = Plante("P187", "Massette à larges feuilles", ["Quenouille", "Roseau des étangs"], [], "Typha", "latifolia", [])
POMMIER = Plante("P470", "Pommier", ["Apple"], [], "Malus", "domestica", [Variete("Melrose"), Variete("Winter Banana")])
FRAMBOISIER = Plante("P634", "Framboisier", [], [], "Rubus", "idaeus", [])


def releve(plante, titre):
    d = {"titre": titre, "prix": "25.00", "unite": "Prix de vente : 25.00 € l'unité", "commandable": True, "description": ""}
    return J.Adaptateur.__new__(J.Adaptateur)._analyser(plante, J.BASE + "/x-p1.htm", d, "22/12/2026")[0]


def ligne(plante, titre):
    o = releve(plante, titre)
    return (o[0].variete, o[0].contenant, o[0].hauteur_forme) if o else None


class BonnePlante(unittest.TestCase):
    def test_quenouille_est_une_forme(self):
        for t in ["Pommier Starking Delicious, Quenouille sur porte-greffe M9",
                  "Prunier Reine-claude D'Oullins, Quenouille porte-greffe Myrobolan de Lesdain"]:
            self.assertIsNone(ligne(MASSETTE, t))
        self.assertEqual(ligne(MASSETTE, "Typha latifolia, Massette à roseau, RN, Division de touffe.")[:2],
                         ("Espèce type", "Racines nues"))

    def test_nom_commun_en_tete(self):
        bananier = Plante("P004", "Bananier", ["Banana"], [], "Musa", "acuminata", [])
        self.assertIsNone(ligne(bananier, "Pommier Winter Banana, Scion sur porte-greffe M106"))
        self.assertEqual(ligne(POMMIER, "Pommier Winter Banana, Scion sur porte-greffe M106")[0], "Winter Banana")

    def test_porte_greffe_n_est_pas_la_plante(self):
        chine = Plante("P1196", "Poirier de Chine", [], [], "Pyrus", "calleryana", [])
        self.assertIsNone(ligne(chine, "Nashi Seri, Scion sur porte-greffe Poirier de Chine, Pyrus calleryana"))

    def test_autre_espece_nommee(self):
        self.assertIsNone(ligne(POMMIER, "Malus sylvestris, Pommier Sauvage, (PC)"))
        poivrier = Plante("P1294", "Poivrier", [], [], "Piper", "nigrum", [])
        self.assertIsNone(ligne(poivrier, "Poivrier du Sichuan, Zanthoxylum piperitum, plant 1ans. 40/60cm"))

    def test_griottier_et_bigarreau(self):
        griottier = Plante("P606", "Griottier", ["Griotte"], [], "Prunus", "cerasus", [])
        cerisier = Plante("P471", "Cerisier", [], [], "Prunus", "avium", [])
        t = "Cerisier Griotte de Montmorency, Scion sur porte-greffe Merisier"
        self.assertIsNotNone(ligne(griottier, t))
        self.assertIsNone(ligne(cerisier, t))
        self.assertEqual(ligne(cerisier, "Bigarreau Jaboulay, Scion sur porte-greffe Merisier")[0], "Bigarreau Jaboulay")


class Varietes(unittest.TestCase):
    def test_variete_absente_de_fiches(self):
        self.assertEqual(ligne(FRAMBOISIER, "Framboisier Fall Gold, la canne")[0], "Fall Gold")
        self.assertEqual(ligne(FRAMBOISIER, "Framboisier Paris, la canne")[0], "Paris")
        self.assertEqual(ligne(POMMIER, "Pommier Granny Smith, Quenouille sur porte-greffe M9"), ("Granny Smith", "", "Quenouille"))
        ronce = Plante("P714", "Ronce commune", ["Mûre"], [], "Rubus", "fruticosus", [])
        self.assertEqual(ligne(ronce, "Mûre sans épine, Triple Crown, ronce fruitière, Gros Plant 50/100cm")[0], "Triple Crown")

    def test_deux_varietes_sur_un_arbre(self):
        self.assertEqual(ligne(POMMIER, "Pommier 2 variétés anciennes : Reinette Clochard et Mignonnette d'Herbassy, Quenouille sur M106")[0],
                         "Reinette Clochard et Mignonnette d'Herbassy")

    def test_arbre_de_plusieurs_varietes_garde_et_signale(self):
        o = releve(POMMIER, "Pommier 3 variétés anciennes : Double Rose, Melrose, Reinette d'Armorique, Gobelet sur Franc")[0]
        self.assertEqual(o.variete, "Double Rose, Melrose, Reinette d'Armorique")   # pas la seule 'Melrose'
        self.assertIn("Un seul arbre greffé de 3 variétés", o.notes)
        self.assertEqual(ligne(POMMIER, "Pommier 5 variétes anciennes: Croque de l'Ain / Melrose/ Court Pendu Gris, Gobelet sur Franc")[0],
                         "Croque de l'Ain / Melrose / Court Pendu Gris")

    def test_espece_type(self):
        self.assertEqual(ligne(FRAMBOISIER, "Framboisier Rouge, la canne")[0], "Espèce type")  # une couleur, pas une variété
        maquereau = Plante("P713", "Groseillier à maquereau", [], [], "Ribes", "uva-crispa", [])
        self.assertEqual(ligne(maquereau, "Groseillier à maquereau Uva crispa, petit plant, 10-25 cm")[0], "Espèce type")
        obier = Plante("P746", "Viorne obier", [], [], "Viburnum", "opulus", [])
        self.assertEqual(ligne(obier, "Viburnum Opulus L. 1753, Viorne Obier, plant de 2 ans. 30/70cm"),
                         ("Espèce type", "Racines nues", "30-70 cm"))


class Formats(unittest.TestCase):
    def test_contener(self):
        olivier = Plante("P109", "Olivier", [], [], "Olea", "europaea", [])
        self.assertEqual(ligne(olivier, "Olivier Frantoio, Contener 3L.")[:2], ("Frantoio", "Pot 3 L"))

    def test_age(self):
        obier = Plante("P746", "Viorne obier", [], [], "Viburnum", "opulus", [])
        self.assertIn("Plant de 2 ans", releve(obier, "Viburnum Opulus L. 1753, Viorne Obier, plant de 2 ans. 30/70cm")[0].notes)

    def test_prix_de_six_plants(self):
        fraisier = Plante("P632", "Fraisier", [], [], "Fragaria", "× ananassa", [])
        self.assertIn("lot de 6", releve(fraisier, "Fraisier d'antant, Les 6 plants.")[0].notes)


if __name__ == "__main__":
    unittest.main()
