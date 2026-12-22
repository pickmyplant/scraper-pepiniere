"""Auguste : les lignes de facturation sans rubrique (APPLE 2 074,85 €) ne sont pas des plants."""
from adapters.pepiniereauguste import _format, facturation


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
