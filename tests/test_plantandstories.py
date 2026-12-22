"""Plant and Stories : tailles, variétés, lots et assortiments lus dans les vrais titres et variantes (index du 22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import plantandstories as P
from core import matching as M
from core.bdd import Plante, Variete
from core.lots import regrouper_lots

DIRECT = "Everspring"


def plante(latin, pid="P1", nom="Plante", varietes=()):
    genre, espece = latin.split(" ", 1)
    return Plante(pid, nom, [], [], genre, espece, [Variete(v, []) for v in varietes])


def analyse(p, titre, variantes, texte="", handle="x", rayon="Plantes d'intérieur > Plantes vertes", vendeur=DIRECT):
    a = P.Adaptateur.__new__(P.Adaptateur)
    a.hybrides = {"agastache": "P358"}
    fiche = {"handle": handle, "titre": titre, "type": rayon, "tags": [], "vendeur": vendeur, "texte": texte,
             "variantes": [{"titre": t, "prix": x, "barre": None, "dispo": d} for t, x, d in variantes]}
    return a._analyser(p, "https://plantandstories.com/products/" + handle, fiche, "22/12/2026")


def lignes(*args, **k):
    """(variété, prix, contenant, hauteur, lot) des lignes écrites dans le relevé, lots regroupés."""
    offres, _ = analyse(*args, **k)
    return [(r[2], r[5], r[7], r[15], r[16]) for r in regrouper_lots([o.ligne() for o in offres])[0]]


class Options(unittest.TestCase):
    def test_lecture(self):
        for option, attendu in {
            "Pot 24 cm, 130 cm": ("Pot 24 cm", "130 cm", ""),
            "Avec tronc, pot 24 cm, 160 cm": ("Pot 24 cm", "160 cm", "Avec tronc"),
            "150 à 170 cm, pot 27 cm": ("Pot 27 cm", "150-170 cm", ""),
            "Treillage, pot 27 cm, 150-170 cm": ("Pot 27 cm", "150-170 cm", "Treillage"),
            "65 cm (pot 17 cm) / 2 sapins / Pot de culture": ("Pot 17 cm", "65 cm", "2 sapins"),
            "110 cm (pot 26 cm) / 1 sapin / Sac en jute": ("Pot 26 cm", "110 cm", "1 sapin / Sac en jute"),
            "160 cm": ("", "160 cm", ""),
            "12cm": ("Pot 12 cm", "", ""),
            "9cm - arche / Sans sticker fleur": ("Pot 9 cm", "", "arche"),
            "Pot 10,5 cm / 2 plants": ("Pot 10,5 cm", "", "2 plants"),
            "Blue Star, 80 cm": ("", "80 cm", "Blue Star"),
            "Boule 20 cm (lot de 2)": ("", "Boule 20 cm", "(lot de 2)"),
            "Standard (10/12)": ("", "", "Standard (10/12)"),
            "Sans cache-pot / 2 plantes": ("", "", "2 plantes"),
        }.items():
            self.assertEqual(P._lire_option(option), attendu, option)

    def test_taille_de_l_option(self):
        r = lignes(plante("Chamaerops humilis"), "Palmier nain de Méditerranée (Chamaerops humilis) - palmier persistant",
                   [("Pot 21 cm, 90 cm", "49.95", True), ("Pot 24 cm, 130 cm", "99.95", True),
                    ("Avec tronc, pot 24 cm, 160 cm", "114.95", True)],
                   "Conditionnement : pot de 21 cm, hauteur 90 cm")
        self.assertEqual([x[1:4] for x in r], [("49,95", "Pot 21 cm", "90 cm"), ("99,95", "Pot 24 cm", "130 cm"),
                                               ("114,95", "Pot 24 cm", "160 cm")])

    def test_sapins_par_lot(self):
        offres, _ = analyse(plante("Picea glauca", varietes=["Conica"]), "Sapin de Noël en pot Épicéa de l'Alberta 'Conica' (Picea glauca)",
                            [("45 cm (pot 13 cm) / 1 sapin / Pot de culture", "39.95", True),
                             ("45 cm (pot 13 cm) / 2 sapins / Pot de culture", "54.95", True),
                             ("65 cm (pot 17 cm) / 1 sapin / Pot de culture", "54.95", True),
                             ("65 cm (pot 17 cm) / 1 sapin / Sac en jute", "54.95", True)])
        r = regrouper_lots([o.ligne() for o in offres])[0]
        self.assertEqual([(x[5], x[7], x[15]) for x in r], [("39,95", "Pot 13 cm", "45 cm"), ("54,95", "Pot 17 cm", "65 cm")])
        self.assertIn("lot de 2 : 54,95 € (27,48 € le plant)", r[0][13])

    def test_hauteur_d_un_autre_pot(self):
        r = lignes(plante("Zamioculcas zamiifolia"), "Zamioculcas zamiifolia - ZZ plant", [("17cm", "56.95", True), ("21cm", "76.95", True)],
                   "Hauteur 65-75 cm", handle="zamioculcas-zz-plant-pot-17cm")
        self.assertEqual([x[2:4] for x in r], [("Pot 17 cm", "65-75 cm"), ("Pot 21 cm", "")])

    def test_accessoire(self):
        r = lignes(plante("Hoya australis"), "Hoya Australis Lisa",
                   [("6cm / Sans sticker fleur", "7.95", True), ("9cm / Sans sticker fleur", "12.95", True),
                    ("6cm / Avec sticker fleur", "8.95", True), ("9cm / Avec sticker fleur", "13.95", True)])
        self.assertEqual([x[1:3] for x in r], [("7,95", "Pot 6 cm"), ("12,95", "Pot 9 cm")])

    def test_variete_de_l_option(self):
        texte = "en trois variétés : 'Danielle', au feuillage vert, 'Golden King', bordé de crème"
        r = lignes(plante("Ficus benjamina"), "Ficus benjamina - Figuier pleureur - Pot de 21cm - Hauteur 95cm",
                   [("Golden King", "81.95", True), ("Danielle", "71.95", True)], texte)
        self.assertEqual(sorted(r), [("Danielle", "71,95", "Pot 21 cm", "95 cm", ""), ("Golden King", "81,95", "Pot 21 cm", "95 cm", "")])
        r = lignes(plante("Codiaeum variegatum"), "Codiaeum variegatum - Croton - Pot de 17cm", [("Wilma", "66.95", True), ("Petra", "66.95", True)],
                   "'Wilma' en pot de 17 cm, hauteur 60 cm, ou 'Petra' en pot de 17 cm, hauteur 55 cm environ")
        self.assertEqual(sorted((x[0], x[3]) for x in r), [("Petra", "55 cm"), ("Wilma", "60 cm")])

    def test_rupture(self):
        t = "Tradescantia zebrina"
        o = analyse(plante(t), t, [("8cm", "7.95", False)])[0][0]
        self.assertEqual((o.prix, o.disponibilite, o.contenant), ("", "Rupture", "Pot 8 cm"))
        o = analyse(plante(t), t, [("8cm", "7.95", False), ("12cm", "9.95", False)])[0][0]
        self.assertEqual(o.contenant, "")   # plusieurs tailles : aucune n'est retenue


class Assortiments(unittest.TestCase):
    def test_titres_ecartes(self):
        for t in ("Box Syngonium mystère - Pack Syngonium Surprises", "Box Pothos Mystères - Pack Pothos surprises - Plantes tombantes",
                  "Pack de vivaces mellifères pour massif - échinacée, gaura, verveine - Pot 11 cm",
                  "Lot de 3 bébés Alocasia rares : Frydek, Macrorrhizos et Ninja Variegata - Pot de 6cm",
                  "Kiwi vert 'Hayward' en lot de pollinisation (Actinidia) - 1 pied mâle + pieds femelles à fruits verts - Pot 15 cm",
                  "Coffret surprise de 4 orchidées Phalaenopsis - Pot 12 cm",
                  "Orchidée Phalaenopsis 'Vienna' violette (Phalaenopsis) - Coffret avec succulente, cache-pots dégradé violet",
                  "Bambou sacré (Nandina domestica), 2 ou 3 variétés au feuillage coloré - Pot 17 cm - Hauteur 45 cm"):
            self.assertTrue(P.ASSORTIMENT.search(t), t)

    def test_titres_gardes(self):
        for t in ("Coleus Surprise", "Lot de 3 Oxalis Triangularis", "Monstera Deliciosa - Plante à trous - Lot de 2 Plantes - Pot de 17cm",
                  "Lot de 2 ou 4 orchidées blanches Phalaenopsis 'Lausanne' - Pot 9 cm", "Ctenanthe Amagris - Pot de 14cm - Hauteur: 25-40 cm",
                  "Agastache 'Blue Fortune' (Agastache hybride) - vivace mellifère à longs épis bleu lavande",
                  "Sauge arbustive 'Hot Lips' bio (Salvia hybride) - fleurs bicolores rouge et blanc - lot de 3 godets ø9cm"):
            self.assertFalse(P.ASSORTIMENT.search(t), t)

    def test_options(self):
        for o in ("3 plants / Assortiment", "Lot de 2, vert et rouge", "3 plants / Rouge, pourpre et jaune", "1 mâle + 2 femelles",
                  "2 plants : jaune-vert et rouge", "4 plants, 1 de chaque fruit / Assortiment", "Mélange de 3 couleurs / 3 plantes", "Tricolore / 3 plants"):
            self.assertTrue(P._option_assortiment(o), o)
        for o in ("Lot de 2 plantes", "3 plants / Rose", "3 plants / Blanc à cœur rouge", "65 cm (pot 17 cm) / 2 sapins / Pot de culture",
                  "Lilas / 3 plants", "1 plante rouge", "Orange Glow, baies orange", "2 plantes / Sans cache-pot"):
            self.assertFalse(P._option_assortiment(o), o)

    def test_lot_mixte_ecarte_plante_seule_gardee(self):
        r = lignes(plante("Euphorbia trigona"), "Euphorbia trigona - Arbre à lait africain - Pot de 17cm",
                   [("1 plante rouge", "51.95", True), ("Lot de 2, vert et rouge", "91.95", True)])
        self.assertEqual([x[1] for x in r], ["51,95"])


class AutreFiche(unittest.TestCase):
    """Produit d'une autre fiche de la BDD : relevé deux fois (doublon) après le déplacement vers la bonne fiche."""
    def setUp(self):
        self.avant = M._ESPECES
        M._ESPECES = {"epipremnum": {"pinnatum": ("P604", set()), "aureum": ("P413", {"neon"})},
                      "rubus": {"fruticosus": ("P714", {"black satin"})}, "clematis": {"montana": ("P774", {"mayleen"})}}

    def tearDown(self):
        M._ESPECES = self.avant

    def test_titre_d_une_autre_espece(self):
        t = "Epipremnum pinnatum - Liane verte sur tuteur en mousse - Pot de 19cm - Hauteur 80cm"
        texte = "À ne pas confondre avec le pothos doré ( Epipremnum aureum )"
        self.assertEqual(analyse(plante("Epipremnum aureum", "P413"), t, [("Default Title", "61.95", True)], texte)[0], [])
        self.assertEqual(len(analyse(plante("Epipremnum pinnatum", "P604"), t, [("Default Title", "61.95", True)], texte)[0]), 1)

    def test_hybride(self):
        t = "Agastache 'Blue Fortune' (Agastache hybride) - vivace mellifère"
        texte = "croisement d'Agastache foeniculum et d'Agastache rugosa"
        self.assertEqual(analyse(plante("Agastache foeniculum", "P201"), t, [("6 plants", "44.95", True)], texte)[0], [])

    def test_fiche_plus_precise_gardee(self):
        t = "Mûre (ronce) 'Tayberry' (Rubus fruticosus) - petit fruit rustique"
        self.assertEqual(P._autre_fiche(plante("Rubus × loganobaccus", "P1235"), t, {}), "P714")
        logan = plante("Rubus × loganobaccus", "P1235")
        logan.autres_noms = ["Loganberry"]
        self.assertIsNone(P._autre_fiche(logan, t.replace("Tayberry", "Thornless Loganberry"), {}))
        self.assertIsNone(P._autre_fiche(plante("Clematis Groupe Montana", "P1037", varietes=["Mayleen"]), "Clématite 'Mayleen' (Clematis montana)", {}))


if __name__ == "__main__":
    unittest.main()
