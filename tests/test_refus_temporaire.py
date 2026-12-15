"""Refus 429/503 : pauses puis nouvel essai ; refus persistant -> Bloque(temporaire=True) ; 403 -> arrêt immédiat."""
import pytest

import config
from core import http


class Rep:
    def __init__(self, code, entetes=None, texte="<html>ok</html>"):
        self.status_code, self.headers, self.text, self.content = code, entetes or {}, texte, texte.encode()

    def raise_for_status(self):
        pass


def client(monkeypatch, codes):
    pauses = []
    monkeypatch.setattr(http.time, "sleep", lambda s: pauses.append(s))
    monkeypatch.setattr(http.ClientPoli, "_attendre", lambda self: None)
    c = http.ClientPoli.__new__(http.ClientPoli)
    c.base, c.delai_min, c.delai_max, c._derniere, c.nb_requetes = "https://x.fr", 0, 0, 0.0, 0
    c.robots = http.Robots("")
    suite = iter(codes)
    c.session = type("S", (), {"get": lambda self, url, timeout=None: next(suite)})()
    return c, pauses


def test_pause_puis_succes(monkeypatch):
    c, pauses = client(monkeypatch, [Rep(429), Rep(200)])
    assert c._get("https://x.fr/a").status_code == 200
    assert pauses == [config.PAUSES_REFUS_TEMPORAIRE_S[0]]


def test_retry_after_plus_long(monkeypatch):
    c, pauses = client(monkeypatch, [Rep(503, {"Retry-After": "600"}), Rep(200)])
    c._get("https://x.fr/a")
    assert pauses == [600]


def test_retry_after_plafonne(monkeypatch):
    c, pauses = client(monkeypatch, [Rep(503, {"Retry-After": "99999"}), Rep(200)])
    c._get("https://x.fr/a")
    assert pauses == [config.RETRY_AFTER_MAX_S]


def test_refus_persistant_est_temporaire(monkeypatch):
    c, pauses = client(monkeypatch, [Rep(503)] * 3)
    with pytest.raises(http.Bloque) as e:
        c._get("https://x.fr/a")
    assert e.value.temporaire and pauses == list(config.PAUSES_REFUS_TEMPORAIRE_S)


def test_403_arret_immediat(monkeypatch):
    c, pauses = client(monkeypatch, [Rep(403)])
    with pytest.raises(http.Bloque) as e:
        c._get("https://x.fr/a")
    assert not e.value.temporaire and pauses == []
