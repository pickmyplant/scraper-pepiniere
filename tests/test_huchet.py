"""Huchet : « Bonsai » et « Plateau » sont reconnus (en note), les autres formats restent « non reconnus »."""
from adapters.pepinieres_huchet import note_format_sans_contenant as n


def test_bonsai_plateau():
    assert "non reconnu" not in n("Bonsai") and "Bonsai" in n("Bonsai")
    assert "non reconnu" not in n("Plateau")


def test_autre_format():
    assert n("Truc") == "Format non reconnu : « Truc »"
