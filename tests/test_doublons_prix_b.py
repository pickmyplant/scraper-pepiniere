"""« Un même produit à deux prix » (lot dp-b, 24/12/2026) : ce qui distingue les deux prix est lu et noté dans la bonne colonne.
Pages : fragments des vraies pages du 24/12/2026 (tests/pages/), réduites à ce que l'adaptateur lit, sans avis de clients."""
import html
import importlib
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.bdd import Plante, Variete

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages")


def fichier(nom):
    with open(os.path.join(DOSSIER, nom), encoding="utf-8") as f:
        return f.read()


def plante(genre, espece, commun="Plante", *varietes):
    return Plante("P1", commun, [], [], genre, espece, [Variete(v) for v in varietes])


class Reponse:
    def __init__(self, texte, url):
        self.text, self.url = texte, url


def adaptateur(module, page=""):
    """Adaptateur sans réseau : toute adresse rend la page enregistrée."""
    m = importlib.import_module("adapters." + module)

    class Client:
        def __init__(self, *a, **k):
            pass

        def get(self, url):
            return Reponse(page, url)
    vrai, m.ClientPoli = m.ClientPoli, Client
    try:
        return m, m.Adaptateur()
    finally:
        m.ClientPoli = vrai


def releve(module, page, p, url, candidats):
    _, a = adaptateur(module, fichier(page))
    a.candidats = lambda _p: candidats
    offres, _ = a.releve(p, "24/12/2026")
    return {o.prix: (o.contenant, o.hauteur_forme) for o in offres}


def fiche(module, page, p, url, **plus):
    return releve(module, page, p, url, [{"url": url, "titre": "", "latin": "", "legende": "", "dispo": True, **plus}])


class Pages(unittest.TestCase):
    def test_plantes_avenue_label_rouge(self):
        o = fiche("plantesavenue", "plantesavenue.html", plante("Prunus", "armeniaca"), "https://plantes-avenue.fr/arbres-fruitiers/1-x.html")
        self.assertEqual((o["129,50"], o["141,50"]), (("Pot 12 L", "Gobelet"), ("Pot 12 L", "Gobelet, Label Rouge")))

    def picvert(self, page, p):
        u = "https://www.jardindupicvert.com/x/1-x.html"
        return releve("jardindupicvert", page, p, u, ([u], []))

    def test_pic_vert_palmette(self):
        o = self.picvert("picvert_palmette.html", plante("Malus", "domestica", "Pommier", "Cox's Orange Pippin"))
        self.assertEqual((o["129,00"], o["199,00"]), (("Racines nues", ""), ("Racines nues", "Palmette Verrier")))
        self.assertEqual(o["42,90"], ("Racines nues", "140-160 cm, Gobelet"))   # inchangé

    def test_pic_vert_racines_nues_en_motte(self):
        o = self.picvert("picvert_motte.html", plante("Rosa", "Hybrides floribunda", "Rosier", "Berleburg"))
        self.assertEqual(o, {"11,90": ("Racines nues", ""), "14,90": ("Racines nues en motte", "")})

    def test_pic_vert_surface_semee(self):
        o = self.picvert("picvert_graines.html", plante("Phacelia", "tanacetifolia"))
        self.assertEqual([o[x][0] for x in ("8,50", "14,90", "29,90")], [f"Sachet de graines pour {n} m²" for n in (10, 50, 250)])

    def test_meilland(self):
        o = fiche("meillandrichardier", "meilland_forme.html", plante("Prunus", "armeniaca", "Abricotier", "Rouge du Roussillon"),
                  "https://www.meillandrichardier.com/a.html", legende="Prunus armeniaca Rouge du Roussillon")
        self.assertEqual((o["49,00"], o["72,50"]), (("Pot 7,5 à 10 L", "125-150 cm, Gobelet"), ("Pot 7,5 à 10 L", "125-150 cm, Demi-tige")))
        self.assertEqual(o["24,50"], ("Racines nues", "130-150 cm"))   # sans jumelle : libellé inchangé
        o = fiche("meillandrichardier", "meilland_motte.html", plante("Rosa", "gallica", "Rosier", "Officinalis"), "https://www.meillandrichardier.com/b.html")
        self.assertEqual((o["14,50"][0], o["19,50"][0]), ("Racines nues", "Racines nues en motte"))

    def test_ripaud(self):
        u = "https://www.ripaudpepinieres.com/"
        o = fiche("ripaud", "ripaud_scion.html", plante("Paulownia", "tomentosa"), u + "arbres/1891-paulownia-tomentosa.html")
        self.assertEqual((o["114,00"][1], o["125,00"][1]), ("Scion, circonférence 10-12 cm", "Scion, circonférence 12-14 cm"))
        o = fiche("ripaud", "ripaud_boule.html", plante("Taxus", "baccata"), u + "topiaires/2407-taxus-baccata-sur-tige.html")
        self.assertEqual((o["477,00"][1], o["725,00"][1]), ("Demi-tige, Boule, diamètre 60-70 cm", "Demi-tige, Boule, diamètre 70-80 cm"))
        o = fiche("ripaud", "ripaud_palisse.html", plante("Quercus", "ilex"), u + "arbres/2205-quercus-ilex.html")
        self.assertEqual([o[x][1] for x in ("560,00", "941,00", "1071,00", "1147,00")],
                         [f"Tige, Palissé, circonférence {c} cm" for c in ("8-10", "12-14", "14-16", "16-18")])
        self.assertEqual(o["210,00"][1], "Tige, circonférence 6-8 cm")   # inchangé

    def test_jardinerie_fr(self):
        u = "https://jardinerie.fr/p/x"
        _, a = adaptateur("jardinerie", fichier("jardinerie_tronc.html"))
        a.candidats = lambda _p: [{"url": u, "titre": "olivier de boheme", "latin": "Elaeagnus submacrophylla", "dispo": True}]
        offres, _ = a.releve(plante("Elaeagnus", "submacrophylla"), "24/12/2026")
        self.assertEqual([(o.prix, o.hauteur_forme) for o in offres], [("179,99", "Tronc 150 cm, circonférence 4-6 cm"),
                                                                           ("199,99", "Tronc 180 cm, circonférence 4-6 cm")])
        o = fiche("jardinerie", "jardinerie_xxl.html", plante("Miscanthus", "sinensis"), u, latin="Miscanthus sinensis")
        self.assertEqual((o["11,79"][1], o["23,99"][1]), ("10-40 cm", "10-40 cm, XXL"))

    def test_maison_du_bananier_sur_commande(self):
        u = "https://www.lamaisondubananier.com/les-aromatiques/73-aloe-vera.html"
        o = releve("lamaisondubananier", "bananier.html", plante("Aloe", "vera"), u, [(u, "")])
        self.assertEqual((o["13,09"][0], o["19,34"][0], o["11,52"][0]), ("Pot 3 L", "Pot 3 L, sur commande", "Pot 2 L"))

    def test_heijnen_palissage(self):
        o = releve("heijnen", "heijnen.html", plante("Prunus", "laurocerasus", "Laurier-cerise", "Caucasica"), "", (["x"], []))
        self.assertEqual(o["325,95"][1], "Palissé, circonférence 10-12 cm, tronc 150 cm, 270 cm, palissage 150 x 120 cm")
        self.assertNotIn("palissage", o["285,95"][1])   # sans jumelle : libellé inchangé
        _, a = adaptateur("heijnen", fichier("heijnen.html"))
        d = a._page("x")   # format principal, à 255,95 € (deux autres formats ont ce prix)
        self.assertEqual((d["offers"]["price"], d["palissage"]), ("255.95", "120 x 120 cm"))

    def test_heijnen_conduite_du_titre(self):
        """« bonsaï » n'est que dans le titre de la page ; un nom de variété entre guillemets n'est pas une forme."""
        o = releve("heijnen", "heijnen_bonsai.html", plante("Pinus", "mugo", "Pin mugo"), "", (["x"], []))
        self.assertEqual((o["2720,55"], o["2099,55"]), (("Pot 110 L", "Bonsaï, 80-100 cm"), ("Pot 110 L", "Bonsaï, 60-80 cm")))
        from adapters.heijnen import _conduite
        self.assertEqual([_conduite(t) for t in ("Echinacea 'Pompon' vivace", "Ilex crenata en spirale 80 cm", "Pieris 'Debutante' arbuste")],
                         ["", "Spirale", ""])

    def test_pepiniere_des_fruitiers_branches(self):
        o = fiche("pepinieredesfruitiers", "fruitiers.html", plante("Ribes", "rubrum", "Groseillier"), "https://www.pepinieredesfruitiers.com/product-page/x")
        self.assertEqual((o["5,50"], o["10,50"]), (("Racines nues", "1 à 2 branches"), ("Racines nues", "3 à 5 branches")))
        self.assertEqual(o["7,50"], ("Godet", ""))

    def test_roue_tronc(self):
        o = fiche("rouepepinieres", "roue.html", plante("Phoenix", "canariensis"), "https://rouepepinieres.com/3964-x.html")
        self.assertEqual((o["740,00"][1], o["925,00"][1]), ("tronc 30-40 cm", "tronc 40-50 cm"))

    def test_rouxel_hauteur_du_tronc(self):
        _, a = adaptateur("pepinieresrouxel")
        offres, _ = a._analyser(plante("Liquidambar", "styraciflua", "Copalme", "Gum Ball"), "https://www.pepinieres-rouxel.fr/x",
                                {**json.loads(fichier("rouxel.json")), "tronque": False}, "24/12/2026")
        o = {x.prix: x for x in offres}
        self.assertEqual((o["150,00"].hauteur_forme, o["217,50"].hauteur_forme), ("Tige, tronc 120 cm", "Tige, tronc 180 cm"))
        self.assertEqual((o["135,00"].hauteur_forme, o["232,50"].hauteur_forme), ("Tige", "Tige"))
        self.assertIn("Circonférence du tronc 10/12 cm", o["232,50"].notes)


class JardinTropic(unittest.TestCase):
    """Une donnée « data-product » par option, telle que la donne le site."""

    def lire(self, mot, p):
        url, donnees = next((u, d) for u, d in json.loads(fichier("jardintropic.json")).items() if mot in u)
        pages = {f"{i}": f'<div data-product="{html.escape(json.dumps(d))}">' for i, d in enumerate(donnees)}
        _, a = adaptateur("jardintropic")
        a._choix = lambda page: [("1", i) for i in pages]
        a._lire = lambda u: (pages[u.rsplit("=", 1)[-1]], None)
        offres, _ = a._analyser(p, url, pages["0"], "24/12/2026")
        return {o.prix: o.hauteur_forme for o in offres}

    def test_tronc_des_palmiers(self):
        o = self.lire("phoenix-canariensis", plante("Phoenix", "canariensis"))
        self.assertEqual((o["3588,00"], o["4048,00"]), ("450-500 cm, fût 225-250 cm", "450-500 cm, fût 250-275 cm"))
        self.assertEqual(o["3220,00"], "400-450 cm")   # sans jumelle : libellé inchangé
        o = self.lire("livistona", plante("Livistona", "chinensis"))
        self.assertEqual((o["1839,08"], o["2023,08"]), ("450-500 cm, fût 300-350 cm", "450-500 cm, fût 350-400 cm"))
        o = self.lire("syagrus", plante("Syagrus", "romanzoffiana"))
        self.assertEqual((o["1499,00"], o["1599,00"]), ("600-650 cm, fût 400-450 cm", "600-650 cm, fût 450-500 cm"))

    def test_deux_troncs(self):
        o = self.lire("trachycarpus", plante("Trachycarpus", "fortunei"))
        self.assertEqual((o["489,13"], o["662,38"]), ("tronc 100-130 cm, 2e fût 10-50 cm", "tronc 100-130 cm, 2e fût 70-130 cm"))
        self.assertEqual((o["640,73"], o["694,87"]), ("tronc 130-170 cm, 2e fût 40-90 cm", "tronc 130-170 cm, 2e fût 100-150 cm"))

    def test_multi_troncs(self):
        o = self.lire("callistemon", plante("Callistemon", "laevis"))
        self.assertEqual((o["42,17"], o["44,33"]), ("60-80 cm", "60-80 cm, multitroncs"))

    def test_exemplaires_uniques(self):
        o = self.lire("millenaire", plante("Olea", "europaea"))
        self.assertEqual((o["7359,08"], o["23000,00"]), ("400-450 cm, exemplaire unique", "400-450 cm, exemplaire unique numéroté"))


class Colonnes(unittest.TestCase):
    """Âge et circonférence notés par les adaptateurs du lot : lus par core/formatting.py dans leurs colonnes."""

    def test_notes_du_lot(self):
        from core.formatting import age_de, circonference_de
        self.assertEqual([age_de(n) for n in ("Âge : 3 ans", "expédition d'octobre à mars ; âge 1 an")], ["3 ans", "1 an"])
        self.assertEqual([circonference_de(n) for n in ("Circonférence du tronc 12/14 cm ; Couleur : rose", "Circonférence du tronc : 6/8 cm")],
                         ["12-14 cm", "6-8 cm"])


class Libelles(unittest.TestCase):
    """Déclinaisons chargées après la page (Gazelles) ou lues dans le catalogue (Penty Fruits) : libellés relevés le 24/12/2026."""

    def test_gazelles(self):
        g, _ = adaptateur("lejardindesgazelles")
        for t, attendu in (("ACER BUTTERFLY G9 20/+", ("Godet 9 cm", "20+ cm")), ("ACER BUTTERFLY C2,5 40/+", ("Pot 2,5 L", "40+ cm")),
                           ("PRUNUS L ANGUSTIFOLIA C3 40/+", ("Pot 3 L", "40+ cm")), ("PRUNUS L ANGUSTIFOLIA C3 60/+", ("Pot 3 L", "60+ cm")),
                           ("Cyprès de Leyland * : Taille 100/+ cm", ("", "100+ cm")), ("NOVITA C 60/+", ("Conteneur", "60+ cm"))):
            self.assertEqual((g._fmt_contenant(t), g._hauteur(t)), attendu)

    def test_penty_sans_le_pot(self):
        _, a = adaptateur("pentyfruits")
        p = {"titre": "Prunier 'Quetsche'", "variantes": [{"titre": t, "prix": x, "barre": None, "dispo": True} for t, x in
                                                           (("AIR POT 1L (avec le pot)", "12.00"), ("AIR POT 1L (sans le pot)", "10.00"))]}
        o = {x.prix: x.contenant for x in a._analyser(plante("Prunus", "domestica", "Prunier"), "https://penty-fruits.fr/x", p, [], "24/12/2026")}
        self.assertEqual(o, {"12,00": "Pot 1 L", "10,00": "Pot 1 L, vendu sans le pot"})


if __name__ == "__main__":
    unittest.main()
