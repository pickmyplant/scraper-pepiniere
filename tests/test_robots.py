"""Lecture de robots.txt : le groupe visé est choisi par le jeton produit du robot (15/12/2026 : « oBot » bloquait
tout le site Huchet par simple sous-chaîne de la signature « …robot de test »)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.http import Robots, jeton_robot  # noqa: E402

BASE = "https://x.test"


def test_jeton():
    assert jeton_robot() == "scraper-pepiniere"


def test_obot_ne_nous_vise_pas():
    r = Robots("User-agent: *\nDisallow: /panier\n\nUser-agent: oBot\nUser-agent: Titan\nDisallow: /\n")
    assert r.autorise(BASE + "/sitemap.xml")
    assert r.autorise(BASE + "/fiche-1.html")
    assert not r.autorise(BASE + "/panier")


def test_groupe_etoile():
    r = Robots("User-agent: *\nDisallow: /*addtocart*\nDisallow: /a/\n")
    assert not r.autorise(BASE + "/x?addtocart=1")
    assert not r.autorise(BASE + "/a/b")
    assert r.autorise(BASE + "/b")


def test_groupe_specifique_nous_bloque():
    for nom in ("scraper-pepiniere", "Scraper-Pepiniere"):
        r = Robots(f"User-agent: *\nDisallow:\n\nUser-agent: {nom}\nDisallow: /\n")
        assert not r.autorise(BASE + "/fiche.html")


def test_autre_robot_ne_nous_bloque_pas():
    r = Robots("User-agent: GoogleBot\nUser-agent: robot\nDisallow: /\n")
    assert r.autorise(BASE + "/fiche.html")
