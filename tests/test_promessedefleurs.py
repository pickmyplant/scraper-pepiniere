"""Promesse de Fleurs : prix des collections, racines nues en motte, circonférence du tronc (vraies pages, 22/12/2026)."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import promessedefleurs as D
from core.bdd import Plante
from core.lots import regrouper_lots

LIEN = "https://www.promessedefleurs.com/vivaces/x.html"


def plante(genre, espece, nom="Plante", autres=(), synonymes=()):
    return Plante(id="P001", nom_commun=nom, autres_noms=list(autres), synonymes_latins=list(synonymes),
                  genre=genre, espece=espece, varietes=[])


def page(nom, variantes, collection=None, prix=0):
    """variantes : (sku, format, prix, en stock) ; collection : (quantité, nom) de chaque plante, ou None (rupture)."""
    p = {"@type": "ProductGroup", "name": nom, "hasVariant": [
        {"@type": "Product", "sku": s, "disambiguatingDescription": f, "offers": {
            "price": x, "availability": "https://schema.org/" + ("InStock" if ok else "OutOfStock")}}
        for s, f, x, ok in variantes]}
    t = '<script type="application/ld+json">%s</script>' % json.dumps(p)
    if collection is None:
        return t
    t += '<body id="html-body" class="plantfit-display page-product-bundle catalog-product-view">'
    if collection:
        config = {"options": {str(i): {"selections": {str(100 + i): {"qty": q, "name": n}}}
                              for i, (q, n) in enumerate(collection)},
                  "selected": {str(i): [str(100 + i)] for i in range(len(collection))},
                  "prices": {"oldPrice": {"amount": 99}, "finalPrice": {"amount": prix}}, "priceType": "1"}
        t += "<script>return { optionConfig: %s, regularPriceKey: 'oldPrice' }</script>" % json.dumps(config)
    return t


def releve(pl, t):
    a = object.__new__(D.Adaptateur)   # sans réseau
    offres, anomalies = a._analyser(pl, LIEN, t, "latin", "22/12/2026")
    return regrouper_lots([o.ligne() for o in offres])[0], anomalies


GODET = "Godet de 8/9 cm"


class Collections(unittest.TestCase):
    def test_prix_de_la_collection(self):
        # collection-geranim-nodosum.html : 17,50 € les 3, et non 4,90 / 7,92 / 10,90 € (plantes vendues seules)
        t = page("Collection Geranium nodosum",
                 [("7958", GODET, 4.9, True), ("8275", GODET, 7.92, True), ("80237", GODET, 10.9, True)],
                 [(1, "Géranium vivace nodosum  Godet de 8/9 cm"),
                  (1, "Géranium vivace nodosum Clos du Coudray Godet de 8/9 cm"),
                  (1, "Géranium vivace nodosum Silverwood Godet de 8/9 cm")], 17.5)
        lignes, _ = releve(plante("Geranium", "nodosum"), t)
        self.assertEqual([(r[5], r[7], r[8], r[16]) for r in lignes],
                         [("5,83", "Godet 8/9 cm", "En stock", "3 ; 17,50")])

    def test_quantites(self):   # duo-arabis-caucasica : 2 + 3 plants, 14,90 €
        t = page("Duo Arabis caucasica rose et blanc pour rocaille",
                 [("85315", GODET, 5.9, True), ("87564", GODET, 4.9, True)],
                 [(2, "Arabis caucasia Rosea - Arabette du Caucase Godet de 8/9 cm"),
                  (3, "Arabis caucasica Snowcap (Schneehaube) Godet de 8/9 cm")], 14.9)
        lignes, _ = releve(plante("Arabis", "caucasica"), t)
        self.assertEqual([(r[5], r[16]) for r in lignes], [("2,98", "5 ; 14,90")])

    def test_pots_differents(self):   # collection-3-hibiscus-syriacus : pas un seul contenant
        t = page("Collection 3 Hibiscus syriacus à fleurs doubles", [("1", "Pot de 2L/3L", 26.9, True)],
                 [(1, "Hibiscus syriacus White Chiffon - Althéa blanc  Pot de 2L/3L"),
                  (1, "Hibiscus syriacus Lavender Chiffon - Althéa rose Pot de 3L/4L")], 44.9)
        lignes, _ = releve(plante("Hibiscus", "syriacus"), t)
        self.assertEqual([(r[7], r[16]) for r in lignes], [("", "2 ; 44,90")])
        self.assertIn("Pot de 3L/4L", lignes[0][13])

    def test_une_plante_manque(self):   # collection-de-3-phlox-paniculata-nains.html : plus commandable
        t = page("Collection de 3 Phlox paniculata nains",
                 [("81098", GODET, 6.9, False), ("81099", GODET, 6.9, True), ("81100", GODET, 5.9, True)], [])
        lignes, _ = releve(plante("Phlox", "paniculata"), t)
        self.assertEqual([(r[5], r[8]) for r in lignes], [("", "Rupture")])

    def test_plantes_differentes(self):   # duo-alternatives-au-gazon.html
        t = page("Duo alternatives au gazon 5 Lippia nodiflora et 5 Achillea crithmifolia",
                 [("84954", GODET, 7.9, True), ("80964", GODET, 4.13, True)],
                 [(5, "Achillée - Achillea crithmifolia Godet de 8/9 cm"),
                  (5, "Phyla ou Lippia nodiflora - Verveine nodulaire Godet de 8/9 cm")], 45)
        for pl in (plante("Achillea", "crithmifolia", "Achillée à feuilles de criste"),
                   plante("Phyla", "nodiflora", "Verveine nodiflore", synonymes=["Lippia nodiflora"])):
            lignes, anomalies = releve(pl, t)
            self.assertEqual(lignes, [])
            self.assertIn("Collection de plantes différentes", anomalies[0][1])

    def test_nom_francais_accepte(self):
        self.assertEqual(D.autres_genres(plante("Tropaeolum", "majus", "Capucine"), ["Capucine Alaska Godet"]), [])

    def test_plante_seule_inchangee(self):   # « trio » : trois variétés dans un même pot, page normale
        t = page("Buddleja davidii Butterfly Candy Trio Little Purple", [("1", "Pot de 4L/5L", 32.9, True)])
        lignes, _ = releve(plante("Buddleja", "davidii"), t)
        self.assertEqual([(r[5], r[7], r[16]) for r in lignes], [("32,90", "Pot 4 à 5 L", "")])


class Formats(unittest.TestCase):
    def test_racines_nues_en_motte(self):   # rosa-louis-bleriot-rosier-paysager.html : 14,90 et 19,90 €
        t = page("Rosa Louis Blériot - Rosier paysager",
                 [("8892311", "Racines nues", 14.9, True), ("889231", "Racines nues en motte", 19.9, True)])
        lignes, _ = releve(plante("Rosa", "Louis"), t)
        self.assertEqual([(r[5], r[7]) for r in lignes],
                         [("14,90", "Racines nues"), ("19,90", "Racines nues en motte")])

    def test_circonference(self):   # bouleau Doorenbos : 49 et 85 € en racines nues 200/250 cm
        self.assertEqual(D.tronc("Racines nues, Tige, Tige 6/8 (Hauteur livrée env. 200/250cm)"), "6/8")
        for d in ("Racines nues (Hauteur livrée env. 200/250cm)", "Pot de 4L/5L, 1/4 de tige (Hauteur livrée env. 50/60cm)",
                  "Pot de 12L/15L, Tige (Hauteur livrée env. 120/150cm)", "Tige 90/100 cm"):
            self.assertEqual(D.tronc(d), "", d)

    def test_deux_prix_du_vendeur_gardes(self):   # verveine citronnelle : deux références du même godet, vrai écart
        t = page("Verveine citronnelle - Aloysia triphylla en plants",
                 [("3609021", GODET, 3.9, True), ("9615", GODET, 4.9, True)])
        lignes, _ = releve(plante("Aloysia", "triphylla"), t)
        self.assertEqual([r[5] for r in lignes], ["3,90", "4,90"])
        self.assertIn("Réf. 9615", lignes[1][13])


if __name__ == "__main__":
    unittest.main()
