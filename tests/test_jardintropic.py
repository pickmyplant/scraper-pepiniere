"""Jardin Tropic : tailles, quantités et ruptures lues dans les vrais titres, options et adresses du site (22/12/2026)."""
import html
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import jardintropic as J
from core.bdd import Plante
from core.formatting import contenant, hauteur
from core.lots import regrouper_lots

AUTRE = "https://jardintropic.com/other/"


def titre(t, url="", desc=""):
    d = J._format(J._format_titre(t))
    return J.Adaptateur._complete(contenant(d), hauteur(d), t, url, desc)


def option(t):
    d = J._format(J._format_option(t))
    return contenant(d), hauteur(d)


class Tailles(unittest.TestCase):
    def test_option_avec_titre(self):
        self.assertEqual(option("Ficus Lyrata - Ø21cm - ↕100cm"), ("Pot 21 cm", "100 cm"))
        self.assertEqual(option("Monstera Deliciosa  - Ø19cm - ↕60cm"), ("Pot 19 cm", "60 cm"))
        self.assertEqual(option("Olea Europaea Lorc - 180cm- Ø45"), ("Pot 45 cm", "180 cm"))
        self.assertEqual(option("Kolibri Greens | Green Plant - Succulent Crassula Hobbit - Ø6cm"), ("Pot 6 cm", None))

    def test_option_apres_la_taille_du_titre(self):
        self.assertEqual(option("Anthurium Red - Ø17cm - ↕55cm - Ø12cm - ↕40cm"), ("Pot 12 cm", "40 cm"))
        self.assertEqual(option("Howea forsteriana - Ø21cm - ↕120cm - Ø24 - ↨120cm"), ("Pot 24 cm", "120 cm"))

    def test_options_inchangees(self):
        self.assertEqual(option("Pot de 7 litres – 100/120 cm"), ("Pot 7 L", "100-120 cm"))
        self.assertEqual(option("Pot 350L - 200/250cm "), ("Pot 350 L", "200-250 cm"))
        self.assertEqual(option("180L - 200/250cm"), ("Pot 180 L", "200-250 cm"))
        self.assertEqual(option("Jeune plante"), ("", None))
        self.assertEqual(option("Caudex d'environ 150g"), ("", None))

    def test_titres(self):
        self.assertEqual(titre("Acer Palmatum Orange Dream - Japanese Maple - Orange - Shrub - Ø10.5Cm - ↕25-30Cm"),
                         ("Pot 10.5 cm", "25-30 cm"))
        self.assertEqual(titre("40X Vinca Minor - H. 10-25 cm - Ø9 cm"), ("Pot 9 cm", "10-25 cm"))
        self.assertEqual(titre("Ficus Elastica Robusta Ø17 cm - H. 50 - 60 cm"), ("Pot 17 cm", "50-60 cm"))
        self.assertEqual(titre("Clematis Niobe - ↨65Cm - Ø15"), ("Pot 15 cm", "65 cm"))
        self.assertEqual(titre("3X Miscanthus Sinensis ?Zebrinus? ? graminée zébrée | Taille du pot: 12 cm"),
                         ("Pot 12 cm", None))

    def test_titres_inchanges(self):
        self.assertEqual(titre("Ficus Lyrata - Ø27 cm - H. 100 cm"), ("Pot 27 cm", "100 cm"))
        self.assertEqual(titre("Aglaonema Silver Bay - 50 cm - 70 cm - Ø19"), ("Pot 19 cm", "50-70 cm"))
        self.assertEqual(titre("Alocasia Zebrina - 2 pièces - Ø 21 cm - Hauteur: 70 - 75 cm"), ("Pot 21 cm", "70-75 cm"))
        self.assertEqual(titre("Easyplant - Coffea Arabica", "https://jardintropic.com/plant/easyplant-coffea-arabica"),
                         ("", None))

    def test_titre_coupe_complete_par_l_adresse(self):
        t = "Plante d’intérieur - Howea Forsteriana - Palmier Kentia - Entretien facile - Vert - 1 plante - Avec panier"
        u = AUTRE + "plante-dinterieur-howea-forsteriana-palmier-kentia-entretien-facile-vert-1-plante-avec-panier"
        self.assertEqual(titre(t, u + "-pot-19-cm-hauteur-80-85-cm"), ("Pot 19 cm", "80-85 cm"))
        self.assertEqual(titre(t, u + "-pot-19-cm-hauteur-80-8"), ("Pot 19 cm", None))   # hauteur coupée
        self.assertEqual(titre(t, u + "-pot-12"), ("", None))                            # pot coupé
        self.assertEqual(titre("X - Pot 14 cm", AUTRE + "x-pot-9-cm-hauteur-20-cm"), ("Pot 14 cm", None))

    def test_adresse_ambigue_jamais_lue(self):
        # vrai titre : Ø10.5Cm ; la virgule a disparu de l'adresse
        self.assertEqual(J._taille_adresse("https://jardintropic.com/plant/acer-palmatum-orange-dream-o105cm-25-30cm"), ("", ""))
        self.assertEqual(J._taille_adresse(AUTRE + "x-pot-10-5-cm"), ("", ""))
        self.assertEqual(J._taille_adresse(AUTRE + "x-pot-75-cm"), ("", ""))

    def test_bulbes_et_description(self):
        self.assertEqual(titre("48X Tulipa Mata Hari - Rose Et Blanc - Floraison Printanière - Calibre 11/12"), ("Bulbe", None))
        self.assertEqual(titre("15X Tulipa Flaming Flag - Spring Bloomer - Bulb Size 11/12"), ("Bulbe", None))
        self.assertEqual(titre("Helleborus Niger", "", "Taille du pot : Ø 7 cm Hauteur à la livraison : 15"), ("Pot 7 cm", None))


class Lots(unittest.TestCase):
    def lot(self, t, url="", fmt=""):
        return J.lot_jardintropic(fmt, t, url)

    def test_lots(self):
        self.assertEqual(self.lot("60X Narcissus Recurvus - Blanc - Calibre 10/12"), 60)
        self.assertEqual(self.lot("4 x - Lonicera Periclymenum 'Serotina' - H. 65 cm - Ø15"), 4)
        self.assertEqual(self.lot("Plante vivace - Echinacea Purp. Magnus - Échinacée - Rose - 12 plantes"), 12)
        self.assertEqual(self.lot("Calathea Crocata - 4 pièces - Ø 14 cm - Hauteur: 40 - 45 cm"), 4)
        self.assertEqual(self.lot("Helleborus Niger ?Christmas Carol? ? Lot de 48 roses de Noël (8 X lot de six)"), 48)
        self.assertEqual(self.lot("Lot de 8 X 6 Ilex Crenata 'Jenny' - Ø7 cm - H. 15 cm"), 48)
        self.assertEqual(self.lot("1X 6 Pack Ilex Crenata 'Jenny' - 6 X Ø7 Cm - ↕15 Cm"), 6)
        self.assertEqual(self.lot("2X Ilex Crenata 'Jenny' Ball | Lot de 2 pièces | 20 cm Ø"), 2)
        self.assertEqual(self.lot("Graminées - Imperata Cylindrica Red Baron - Rouge",
                                  AUTRE + "graminees-imperata-cylindrica-red-baron-rouge-24-plantes-pot-11-cm-hauteu"), 24)

    def test_pas_des_lots(self):
        for t in ("Plante d’intérieur - Howea Forsteriana - Vert - 1 plante - Avec panier", "Ficus Lyrata - Ø27 cm - H. 100 cm",
                  "Stipa Tenuissima 'Ponytails' - ↕10-25Cm - Ø9Cm 1X", "Pyrus Communis 'Duo-Pear' - Haie prête à planter - 120 X 40 X 180 cm",
                  "Aloe Spider/Hylocereus Undatus Duo - 2 pièces - Ø10,5 cm - H. 15 cm", "Kentia - P21 H110 - 5Pp - Ecoline",
                  "Hibiscus rosa-sinensis 2 pieds", "Kit Trachycarpus fortunei – 3 tailles pour un bosquet exotique"):
            self.assertIsNone(self.lot(t), t)
        self.assertIsNone(self.lot("Hibiscus", "", "Pot 50L - Par 14/15cm"))


class Kits(unittest.TestCase):
    def test_ecartes(self):
        for t in ("Lot de 3 plantes avec mini-pot - Love - Coffea Arabica - Rose/rouge - Ø 6 cm",
                  "Plant Set Of 3 With Mini Pot - Love - Hoya Kerrii - Pink/Red - Ø 6 Cm",
                  "Monstera Adansonii In Bolglas + Klikkurk - Ø12Cm - ↕25Cm",
                  "Kit Trachycarpus fortunei – 3 tailles pour un bosquet exotique",
                  "Kit Trachycarpus wagnerianus – Bosquet de palmiers en 3 tailles",
                  "Terrarium Kit Coffea Arabica", "Terrarium à faire soi-même - Egg Coffea Arabica - H. 25 cm",
                  "Kit de plantes pour terrarium Calathea Lancifolia - Recharge et kit de démarrage à assembler soi-même",
                  "Plant Set - Lancifolia - 4 Plants - Calathea Lancifolia - Asparagus - Red & White Fittonia",
                  "Duo de bocaux sphériques en verre Monstera Adansonii/Clusia - 2 pièces - Ø12 cm - H. 30 cm",
                  "Strelitzia Nicolai - Ø19 cm - H. 85 cm + Monstera Deliciosa - Ø21 cm - H. 75 cm + panier Selin",
                  "Aloe Spider/Hylocereus Undatus Duo - 2 pièces - Ø10,5 cm - H. 15 cm",
                  "Lot avantageux XXL - Kentia 200 cm, Strelitzia Nicolai 225 cm, Areca 200 cm",
                  "Kolibri Orchids | Lot de plantes Poppy rose - Orchidée Phalaenopsis blanche Botanic Nazaré & Calathea Makoyana"):
            self.assertTrue(J.kit_jardintropic(t), t)

    def test_gardes(self):
        for t in ("Kolibri Orchids | Lot avantageux - 2 orchidées Phalaenopsis blanches Blossom Zurich - Ø9 cm",
                  "Easyplant - Coffea Arabica", "Coffea Arabica - Coffee Plant - Terrarium Plant",
                  "Ficus Benjamina Danielle - Ø21 cm - H. 95 cm + panier Selin", "Clematis 'Nelly Moser' +Light Label",
                  "Combi Deal - Strelitzia Nicolai incluant Elho Vibes Plier blanc Ø30 - 160 Cm",
                  "Prunus Avium + Cerasus 'Duo Cherry' - 180 cm",
                  "4X Assortiment de Thunbergia Alata Sunny Susy Ø13 cm - H. 60 cm", "Hibiscus rosa-sinensis TRIO (Rose de Chine ou Ketmie)",
                  "2X Crassula Ovata - Arbre de jade - Vert - Plante succulente / cactus - Avec panier - Ø12 cm",
                  "Olea europaea Lechin / Gordal (Oliviers) centenaire", "Lot de 8 X 6 Ilex Crenata 'Jenny' - Ø7 cm - H. 15 cm"):
            self.assertFalse(J.kit_jardintropic(t), t)


class Melanges(unittest.TestCase):
    def test_coloris_varies(self):
        for t in ("24X Tulipa Ballade en mélange - Tulipe Ballade en mélange - Divers", "10X Narcissus Double Mix - Double Mixed Daffodil",
                  "12 x - Assortiment de Fritillaria Imperialis - Calibre 18/20", "6 x - Fritillaria Imperialis Mix - Bulb Size 18/20",
                  "4X Assortiment de Thunbergia Alata Sunny Susy Ø13 cm - H. 60 cm", "Prunus Avium + Cerasus 'Duo Cherry' - 180 cm",
                  "Prunus Domestica 'Duo-Plum' - Prunier", "Pyrus Communis 'Duo-Pear' - Poirier", "2X Clematis Duo Blue & Red - Bleu - Rouge",
                  "Hibiscus rosa-sinensis TRIO (Rose de Chine ou Ketmie)"):
            self.assertTrue(J.MELANGE.search(t), t)
        for t in ("Dahlia 'Mix Max' - Ø12 cm", "Rosa 'Magic Mix' - Ø17 cm", "20X Narcissus Ice King - Blanc Et Jaune - Calibre 12/14",
                  "Peperomia Caperata Duo Rosso - Ø12 cm", "Chlorophytum Comosum Variegatum"):
            self.assertFalse(J.MELANGE.search(t), t)

    def test_ecarte_du_releve(self):
        a = J.Adaptateur.__new__(J.Adaptateur)
        o, anomalies = a._analyser(plante("Fritillaria imperialis"), AUTRE + "x", fiche("6 x - Assortiment de Fritillaria Imperialis", 40.9), "22/12/2026")
        self.assertEqual((o, len(anomalies)), ([], 1))


def fiche(nom, prix, attributs=None, dispo="available", choix="", ipa=1):
    d = {"name": nom, "price_amount": prix, "availability": dispo, "quantity": 5 if dispo == "available" else 0,
         "id_product_attribute": ipa, "description": "", "description_short": "",
         "attributes": {str(i): {"group": g, "name": n, "id_attribute": i} for i, (g, n) in enumerate(attributs or [], ipa * 10)} or []}
    return f'<div data-product="{html.escape(json.dumps(d))}"></div>{choix}'


def plante(latin):
    genre, espece = latin.split(" ", 1)
    return Plante("P1", "Plante", [], [], genre, espece, [])


class Fiche(unittest.TestCase):
    def analyse(self, p, url, page, autres=None):
        a = J.Adaptateur.__new__(J.Adaptateur)
        a._lire = lambda u: (autres[u.rsplit("=", 1)[1]], None)
        return a._analyser(p, url, page, "22/12/2026")[0]

    def test_deux_options(self):
        choix = ('<div class="product-variants"><select name="group[4]"><option value="10">a</option>'
                 '<option value="20">b</option></select></div>')
        o = self.analyse(plante("Ficus lyrata"), "https://jardintropic.com/plant/ficus-lyrata",
                         fiche("Ficus Lyrata", 70.9, [("Une variante", "Ficus Lyrata - Ø17cm - ↕75cm")], choix=choix),
                         {"20": fiche("Ficus Lyrata", 68.9, [("Une variante", "Ficus Lyrata - Ø21cm - ↕100cm")], ipa=2)})
        self.assertEqual({(x.prix, x.contenant, x.hauteur_forme) for x in o},
                         {("70,90", "Pot 17 cm", "75 cm"), ("68,90", "Pot 21 cm", "100 cm")})

    def test_lot_au_prix_d_une_plante(self):
        o = self.analyse(plante("Echinacea purpurea"), AUTRE + "echinacea-12-plantes-pot-11-cm-hauteur-15",
                         fiche("Plante vivace - Echinacea purpurea - Rose - 12 plantes", 83.9))
        l, _ = regrouper_lots([[str(v) for v in x.ligne()] for x in o])
        self.assertEqual((l[0][5], l[0][7], l[0][16]), ("6,99", "Pot 11 cm", "12 ; 83,90"))

    def test_rupture_garde_la_taille(self):
        o = self.analyse(plante("Acer palmatum"), "https://jardintropic.com/plant/acer-palmatum-o105cm-25-30cm",
                         fiche("Acer Palmatum - Shrub - Ø10.5Cm - ↕25-30Cm", 30.9, dispo="unavailable"))
        self.assertEqual((o[0].prix, o[0].disponibilite, o[0].contenant, o[0].hauteur_forme),
                         ("", "Rupture", "Pot 10.5 cm", "25-30 cm"))
        self.assertNotIn("lot", o[0].notes)

    def test_rupture_avec_options_sans_taille(self):
        o = self.analyse(plante("Ficus lyrata"), "https://jardintropic.com/plant/ficus-lyrata",
                         fiche("Ficus Lyrata", 70.9, [("Une variante", "Ficus Lyrata - Ø17cm - ↕75cm")], dispo="unavailable"))
        self.assertEqual((o[0].contenant, o[0].hauteur_forme), ("", ""))

    def test_circonference_reste_en_note(self):
        o = self.analyse(plante("Ceratonia siliqua"), "https://jardintropic.com/x/ceratonia-siliqua",
                         fiche("Ceratonia siliqua", 544.07, [("Taille", "Pot 350L - 200/250cm - Péri 50/60")]))
        self.assertEqual((o[0].contenant, o[0].hauteur_forme), ("Pot 350 L", "200-250 cm"))
        self.assertIn("Circonférence du tronc 50/60 cm", o[0].notes)


if __name__ == "__main__":
    unittest.main()


class AdresseCoupee(unittest.TestCase):
    """« …-pot-12-c » : le site coupe l'adresse au milieu de « cm » (29/12/2026)."""

    def test_pot_coupe(self):
        self.assertEqual(J._taille_adresse("https://jardintropic.com/other/x-vert-2-plantes-pot-12-c"), ("Pot 12 cm", ""))
        self.assertEqual(J._taille_adresse("https://jardintropic.com/other/x-vert-2-plantes-pot-1"), ("", ""))
