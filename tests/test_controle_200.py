"""Corrections du contrôle des 200 offres (26/12/2026), sur de vrais titres et de vraies pages."""
import os
import sys
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

from adapters import aatreeshop, aromaticulture, botanic, chateldesvivaces, jardinecologique, jardintropic, rosesandreeve
from core import matching as M
from core.bdd import Plante, Variete
from core.prestashop import vente_fermee
from outils import corriger_offres as C

JOUR = "26/12/2026"


def lire(nom):
    with open(os.path.join(RACINE, "tests", "pages", nom), encoding="utf-8") as f:
        return f.read()


def plante(pid, commun, genre, espece, varietes=(), autres=(), synonymes=()):
    vs = [Variete(*v) if isinstance(v, tuple) else Variete(v) for v in varietes]
    return Plante(pid, commun, list(autres), list(synonymes), genre, espece, vs)


class Client:
    """Remplace ClientPoli : rend les pages données, note les adresses demandées."""
    def __init__(self, pages):
        self.pages, self.vues = pages, []

    def get(self, url):
        self.vues.append(url)
        return type("R", (), {"text": self.pages[url]})()


class VenteFermee(unittest.TestCase):
    PAGE = lire("aromaticulture_catalogue.html")

    def test_mode_catalogue(self):
        self.assertTrue(vente_fermee(self.PAGE))

    def test_un_seul_signe_ne_suffit_pas(self):
        bouton = '<button class="btn add-to-cart" data-button-action="add-to-cart" type="submit">'
        self.assertFalse(vente_fermee(self.PAGE + bouton))                       # réglage gardé par le thème, mais la boutique vend
        self.assertFalse(vente_fermee(self.PAGE.replace("true", "false", 1)))    # simple rupture : pas de bouton
        self.assertFalse(vente_fermee(""))

    def test_aromaticulture_en_rupture(self):
        a = aromaticulture.Adaptateur.__new__(aromaticulture.Adaptateur)
        a.pages, url = {}, aromaticulture.BASE + "/491-satureja.html"
        a.http = Client({url: self.PAGE})
        p = plante("P1135", "Sarriette des montagnes", "Satureja", "montana")
        [o], _ = a._analyser(p, {"url": url, "titre": "", "conditionnement": "Godet 9cm"}, a._page(url), JOUR)
        self.assertEqual((o.disponibilite, o.prix), ("Rupture", ""))
        self.assertIn("vente en ligne fermée", o.notes)
        a.pages, a.http = {}, Client({url: self.PAGE.replace("true", "false", 1)})   # la boutique rouvre
        [o], _ = a._analyser(p, {"url": url, "titre": "", "conditionnement": "Godet 9cm"}, a._page(url), JOUR)
        self.assertEqual((o.disponibilite, o.prix), ("En stock", "6,00"))


class RetraitSurPlace(unittest.TestCase):
    URL = chateldesvivaces.BASE + "/arbuste/2300-olea-europaea.html"

    def offres(self, reponse):
        a = chateldesvivaces.Adaptateur.__new__(chateldesvivaces.Adaptateur)
        base, a.pages = lire("chatel_olivier.html"), {}
        variantes = {f"{self.URL}?group%5B8%5D={v}": f'<span class="product-stock__message">{reponse}</span>'
                     for v in __import__("re").findall(r'value="(\d+)"', base)}
        a.http = Client({self.URL: base, **variantes})
        o, _ = a._analyser(plante("P109", "Olivier", "Olea", "europaea"), self.URL, a._page(self.URL), JOUR)
        return {x.prix: x for x in o}, a.http.vues

    def test_format_choisi_et_autres_formats(self):
        o, vues = self.offres("En stock, uniquement disponible à la pépinière")
        for prix in ("85,90", "569,00", "179,90"):
            self.assertIn("Retrait sur place", o[prix].notes)
            self.assertEqual((o[prix].frais_port, o[prix].disponibilite), ("", "En stock"))
            self.assertNotIn("Grand sujet", o[prix].notes)
            self.assertEqual(o[prix].ligne()[9], "")   # pas non plus le port minimum de la pépinière, ajouté à l'export
        self.assertEqual(len(vues), 4)   # la fiche et les trois autres grands sujets en stock ; jamais les formats épuisés

    def test_la_ligne_ne_vaut_que_pour_son_format(self):
        o, _ = self.offres("En stock")
        self.assertIn("Retrait sur place", o["85,90"].notes)      # format choisi de la page
        self.assertNotIn("179,90", o)                             # conteneur C35L sans achat en ligne : règle d'avant, non relevé

    def test_pied_de_page_ignore(self):
        self.assertEqual(chateldesvivaces.message_stock("<p>Retrait et vente possible directement à la pépinière</p>"), "")


class MauvaisesPlantes(unittest.TestCase):
    def test_pecher_et_fraise_de_saule(self):
        self.assertTrue(M.hors_plante("P1242", ["Pêcher - Sanguine Ferlay", "https://x.com/product-page/p%C3%AAcher-sanguine-ferlay"]))
        self.assertTrue(M.hors_plante("P1242", ["https://zfarm.fr/produit/pecher-chair-rouge-peche-sanguine/"]))
        self.assertTrue(M.hors_plante("P632", ["Fraise de saule – Suhosine Elite", "https://zfarm.fr/produit/suhosine-saule-fraise/"]))

    def test_vrais_produits_gardes(self):
        self.assertIsNone(M.hors_plante("P1242", ["Cornus sanguinea 'Midwinter Fire'", "https://x.com/cornouiller-sanguin"]))
        self.assertIsNone(M.hors_plante("P632", ["Fraisier 'Mara des Bois'", "https://x.com/fraisier-mara-des-bois"]))
        peche = plante("P387", "Pêcher", "Prunus", "persica")
        # la règle ne range rien sous Pêcher : « Prunus » et « pêcher » cités ensemble ne suffisent pas
        self.assertIsNone(M.recu_d_une_autre_plante(peche, ["Prunus amygdalus à fleurs de pêcher"]))


class VarietesNettoyees(unittest.TestCase):
    """outils/corriger_offres.py, sans lire la BDD en ligne."""
    EXPORT = [["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"],
              ["P659", "Cassissier", "Cassis", "", "Ribes", "nigrum", "Titania = (onglet Variétés)"],
              ["P1247", "Casseille", "Josta, Jostaberry", "", "Ribes", "× nidigrolaria", ""],
              ["P1249", "Cornouiller à fleurs", "", "", "Cornus", "florida", "Rubra = (onglet Variétés)"],
              ["P1114", "Betterave", "Poirée", "", "Beta", "vulgaris", "Rhubarb Chard = (onglet Variétés)"],
              ["P058", "Cordyline", "", "", "Cordyline", "australis", ""], ["P109", "Olivier", "", "", "Olea", "europaea", ""]]

    def setUp(self):
        avant, C.lire = C.lire, lambda nom, dossier: self.EXPORT
        self.addCleanup(setattr, C, "lire", avant)
        self.a = C.Analyse(offres=[])

    def test_caseille_vers_sa_fiche(self):
        def ou(variete, lien):
            d = self.a.decision_lien(["P659", "Cassissier", variete, "X", lien])
            return d and d[:2]
        self.assertEqual(ou("Rives divaricatum Josta", "https://zfarm.fr/produit/caseille-josta/"), ("P1247", ""))
        self.assertEqual(ou("Anita", "https://x.com/1039-casseille-anita-bio.html"), ("P1247", "Anita"))
        # rubrique « cassis-et-casseilles » d'un vrai cassissier : ne bouge pas
        self.assertIsNone(ou("Titania", "https://x.fr/cassis-et-casseilles/ribes-nigrum-titania-cassis-titania/"))

    def test_nom_commun_ou_latin(self):
        for pid, nom in (("P1249", "d Amérique"), ("P1114", "vulgaris Cicla"), ("P058", "d Australie"), ("P109", "olivier d Europe) 230 cm")):
            self.assertEqual(self.a.decider(pid, nom)[:2], (pid, ""), nom)
        self.assertEqual(self.a.decider("P1249", "Rubra")[1], "Rubra")
        self.assertEqual(self.a.decider("P1114", "Rhubarb Chard")[1], "Rhubarb Chard")


class RosesAndreEve(unittest.TestCase):
    P = plante("P697", "Rosier arbustif", "Rosa", "Hybrides arbustifs", ["Espèce type", ("Elisabeth", ["Ausmajesté"]), "Tapis Rouge Interop",
               ("Grande Classe", ["Adharman"]), "Quatre Saisons", "Celsiana", "Mme Boll"])

    def variete(self, nom):
        return rosesandreeve.Adaptateur._variete_entiere(self.P, [rosesandreeve._rosa(nom)], True)

    def test_nom_entier(self):
        for nom in ("Queen Elisabeth", "Elisabeth Guigou® 'Eveshinci'", "Quatre Saisons Blanc Mousseux"):
            self.assertIsNone(self.variete(nom), nom)
        for nom, attendu in (("Elisabeth® 'Ausmajesté'", "Elisabeth"), ("Elisabeth", "Elisabeth"), ("Tapis Rouge® 'Interop' Tige", "Tapis Rouge Interop"),
                             ("Le Grand Huit ®'Adharman' Tige", "Grande Classe"), ("Celsiana (rosier de Cels)", "Celsiana"), ("Mme Boll", "Mme Boll"),
                             ("Celsiana Haute Tige - Pleureur", "Celsiana"), ("Rosier Celsiana", "Celsiana"), ("Celsiana gpt", "Celsiana")):
            self.assertEqual(self.variete(nom), attendu, nom)
        banks = plante("P245", "Rosier de Banks", "Rosa", "banksiae", ["Alba Plena"])
        self.assertEqual(rosesandreeve.Adaptateur._variete_entiere(banks, [rosesandreeve._rosa("R. banksiae 'R. banksiae Alba Plena'")], True), "Alba Plena")
        botaniques = plante("P697", "Rosier arbustif", "Rosa", "Hybrides arbustifs", ["Officinalis", "Mutabilis", "Cristata", "Prosperity"])
        for nom, attendu in (("R. gallica officinalis (Rose de Provins)", "Officinalis"), ("R. chinensis mutabilis", "Mutabilis"),
                             ("R. x centifolia cristata", "Cristata"), ("Pink Prosperity", None)):
            self.assertEqual(rosesandreeve.Adaptateur._variete_entiere(botaniques, [rosesandreeve._rosa(nom)], True), attendu, nom)

    def test_nom_complet(self):
        """Une variété de la fiche au début d'un autre nom : le rosier reste, sous son vrai nom ; à la fin : refusé."""
        def v(nom):
            return rosesandreeve.Adaptateur._nom_complet(self.P, [rosesandreeve._rosa(nom)])
        self.assertEqual(v("Elisabeth Guigou® 'Eveshinci'"), "Elisabeth Guigou")
        self.assertEqual(v("Quatre Saisons Blanc Mousseux Tige"), "Quatre Saisons Blanc Mousseux")
        self.assertIsNone(v("Queen Elisabeth"))
        self.assertIsNone(v("Les Quatre Saisons® 'Meifafio'"))
        the = plante("P639", "Rosier hybride de thé", "Rosa", "Hybrides de thé", ["Peace"])
        self.assertIsNone(rosesandreeve.Adaptateur._nom_complet(the, ["Rosa Peace and Love® 'Chewsunsign'"]))   # décrit dans P696

    def test_tige(self):
        b = rosesandreeve.BASE
        self.assertTrue(rosesandreeve.est_tige(b + "/rosiers-tiges-a-grandes-fleurs-collection/2543-burgundy-ice-prose.html", "Burgundy Ice"))
        self.assertTrue(rosesandreeve.est_tige(b + "/rosiers-pleureurs/1-x.html", "The Fairy Tige"))
        self.assertFalse(rosesandreeve.est_tige(b + "/rosiers-buissons-a-grandes-fleurs-collection/3789-queen-elisabeth.html", "Queen Elisabeth"))
        self.assertFalse(rosesandreeve.est_tige(b + "/vivaces/1-prestige.html", "Prestige"))


class JardinTropic(unittest.TestCase):
    def test_tronc_et_total(self):
        for fmt, attendu in (("80L tronc 140/160 cm - total 200/250cm", ("140-160 cm", "200-250 cm")),
                             ("50L Stipe 120/140cm total 200/250cm", ("120-140 cm", "200-250 cm")),
                             ("45L tronc 90/100 cm - 175/200cm", ("90-100 cm", "175-200 cm")),
                             ("Tige de 80 L 200/225 cm - total 250/300 cm", ("200-225 cm", "250-300 cm")),
                             ("Tronc de 20/30cm- Total 80/100cm", ("20-30 cm", "80-100 cm")),
                             ("doubletroncs - tronc A 40-60 cm - tronc B 30-50 cm", ("40-60 cm", "")),
                             ("Pot de 7 litres – 100/120 cm", ("", "")),
                             ("périmètre de tronc 14/16 cm - 200/250 cm", ("", ""))):
            self.assertEqual(jardintropic._tronc_total(fmt), attendu, fmt)


class VarieteDuTitre(unittest.TestCase):
    def test_jardin_ecologique(self):
        a = jardinecologique.Adaptateur.__new__(jardinecologique.Adaptateur)
        def v(p, titre):
            return a._variete(p, titre)[0]
        caroubier = plante("P090", "Caroubier", "Ceratonia", "siliqua")
        self.assertEqual(v(caroubier, "Caroubier femelle Duraio, Ceratonia siliqua"), "Duraio")
        self.assertEqual(v(caroubier, "Caroubier issu de semis, Ceratonia siliqua 2 ans"), "")
        self.assertEqual(v(plante("P126", "Argousier", "Hippophae", "rhamnoides"),
                           "Argousier femelle « Slunicko », Hippophae rhamnoides, sucré, huile, 2ans"), "Slunicko")
        self.assertEqual(v(plante("P731", "Cornouiller mâle", "Cornus", "mas"), "Cornus mas à gros fruit sucré Szafer"), "Szafer")
        griottier = plante("P606", "Griottier", "Prunus", "cerasus")
        self.assertEqual(v(griottier, "Prunus cerasus, Guigne Belle de Mai, ultra précoce"), "Belle de Mai")
        self.assertEqual(v(plante("P295", "Romarin", "Salvia", "rosmarinus", synonymes=["Rosmarinus officinalis"]),
                           "Rosmarinus officinalis « Droit », Romarin droit"), "")
        self.assertEqual(v(plante("P259", "Valériane rouge", "Valeriana", "rubra"), "Centranthus ruber, Valeriane rouge, ombre ou soleil"), "")

    def test_aatreeshop(self):
        f = aatreeshop.variete_sans_guillemets
        self.assertEqual(f("Groseillier à Maquereau Hinnonmäki Gul''", ["'Hinnonmäki Gul' - Arbustes 2 ans"], ["Groseillier à maquereau"]), "Hinnonmäki Gul")
        self.assertEqual(f("Poirier Black Worcester'", ["Poirier 'Black Worcester' - Scion"], ["Poirier"]), "Black Worcester")
        self.assertEqual(f("Noyer de semi", ["Noyer Seedling - Scion 3 ans"], ["Noyer"]), "")
        self.assertEqual(f("Kiwi baie mâle", ["Kiwi baie mâle- 80-100 cm"], ["Kiwi"]), "")
        self.assertEqual(f("Chataignier", ["Châtaignier - 100-125 CM"], ["Châtaignier"]), "")

    def test_botanic(self):
        def v(p, tete):
            return botanic.Adaptateur._variete_apres_nom(p, tete)
        erable = plante("P480", "Érable du Japon", "Acer", "palmatum")
        oranger, olivier = plante("P757", "Oranger du Mexique", "Choisya", "ternata"), plante("P109", "Olivier", "Olea", "europaea")
        self.assertEqual(v(erable, "Érable du Japon (Acer Palamatum) Ozakazuki"), "Ozakazuki")
        self.assertEqual(v(oranger, "Oranger du Mexique White Dazzler (Choisya Ternata)"), "White Dazzler")
        for p, t in ((olivier, "Olivier argent"), (olivier, "Olivier Stam argent"), (oranger, "Oranger du Mexique (Choisya Ternata)"),
                     (plante("P738", "Laurier du Portugal", "Prunus", "lusitanica"), "Laurier du Portugal Vert")):
            self.assertEqual(v(p, t), "", t)


if __name__ == "__main__":
    unittest.main()
