"""Planfor : variétés, espèces et formats lus dans les vrais noms d'offres du site (22/12/2026)."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import planfor as P
from core.bdd import Plante, Variete
from core.lots import regrouper_lots


def releve(plante, h1, offres):
    """(offres, anomalies) d'une fiche, sans visiter le site ; offres : [(sku, prix, nom)]."""
    d = {"@type": "Product", "name": h1, "description": "",
         "offers": [{"sku": s, "price": p, "name": n, "availability": "https://schema.org/InStock"} for s, p, n in offres]}
    page = f'<h1>{h1}</h1><script type="application/ld+json">{json.dumps(d)}</script>'
    return P.Adaptateur.__new__(P.Adaptateur)._analyser(plante, "https://www.planfor.fr/achat,x,1,FR", page, "22/12/2026")


def lignes(plante, h1, offres):
    return [(o.variete, o.prix, o.contenant, o.hauteur_forme) for o in releve(plante, h1, offres)[0]]


ASIMINIER = Plante("P727", "Asiminier", [], [], "Asimina", "triloba", [Variete("Prima 1216", ["Prima"])])
RDV = " Livraison par transporteur avec prise de rendez-vous."


class Varietes(unittest.TestCase):
    def test_variete_citee_par_l_offre(self):
        self.assertEqual(lignes(ASIMINIER, "Asiminier trilobé, Paw paw / Asimina triloba", [
            ("1165v", "37.84", "Asiminier trilobé ' Overleese' Plant greffé en pot de 1,3 litre - Hauteur du plant: 20/30 cm."),
            ("1165u", "37.82", "Asiminier trilobé ' Prima' - Variété Autofertile Plant greffé en pot de 1,3 litre - Hauteur du plant: 20/30 cm."),
            ("1165P", "19.95", "Asiminier trilobé, Paw paw (Asimina triloba) Plant en pot de 1 litre - Hauteur du plant: 20/30 cm.")]),
            [("Espèce type", "19,95", "Pot 1 L", "20-30 cm"), ("Prima 1216", "37,82", "Pot 1,3 L", "20-30 cm"),
             ("Overleese", "37,84", "Pot 1,3 L", "20-30 cm")])

    def test_nom_complet_connu_de_fiches(self):
        h = Plante("P1", "Hortensia", [], [], "Hydrangea", "macrophylla",
                   [Variete("Endless Summer"), Variete("The Bride", ["Endless Summer The Bride"])])
        v, connue = P.Adaptateur.__new__(P.Adaptateur)._variete(h, "Hortensia ' Endless Summer' The Bride", "")
        self.assertEqual((v, connue), ("The Bride", True))

    def test_sans_variete_citee_le_titre_sert_encore(self):
        sauge = Plante("P327", "Sauge de Greg", [], [], "Salvia", "greggii", [Variete("Icing Sugar")])
        self.assertEqual(lignes(sauge, "Sauge / Salvia greggii Icing Sugar", [("1", "5.00", "Sauge rose Jeune plant en motte.")]),
                         [("Icing Sugar", "5,00", "Motte", "")])


class Especes(unittest.TestCase):
    H1 = "Saule pleureur / Salix babylonica, Salix alba tristis"
    OFFRES = [("1032X", "99.50", "Saule pleureur (Salix sepulcralis Tristis) Plant en pot de 15 litres - Hauteur du plant: 150/175 cm." + RDV),
              ("1032M", "95.50", "Saule pleureur (Salix babylonica) Plant en pot de 15 litres - Hauteur du plant: 150/175 cm." + RDV)]

    def test_chaque_offre_a_son_espece(self):
        babylone = Plante("P441", "Saule pleureur", [], [], "Salix", "babylonica", [])
        o, a = releve(babylone, self.H1, self.OFFRES)
        self.assertEqual([(x.prix, x.variete) for x in o], [("95,50", "Espèce type")])
        self.assertIn("Salix sepulcralis", a[0][1])

    def test_salix_alba_tristis_est_le_saule_pleureur_dore(self):
        offres = self.OFFRES + [("1032t", "7.05", "Saule pleureur (Salix alba tristis) Jeune plant en godet - Hauteur du plant: 30/40 cm.")]
        dore = Plante("P505", "Saule pleureur", [], [], "Salix", "× sepulcralis", [Variete("Tristis")])
        self.assertEqual(lignes(dore, self.H1, offres), [("Tristis", "7,05", "Godet", "30-40 cm"), ("Tristis", "99,50", "Pot 15 L", "150-175 cm")])
        blanc = Plante("P943", "Saule blanc", [], [], "Salix", "alba", [])
        self.assertEqual(lignes(blanc, self.H1, offres), [])

    def test_aucune_offre_de_la_plante_page_gardee(self):
        """Une page qui ne nomme jamais l'espèce dans ses offres garde l'ancien comportement (vérification du titre)."""
        blanc = Plante("P1", "Saule", [], [], "Salix", "caprea", [])
        o, a = releve(blanc, "Saule marsault / Salix caprea", self.OFFRES)
        self.assertEqual((len(o), a), (2, []))


class Groupes(unittest.TestCase):
    def test_kit_haie_ecarte(self):
        pyracantha = Plante("P1", "Pyracantha", [], [], "Pyracantha", "coccinea", [])
        o, a = releve(pyracantha, "Kit haie défensive / Pyracantha coccinea", [
            ("1", "14.85", "KIT HAIE DEFENSIVE 3 jeunes plants en godet Hauteur des plants: 15/20 cm.- 1 x Pyracantha Jaune- 1 x Pyracantha Orange")])
        self.assertEqual(o, [])
        self.assertIn("Groupe de plantes différentes", a[0][1])

    def test_lot_de_la_meme_variete_au_prix_du_plant(self):
        fraisier = Plante("P716", "Fraisier", [], [], "Fragaria", "× ananassa", [Variete("Gariguette")])
        o = releve(fraisier, "Fraisier Gariguette / Fragaria x ananassa Gariguette",
                   [("1", "12.10", "Fraisier Gariguette Lot de 20 plants en racines nues")])[0]
        l = regrouper_lots([o[0].ligne()])[0][0]
        self.assertEqual((l[2], l[5], l[7], l[16]), ("Gariguette", "0,60", "Racines nues", "20 ; 12,10"))


class Formats(unittest.TestCase):
    OLIVIER = Plante("P109", "Olivier", [], [], "Olea", "europaea", [])

    def test_demi_tige(self):
        pecher = Plante("P387", "Pêcher", [], [], "Prunus", "persica", [Variete("Redhaven")])
        self.assertEqual(lignes(pecher, "Pêcher / Prunus persica", [
            ("1", "74.50", "Pêcher à chair jaune ' Redhaven' - Cultivé en France Demi-Tige en pot de 15 litres Hauteur du plant: "
                           "140/160 cm - 3 à 5 branches au-dessus du tronc" + RDV)]),
            [("Redhaven", "74,50", "Pot 15 L", "140-160 cm")])

    def test_godet_d_un_litre(self):
        self.assertEqual(P._contenant("Plant en godet de 1 litre.", ""), "Godet 1 L")
        self.assertEqual(P._contenant("Jeune plant en godet.", ""), "Godet")
        self.assertEqual(P._contenant("Jeune plant en micromotte de 5 cm.", ""), "Micromotte")

    def test_pochon_cadeau(self):
        self.assertEqual([x[1:3] for x in lignes(self.OLIVIER, "Olivier / Olea europaea", [
            ("22038", "14.95", "Collection Prêt à offrir Bébé Olivier en pot vert dans son pochon en Coton Photo disponible "
                               "Plant en pot de 0,5 litre - Hauteur du plant: 10/15 cm"),
            ("2203B", "9.88", "Olivier - Couleur du pot: Vert Photo disponible Plant en pot de 0,5 litre - Hauteur du plant: 10/15 cm")])],
            [("9,88", "Pot 0,5 L"), ("14,95", "Pot 0,5 L en pochon cadeau")])

    def test_sujets_numerotes(self):
        self.assertEqual([x[3] for x in lignes(self.OLIVIER, "Olivier nuage, Olivier specimen / Olea europaea specimen", [
            ("219RM", "439.00", "Olivier specimen taillé en nuage - N°1070"), ("219TV", "945.00", "Olivier specimen - N°2210")])],
            ["Nuage, n° 1070", "Nuage, n° 2210"])

    def test_sachets_de_graines(self):
        basilic = Plante("P630", "Basilic", ["Basilic grand vert"], [], "Ocimum", "basilicum", [])
        suite = " Semis en Mars/Avril sous abri ou sinon Mai/Juin Récolte à partir de Juin en coupant les tiges Sachet de "
        o = releve(basilic, "Basilic / Ocimum basilicum", [("9934N", "4.40", "Basilic Cannelle" + suite + "2 grammes."),
                                                            ("9934Q", "3.25", "Basilic Grand Vert" + suite + "4 grammes.")])[0]
        self.assertEqual([(x.variete, x.contenant, x.ligne()[18], x.ligne()[19]) for x in o],
                         [("Espèce type", "Sachet de graines", "4 g", "Graines"), ("Cannelle", "Sachet de graines", "2 g", "Graines")])


if __name__ == "__main__":
    unittest.main()
