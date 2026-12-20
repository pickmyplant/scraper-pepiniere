"""Auguste : les lignes de facturation sans rubrique (APPLE 2 074,85 €) ne sont pas des plants."""
from adapters.pepiniereauguste import facturation


def test_facturation():
    assert facturation({"categories": [], "variable": False, "prix": ("2074.85", "")})
    assert not facturation({"categories": [], "variable": False, "prix": ("38.00", "")})  # YUZU, sans rubrique
    assert not facturation({"categories": ["pommiers"], "variable": False, "prix": ("200.00", "")})
    assert not facturation({"categories": [], "variable": True, "prix": ("", "")})
