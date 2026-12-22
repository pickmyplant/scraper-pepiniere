"""La Green Touch : taille lue sur la page produit, lots écrits dans l'adresse, assortiments écartés (22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import lagreentouch as G
from core.bdd import Plante

META = '<title>{t}</title><span class="lgt-pm__price" data-lgt-price>41 €</span><span class="lgt-pm__price-meta">{m}<span data-sep hidden></span></span>'


def adaptateur(page=None):
    a = G.Adaptateur.__new__(G.Adaptateur)
    a.pages, a.lues = {}, []

    class Http:
        def get(self, url):
            a.lues.append(url)
            assert page is not None, "page ouverte pour rien"
            return type("R", (), {"text": page})
    a.http = Http()
    return a


def produit(titre, handle, *variantes, texte="", tags=()):
    return {"handle": handle, "titre": titre, "type": "PLANTES", "tags": list(tags), "texte": texte,
            "variantes": [{"titre": t, "prix": p, "barre": None, "dispo": d} for t, p, d in variantes]}


def analyse(a, latin, p):
    plante = Plante("P1", "Plante", [], [], *latin.split(" ", 1), [])
    return a._analyser(plante, G.BASE + "/products/" + p["handle"], p, "22/12/2026")


class Page(unittest.TestCase):
    def test_lecture(self):
        lire = lambda m, t="": G._lire_page(META.format(m=m, t=t))
        self.assertEqual(lire("Ø17 cm · ↨70 cm"), ("Pot 17 cm", "70 cm", None))
        self.assertEqual(lire("Pot inclus · Ø21 cm · ↨120 cm · livraison offerte"), ("Pot 21 cm", "120 cm", None))
        self.assertEqual(lire("↨30cm · Ø9cm"), ("Pot 9 cm", "30 cm", None))
        self.assertEqual(lire("Ø15cm"), ("Pot 15 cm", "", None))
        self.assertEqual(lire("Ø12 cm · ↨20 cm", "Ilex crenata Jenny – lot de 24, 20 cm, pot Ø12 cm"), ("Pot 12 cm", "20 cm", 24))
        self.assertEqual(lire("Ø17 cm · ↨0 cm"), ("Pot 17 cm", "", None))       # hauteur non remplie par le vendeur
        self.assertEqual(lire("Ø12 cm · ↨250 cm"), ("Pot 12 cm", "", None))     # erreur du vendeur (haie de 25 cm)
        self.assertEqual(G._lire_page("<title>X</title>Ø35 cm"), ("", "", None))  # taille d'un autre produit de la page

    def test_ouverte_seulement_si_le_pot_manque(self):
        a = adaptateur(META.format(m="Ø17 cm · ↨70 cm", t="Zamioculcas"))
        p = produit("Zamioculcas Zamiifolia", "zamioculcas-zamiifolia", ("Default Title", "41.00", True))
        o = analyse(a, "Zamioculcas zamiifolia", p)[0][0]
        self.assertEqual((o.contenant, o.hauteur_forme, o.prix), ("Pot 17 cm", "70 cm", "41,00"))
        analyse(a, "Zamioculcas zamiifolia", p)
        self.assertEqual(len(a.lues), 1)
        for q in (produit("Zamioculcas zamiifolia | Pot 17 cm", "z", ("Default Title", "41.00", True)),
                  produit("Zamioculcas zamiifolia", "z", ("Default Title", "41.00", False)),
                  produit("Zamioculcas zamiifolia", "z", ("Ø17 cm - ↕60-70 cm", "41.00", True))):
            analyse(adaptateur(), "Zamioculcas zamiifolia", q)


class Lots(unittest.TestCase):
    def test_nombre(self):
        for t, h, n in [("If Commun (Taxus Media) 'Farmen'", "taxus-media-farmen-lot-6", 6),
                        ("Houx Crenelé (Ilex crenata) 'Jenny'", "livraison-plante-24x-ilex-crenata-jenny", 24),
                        ("Clématite (Clematis) 'The President'", "clematite-the-president-40cm-lot-de-2", 2),
                        ("Acore Graminée (Acorus Gramineus)", "set-3-plantes-acorus-gramineus", 3),
                        ("Calocephalus Argenté", "livraison-plante-calocephalus-argente-6x", 6),
                        ("Entrée des palmiers — 2 Trachycarpus", "xxl-entree-palmiers", 2)]:
            self.assertEqual(G._nb_fiche(t, h), n, h)
        self.assertEqual(G._nb_fiche("Houx 'Jenny'", "ilex-crenata-jenny-duo", "Ce lot de deux plants vous offre"), 2)
        self.assertEqual(G._nb_fiche("Dahlia (Dahlia) 'Blue Bell'", "dahlia", "notre coffret de 24 bulbes de Dahlia Blue Bell"), 24)

    def test_pas_un_lot(self):
        for h in ("zamioculcas-zamiifolia-1", "strelitzia-nicolai-livraison-plantes-3", "dracaena-marginata-2",
                  "aglaonema-pot-17cm-hauteur-70cm", "strelitzia-nicolai-160cm-avec-pot", "bulbe-dahlia-livraison-3"):
            self.assertIsNone(G._nb_fiche("Plante", h), h)

    def test_nombre_lu_dans_l_adresse_signale(self):
        lot = lambda h, page, texte="": analyse(adaptateur(page), "Taxus media", produit("If (Taxus Media)", h, ("Default Title", "48.00", True), texte=texte))[0][0].notes
        page = META.format(m="Ø12 cm · ↨25 cm", t="If Commun")
        self.assertIn(G.NOTE_ADRESSE, lot("taxus-lot-6", page))
        self.assertIn("lot de 6", lot("taxus-lot-6", page))
        self.assertNotIn(G.NOTE_ADRESSE, lot("taxus-lot-6", page, "Découvrez le lot de 6 Ifs"))
        self.assertNotIn(G.NOTE_ADRESSE, lot("taxus-lot-6", META.format(m="Ø12 cm", t="Taxus – lot de 6")))
        self.assertNotIn(G.NOTE_ADRESSE, lot("taxus", page))

    def test_variantes(self):
        o = analyse(adaptateur(), "Ribes rubrum", produit("Groseillier (Ribes Rubrum) 'Jonkheer Van Tets'", "groseillier-lot-de-3",
                    ("3 - pot Ø9", "31.00", True), ("6 - pot Ø9", "47.00", True)))[0]
        self.assertEqual([(x.contenant, x.notes.count("lot de 3"), x.notes.count("lot de 6")) for x in o], [("Pot 9 cm", 1, 0), ("Pot 9 cm", 0, 1)])
        o = analyse(adaptateur(), "Howea forsteriana", produit("Kentia - Howea forsteriana", "kentia",
                    ("Avec panier – Pot 19 cm", "55.00", True), ("Avec panier – Pot 21 cm", "82.00", True)))[0]
        self.assertEqual([(x.contenant, "lot de" in x.notes) for x in o], [("Pot 19 cm", False), ("Pot 21 cm", False)])


class CachePot(unittest.TestCase):
    """Seul le décor change : la moins chère en stock, les autres en Notes (décision du 22/12/2026)."""

    def lire(self, *variantes, type_="PLANTES"):
        p = produit("Chlorophytum comosum | Pot 12 cm", "chlorophytum", *variantes)
        p["type"] = type_
        return analyse(adaptateur(), "Chlorophytum comosum", p)[0]

    def test_moins_chere_en_stock(self):
        o = self.lire(("Cache-pot blanc / 1 plante", "30.00", True), ("Panier en jonc de mer / 1 plante", "28.00", True),
                      ("Cache-pot gris / 1 plante", "30.00", True))
        self.assertEqual([x.prix for x in o], ["28,00"])
        self.assertIn("Prix avec panier en jonc de mer ; avec cache-pot blanc ou avec cache-pot gris : 30,00 €", o[0].notes)

    def test_sans_cache_pot_comparee(self):
        o = self.lire(("1 plante / Sans cache-pot", "17.00", True), ("1 plante / Cache-pot blanc", "29.00", True))
        self.assertEqual([(x.prix, "Prix sans cache-pot ; avec cache-pot blanc : 29,00 €" in x.notes) for x in o], [("17,00", True)])
        o = self.lire(("Cache-pot blanc", "17.00", True), ("Sans cache-pot", "17.00", True))
        self.assertIn("Prix sans cache-pot", o[0].notes)

    def test_rupture(self):
        o = self.lire(("Sans cache-pot", "17.00", False), ("Cache-pot blanc", "29.00", True))
        self.assertEqual([(x.prix, x.disponibilite) for x in o], [("29,00", "En stock")])
        self.assertIn("sans cache-pot : 17,00 € (rupture)", o[0].notes)
        o = self.lire(("Sans cache-pot", "17.00", False), ("Cache-pot blanc", "29.00", False))
        self.assertEqual([x.disponibilite for x in o], ["Rupture"])
        x = lambda d, prix: (G.Offre("P1", "", "", "", "", "", "EUR", "Pot 12 cm", "Rupture", "", "", "", "", "", "", ""), d, 1, False, prix)
        self.assertIn("Prix avec panier", G._moins_chere_par_decor([x("cache-pot blanc", 29.0), x("panier", 28.0)])[0].notes)

    def test_tailles_et_lots_non_regroupes(self):
        o = self.lire(("Avec panier – Pot 19 cm", "55.00", True), ("Cache-pot gris – Pot 19 cm", "65.00", True),
                      ("Avec panier – Pot 21 cm", "82.00", True), ("Cache-pot gris – Pot 21 cm", "83.00", True))
        self.assertEqual([(x.contenant, x.prix) for x in o], [("Pot 19 cm", "55,00"), ("Pot 21 cm", "82,00")])
        o = self.lire(("Panier / 1 plante", "28.00", True), ("Panier / Lot de 2", "29.00", True), ("Cache-pot blanc / Lot de 2", "31.00", True))
        self.assertEqual([(x.prix, "lot de 2" in x.notes) for x in o], [("28,00", False), ("29,00", True)])

    def test_couleur_du_pot_compris(self):
        o = self.lire(("Blanc + Reservoir", "112.00", True), ("Rose", "139.00", True), type_="PLANTES + POT")
        self.assertEqual([x.prix for x in o], ["112,00"])
        self.assertIn("Prix avec pot blanc + Reservoir ; avec pot rose : 139,00 €", o[0].notes)

    def test_choix_incertain_garde(self):
        o = self.lire(("Rouge", "10.00", True), ("Blanc", "12.00", True))   # couleur de fleur ?
        self.assertEqual([x.prix for x in o], ["10,00", "12,00"])
        self.assertIsNone(G._decor("Pot de culture", False))
        self.assertEqual(self.lire(("1", "41.00", True), ("2", "74.00", True))[0].notes.count("Prix"), 0)


class Assortiments(unittest.TestCase):
    def test_ecartes(self):
        for t, tags in [("Salon sculptural — Ficus lyrata et Strelitzia nicolai", ["2-plantes", "bundle"]),
                        ("Coin Kentia Majestueux", ["3-plantes", "bundle"]), ("Caféier et Pilea peperomioides", []),
                        ("Plantes Fruitières (Rubus Idaeus, Vaccinium Corymbosum, Rubus Fruticosus) 'Bio'", []),
                        ("Mini-plantes Love en pots roses et rouges - 1 Hoya kerrii et 2 caféiers", []),
                        ("Baby Tropical - Monstera et Philodendron - lot de 3 ou 6", [])]:
            self.assertTrue(G._assortiment(t, tags), t)

    def test_varietes_differentes(self):
        for t, desc in [("Dahlia (Dahlia x variabilis) 'Pompon Splash, Little Robert & Ralphie'", ""),
                        ("Dahlia (Dahlia x variabilis) 'Gerard's Darlings, Natal & Blue Bell'", ""),
                        ("Skimmia Du Japon (Skimmia japonica) 'Rubella & Finchy'", "un duo exceptionnel de Skimmia"),
                        ("Vigne (Vitis vinifera) 'Vanessa & Himrod'", "Ce duo exceptionnel de variétés"),
                        ("Arbre À Perruque (Cotinus Coggyria) 'Variétés Assorties'", ""),
                        ("Baby Alocasia Tricolour avec cache-pots cuivre - lot de 3 mini plantes", "")]:
            self.assertTrue(G._varietes_differentes(t, desc), t)
        for t, desc in [("Bambou Sacré (Nandina Domestica) 'Lemon & Lime'", "feuillage vert"), ("Iris Butter & Sugar bio", ""),
                        ("Hortensia (Hydrangea macrophylla) 'Forever & Ever' blanc", ""), ("Dahlia (Dahlia) 'Little Robert'", "cet assortiment"),
                        ("Hoya kerrii en pots Love roses et rouges - Plante cœur - 3 plants", "Ce lot comprend trois Hoya kerrii"),
                        ("Houx Crenelé (Ilex crenata) 'Jenny'", "Ce lot de deux plants")]:
            self.assertFalse(G._varietes_differentes(t, desc), t)

    def test_gardes(self):
        for t, tags in [("Entrée des palmiers — 2 Trachycarpus", ["2-plantes", "bundle"]), ("Mini Pilea Pepe", ["baby_bundle"]),
                        ("Entrée spectaculaire — 2 Strelitzia nicolai", ["2-plantes", "bundle"]), ("Strelitzia Nicolai et son pot", []),
                        ("Kentia et vase Elisa vert", []), ("Mini Aglaonema Rich Red - Aglaonema rouge et vert", ["baby_bundle"]),
                        ("Hoya kerrii en pots Love roses et rouges - Plante cœur - 3 plants", []), ("Pachira Aquatica et panier", [])]:
            self.assertFalse(G._assortiment(t, tags), t)


if __name__ == "__main__":
    unittest.main()
