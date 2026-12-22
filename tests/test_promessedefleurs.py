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


class Groupes(unittest.TestCase):
    """Décision du propriétaire (22/12/2026) : plantes ou variétés différentes vendues ensemble = écartées."""

    def ecarte(self, pl, t):
        lignes, anomalies = releve(pl, t)
        self.assertEqual(lignes, [])
        self.assertIn("Groupe de plantes ou de variétés différentes", anomalies[0][1])

    def test_varietes_differentes(self):   # collection-geranim-nodosum.html
        self.ecarte(plante("Geranium", "nodosum"), page(
            "Collection Geranium nodosum", [("7958", GODET, 4.9, True), ("80237", GODET, 10.9, True)],
            [(1, "Géranium vivace nodosum Clos du Coudray Godet de 8/9 cm"),
             (1, "Géranium vivace nodosum Silverwood Godet de 8/9 cm")], 17.5))

    def test_plantes_differentes(self):   # duo-alternatives-au-gazon.html
        self.ecarte(plante("Achillea", "crithmifolia"), page(
            "Duo alternatives au gazon 5 Lippia nodiflora et 5 Achillea crithmifolia", [("84954", GODET, 7.9, True)],
            [(5, "Achillée - Achillea crithmifolia Godet de 8/9 cm"),
             (5, "Phyla ou Lippia nodiflora - Verveine nodulaire Godet de 8/9 cm")], 45))

    def test_collection_non_commandable(self):   # collection-de-3-phlox-paniculata-nains.html
        self.ecarte(plante("Phlox", "paniculata"), page(
            "Collection de 3 Phlox paniculata nains", [("81098", GODET, 6.9, False), ("81099", GODET, 6.9, True)], []))

    def test_trio_dans_un_pot(self):   # buddleja-davidii-butterfly-candy-trio… : trois variétés, page normale
        self.ecarte(plante("Buddleja", "davidii"), page(
            "Buddleja davidii Butterfly Candy Trio Little Purple, Litttle Pink, Little Lila", [("1", "Pot de 4L/5L", 32.9, True)]))

    def test_plantes_identiques_gardees(self):
        lignes, _ = releve(plante("Geranium", "nodosum"), page(
            "Geranium nodosum par 5", [("7958", GODET, 4.9, True)], [(5, "Géranium vivace nodosum Godet de 8/9 cm")], 20))
        self.assertEqual([(r[5], r[7], r[16]) for r in lignes], [("4,00", "Godet 8/9 cm", "5 ; 20,00")])

    def test_melanges(self):
        for nom in ("Graines de Canna indica  - Balisier en mélange", "Graines de Pétunia hybrida Duo Mixed F1",
                    "Graines de Zinnia elegans Cresto! Citrus Mixture", "Graines de Souci des jardins varié - Calendula officinalis",
                    "Radis variétés rond en mélange - Raphanus sativus", "Chicorées Mélange Italien - Cichorium intybus"):
            self.assertTrue(D.groupe_de_varietes(nom), nom)

    def test_pas_un_groupe(self):
        for nom in ("Hortensia - Hydrangea macrophylla Red Reggae (Music Collection)", "Nepeta Kit Cat - Chataire",
                    "Clématite - Clematis tangutica Tibetan Mix", "Hibiscus syriacus Tricolor - Althéa tricolore", "Hortensia - Hydrangea serrata Impératrice Eugénie (Collection 1900)",
                    "Graines de Cosmos Capriola - Cosmos bipinnatus", "Ciste - Cistus varius", "Canna Striped Beauty"):
            self.assertFalse(D.groupe_de_varietes(nom), nom)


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
