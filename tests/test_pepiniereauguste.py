"""Auguste : les lignes de facturation sans rubrique (APPLE 2 074,85 €) ne sont pas des plants."""
from adapters.pepiniereauguste import Adaptateur, _format, facturation
from core.bdd import Plante


def test_facturation():
    assert facturation({"categories": [], "variable": False, "prix": ("2074.85", "")})
    assert not facturation({"categories": [], "variable": False, "prix": ("38.00", "")})  # YUZU, sans rubrique
    assert not facturation({"categories": ["pommiers"], "variable": False, "prix": ("200.00", "")})
    assert not facturation({"categories": [], "variable": True, "prix": ("", "")})


def test_scion_fort_et_preforme():
    """Trois choix, trois prix sur la même fiche (Poirier Doyenné du Comice : 23, 28,50 et 34 €, vu le 22/12/2026)."""
    assert [_format(x)[2] for x in ("Scion", "Scion fort", "Scion préformé")] == ["Scion", "Scion fort", "Scion préformé"]
    assert _format("Scion fort")[0] == "Racines nues"
    assert _format("Demi-tige")[2] == "Demi-tige"
    assert _format("Pot 3,5L")[::2] == ("Pot 3,5 L", "")
    assert _format("Racine nue")[2] == ""


def _formes(*declinaisons):
    """[(forme, porte-greffe, prix, en stock)] d'une fiche, sans visiter le site."""
    a = Adaptateur.__new__(Adaptateur)
    a.declinaisons = {1: [{"libelle": f"Forme: {f}, Porte Greffe: {g}", "prix": (p, ""), "stock": s} for f, g, p, s in declinaisons]}
    fiche = {"id": 1, "url": "https://www.pepiniereauguste.com/produit/x/", "titre": "Pommier Akane", "court": "", "texte": "",
             "categories": ["pommiers"], "rubriques": [], "prix": ("", ""), "stock": True, "achetable": True, "variable": True}
    o = a._analyser(Plante("P470", "Pommier", [], [], "Malus", "domestica", []), fiche, "22/12/2026")[0]
    return sorted((x.prix, x.hauteur_forme) for x in o)


def test_porte_greffe_quand_il_distingue():
    assert _formes(("Scion", "MM106", "23.00", True), ("Scion", "Franc Bittenfelder", "23.00", True), ("Scion fort", "MM106", "28.50", True)) == [
        ("23,00", "Scion, greffé sur Franc Bittenfelder"), ("23,00", "Scion, greffé sur MM106"), ("28,50", "Scion fort")]
    # le libellé ne change pas quand l'autre porte-greffe est en rupture
    assert _formes(("Scion", "MM106", "23.00", True), ("Scion", "Franc", "23.00", False)) == [("23,00", "Scion, greffé sur MM106")]
    assert _formes(("Scion", "Franc", "23.00", True)) == [("23,00", "Scion")]
