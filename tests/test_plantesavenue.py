"""Plantes Avenue : formes conduites, hauteurs sans unité, boîtes et sachets de graines (vrais formats, 22/12/2026)."""
from adapters import plantesavenue as A
from core.bdd import Plante

ARBRE = A.BASE + "/arbres-fruitiers/x.html"


def lire(*formats, url=ARBRE):
    a = A.Adaptateur.__new__(A.Adaptateur)
    page = {"nom": "Poirier", "car": {"Genre": "Pyrus", "Espèce": "communis"}, "lieu": "Orleans (45)",
            "lignes": [{"titre": f, "prix": 10.0 + i, "barre": None, "dispo": True} for i, f in enumerate(formats)]}
    o, _ = a._analyser(Plante("P390", "Poirier", [], [], "Pyrus", "communis", []), url, page, "22/12/2026")
    return sorted(o, key=lambda x: x.prix)


def test_formes_conduites():
    o = lire("Pot de 15L - 1/2 tige - 150/175 cm", "Pot de 15L - Palmette oblique - 150/175 cm", "Pot de 15L - Double U - 150/175 cm",
             "Pot de 15L - Simple U - 150/175 cm", "Pot de 15L - 1/2 tige", "Pot de 10 Litres - Simple U")
    assert [x.hauteur_forme for x in o] == ["Demi-tige, 150-175 cm", "Palmette oblique, 150-175 cm", "Double U, 150-175 cm",
                                            "Simple U, 150-175 cm", "Demi-tige", "Simple U"]
    assert o[0].contenant == "Pot 15 L"


def test_age_et_label_en_notes():
    a, b = lire("Pot de 12L - Gobelet 3 ans", "Pot de 12L - Gobelet 3 ans - LABEL ROUGE")
    # deux prix normaux chez le vendeur : le label est écrit à côté de la forme (24/12/2026 : le client ne voyait pas pourquoi)
    assert (a.hauteur_forme, b.hauteur_forme) == ("Gobelet", "Gobelet, Label Rouge")
    assert "Âge : 3 ans" in a.notes and "Label Rouge" not in a.notes and "Label Rouge" in b.notes


def test_hauteur_sans_unite():
    a, b = lire("Pot de 70 Litres - Tronc 30/40 - Hauteur 125/150", "Pot de 70 Litres - Tronc 20/30 - Hauteur 120/150")
    assert (a.contenant, a.hauteur_forme, b.hauteur_forme) == ("Pot 70 L", "125-150 cm", "120-150 cm")
    assert "Hauteur du tronc 30-40 cm" in a.notes


def test_graines():
    g = A.BASE + "/graines/100-graines-de-haricot.html"
    o = lire("Boite - 5 mètres", "Boite - 10 mètres", "Boite", "Sachet", "Sachet économique", url=g)
    assert [x.contenant for x in o] == ["Boîte de graines 5 mètres", "Boîte de graines 10 mètres", "Boîte de graines",
                                        "Sachet de graines", "Sachet de graines économique"]
    assert {x.ligne()[19] for x in o} == {"Graines"}


def test_inchanges():
    o = lire("Pot de 4L - 20/40 cm", "Pot de 15L - 120/150 cm", "Pot de 3L - Echelle bambou 60/120 cm", "Pot de 2L/3L", "Racines nues")
    assert [(x.contenant, x.hauteur_forme) for x in o] == [("Pot 4 L", "20-40 cm"), ("Pot 15 L", "120-150 cm"), ("Pot 3 L", ""),
                                                           ("Pot 2 à 3 L", ""), ("Racines nues", "")]


def test_lot_de_pots():
    o = lire("Lot de 6 pots de 2 litres - SILENCE, ça pousse !")[0]
    assert o.contenant == "Pot 2 L" and "lot de 6" in o.notes


def test_plusieurs_varietes_ecartees():
    a = A.Adaptateur.__new__(A.Adaptateur)
    p = Plante("P630", "Basilic", [], [], "Ocimum", "basilicum", [])
    page = lambda nom: {"nom": nom, "car": {"Genre": "Ocimum", "Espèce": "basilicum"}, "lieu": "x",
                        "lignes": [{"titre": "Sachet", "prix": 4.2, "barre": None, "dispo": True}]}
    assert a._analyser(p, ARBRE, page("Graines de Basilic Tapis de 3 variétés - Vilmorin"), "22/12/2026")[0] == []


def test_coloris_varies_ecartes():
    for t in ("Bulbe de Muscari Variés", "Bulbe d'Iris de Hollande Variés", "Graines de pensée géante variée", "Violette cornue variée",
              "Graines de pâquerette Tapis varié - Vilmorin", "Rose d'inde variés", "Bruyère d'été Beauty Lady® Variée, Calluna",
              "Graines de Pois de senteur Heirloom Mixed - Thompson & Morgan"):
        assert A.MELANGE.search(t), t
    # vraies variétés multicolores ou panachées
    for t in ("Bugle rampante Multicolor, Ajuga", "Chlorophytum varié", "Ciboulette Mixed One", "Pervenche major variegata",
              "Weigela Ebony & ivory®", "Graines de Pois de senteur Bicolour Purple", "Saule crevette Hakuro Nishiki tricolore"):
        assert not A.MELANGE.search(t), t


def test_nom_commun_et_espece():
    """Vinca major (P1232) : « Pervenche major » n'écrit ni « Vinca » ni « Grande pervenche » (22/12/2026)."""
    a = A.Adaptateur.__new__(A.Adaptateur)
    v = A.BASE + "/plantes-vivaces/"
    a.produits = [{"url": v + u, "rubrique": "plantes-vivaces", "titre": t} for u, t in [
        ("99995468-pervenche-major-3565420022928.html", "Pervenche major"),
        ("99995469-pervenche-major-variegata-3565420022942.html", "Pervenche panachée"),
        ("100004687-pervenche-major-ssp-hirsuta-3565421138604.html", "Pervenche major ssp. hirsuta"),
        ("99995472-pervenche-minor-3565420022966.html", "Pervenche minor"),
        ("1-plantain-major-3565420022966.html", "Plantain major")]]
    res = a.candidats(Plante("P1232", "Grande pervenche", [], [], "Vinca", "major", []))
    assert [p["titre"] for p in res] == ["Pervenche major", "Pervenche panachée", "Pervenche major ssp. hirsuta"]


def test_espece_voisine_refusee():
    a = A.Adaptateur.__new__(A.Adaptateur)
    page = lambda e: {"nom": "Pervenche", "car": {"Genre": "Vinca", "Espèce": e}, "lieu": "x",
                      "lignes": [{"titre": "Godet", "prix": 6.0, "barre": None, "dispo": True}]}
    major, minor = (Plante(i, "Pervenche", [], [], "Vinca", e, []) for i, e in (("P1232", "major"), ("P865", "minor")))
    lire = lambda p, e: len(a._analyser(p, ARBRE, page(e), "22/12/2026")[0])
    assert [lire(major, "major"), lire(major, "minor"), lire(minor, "major"), lire(minor, "minor")] == [1, 0, 0, 1]
    assert lire(major, "majro") == 1   # vraie faute de frappe
