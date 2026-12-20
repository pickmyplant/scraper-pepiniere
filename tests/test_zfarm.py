"""Analyse des fiches ZFarm (adapters/zfarm.py) : prix de la fiche, barème dégressif, conditionnement, hauteur."""
from adapters import zfarm as Z
from core.formatting import contenant, type_produit_de

PAGE = ('<p class="price"><span class="woocommerce-Price-amount amount"><bdi>7,50&nbsp;<span>&euro;</span></bdi></span>'
        ' TTC <small>à l’unité · tarif dégressif au panier</small></p>'
        '<p>Prix TTC par plant de la même référence : 1 à 9 à 7,50 € · 10 à 24 à 6,50 € · dès 100 à 3,20 €. Quantité</p>')
PROMO = '<p class="price"><del><bdi>20,00&nbsp;€</bdi></del><ins><bdi>15,00&nbsp;€</bdi></ins></p>'


def test_prix_fiche():
    assert Z.prix_fiche(PAGE) == (7.5, None)
    assert Z.prix_fiche(PROMO) == (15.0, 20.0)


def test_bareme():
    assert Z.bareme(PAGE).startswith("1 à 9 à 7,50 €") and Z.bareme(PAGE).endswith("dès 100 à 3,20 €")


def test_conditionnement_et_hauteur():
    c = Z.conditionnement("<p>Conditionnement : En pot de 2 L, plant de 40/60 cm Description</p>")
    assert contenant(c) == "Pot 2 L" and Z.hauteur_de(c) == "40-60 cm"
    c = Z.conditionnement("Conditionnement : en racines nues, plant de 150cm+")
    assert contenant(c) == "Racines nues" and Z.hauteur_de(c) == "150 cm"
    assert type_produit_de("Racines nues") == "Plants"
