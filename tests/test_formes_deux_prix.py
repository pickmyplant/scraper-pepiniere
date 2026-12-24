"""Deux prix pour un même produit (23/12/2026) : la forme ou la taille que le vendeur affiche doit être relevée.
Libellés lus sur les pages du Jardin de Pascal, du Pic Vert, de Meilland, de Ripaud et de Jardinerie.fr."""
from adapters import jardindupicvert as V
from adapters import jardinerie as J
from adapters import lejardindepascal as P
from adapters import meillandrichardier as R
from adapters import ripaud as I
from core.bdd import Plante


def neuf(module, **attributs):
    a = module.Adaptateur.__new__(module.Adaptateur)
    for k, v in attributs.items():
        setattr(a, k, v)
    return a


def lignes(offres):
    return [(o.prix, o.contenant, o.hauteur_forme) for o in offres]


# ---------- Le Jardin de Pascal
def test_pascal_formes():
    h = P.hauteur_forme
    assert h("En pot de 70-90 litres cépée hauteur (hors pot) 175-200 cm") == "175-200 cm, Cépée"
    assert h("Motte biodégradable cépée hauteur 200-250 cm") == "200-250 cm, Cépée"
    assert [h(f"En pot de 15-20 litres forme {f} hauteur (hors pot) 080-100 cm") for f in ("spirale", "bonsaï", "3 boules superposées")] == [
        "80-100 cm, Spirale", "80-100 cm, Bonsaï", "80-100 cm, 3 boules superposées"]
    assert h("En pot de 20-25 litres forme boule diamètre 035-040 cm") == "Boule, diamètre 35-40 cm"
    assert h("En pot de 15-20 litres tige hauteur du tronc (hors pot) 090-110 cm diamètre de la tête 030-040 cm") == "Tige, tronc 90-110 cm, tête 30-40 cm"
    assert h("En pot de 15-20 litres buisson largeur 040-060 cm") == "Buisson, diamètre 40-60 cm"   # Viburnum davidii, 62,05 et 78,75 €
    assert h("En pot de 15-20 litres tige hauteur du tronc (hors pot) 090-110 cm diamètre de la boule 040-050 cm") == "Tige, tronc 90-110 cm, tête 40-50 cm"
    # hauteur connue : « largeur », pour que le site garde la hauteur
    assert h("En pot de 25-30 litres forme espalier hauteur (hors pot) 150-175 cm - largeur 100 cm") == "150-175 cm, Espalier, largeur 100 cm"
    assert h("En pot de 15-20 litres diamètre 040-050 cm") == "Diamètre 40-50 cm"
    # inchangés
    assert h("En pot de 50-70 litres tige hauteur du tronc (hors pot) 190-210 cm circonférence du tronc 12-14 cm") == "Tige, tronc 190-210 cm"
    assert h("En pot de 15-20 litres buisson hauteur (hors pot) 080-100 cm") == "80-100 cm"
    assert h("En pot de 10-12 litres hauteur (hors pot) 060-080 cm") == "60-80 cm"
    assert h("En pot de 15-20 litres buisson") == "Buisson"
    assert h("En pot de 10-12 litres gobelet 2-3 ans d'âge") == "Gobelet"
    assert h("") == ""


def test_pascal_buisson_quand_il_distingue():
    """Érable de Buerger : 1 028,96 € en buisson, 1 141,46 € sans forme dite, même pot et même hauteur."""
    b, n = "En pot de 110-130 litres buisson hauteur (hors pot) 300-350 cm", "En pot de 110-130 litres hauteur (hors pot) 300-350 cm"
    assert P.hauteur_forme(b, {b, n}) == "300-350 cm, Buisson"
    assert P.hauteur_forme(n, {b, n}) == "300-350 cm"


def _pascal(*formats):
    page = {"nom": "Chêne-liège (Quercus suber)", "latin": ["Chêne-liège", "Quercus suber"],
            "lignes": [{"titre": t, "ref": r, "prix": p, "barre": None, "dispo": True} for t, r, p in formats]}
    return neuf(P)._analyser(Plante("P307", "Chêne-liège", [], [], "Quercus", "suber", []), "https://x.test/a.html", page, "23/12/2026")[0]


def test_pascal_reference_seulement_si_rien_ne_distingue():
    t = "En pot de 70-90 litres cépée hauteur (hors pot) 175-200 cm"
    o = _pascal((t, "11", 444.15), (t, "12", 449.85), ("En pot de 70-90 litres buisson hauteur (hors pot) 175-200 cm", "13", 400.0))
    assert [("Réf. " in x.notes, x.hauteur_forme) for x in o] == [(False, "175-200 cm"), (True, "175-200 cm, Cépée"), (True, "175-200 cm, Cépée")]
    # la circonférence, notée à part, distingue déjà les deux offres
    c = "En pot de 50-70 litres tige hauteur du tronc (hors pot) 190-210 cm circonférence du tronc %s cm"
    assert not any("Réf." in x.notes for x in _pascal((c % "12-14", "1", 409.39), (c % "14-16", "2", 500.0)))
    assert "Âge 2-3 ans" in _pascal(("En pot de 10-12 litres gobelet 2-3 ans d'âge", "1", 66.15))[0].notes


def test_pascal_reference_lue_dans_la_page():
    tr = ('<tr id="comb_%s" class="x"><td><p class="d_c_datas"> - : En pot de 15-20 litres buisson hauteur (hors pot) 080-100 cm </p></td>'
          '<td class="td_price"><span class="price our_price_display product-price">%s €</span></td>'
          '<td><input type="hidden" name="id_product_attribute"\n   value="%s"><button class="add-to-cart"></button></td></tr>')
    html = '<h1 id="product-title">x</h1>' + tr % ("36856", "131,53", "36856") + tr % ("36855", "161,18", "36855")
    http = type("H", (), {"get": lambda s, u: type("R", (), {"text": html})()})()
    assert [(x["ref"], x["prix"]) for x in neuf(P, http=http, pages={})._page("u")["lignes"]] == [("36856", 131.53), ("36855", 161.18)]


# ---------- Le Jardin du Pic Vert
def _picvert(*formats):
    fiche = {"nom": "Pommier 'Elstar'", "botanique": "Malus domestica 'Elstar'",
             "decls": [{"format": f, "sku": s, "prix": p, "barre": None, "paliers": [], "dispo": True} for f, s, p in formats]}
    return neuf(V)._analyser(Plante("P470", "Pommier", [], [], "Malus", "domestica", []), "https://x.test/1-a.html", fiche, "23/12/2026")[0]


def test_picvert_palmettes_et_cordons():
    assert lignes(_picvert(("Racines nues, Palmette simple U", "1", 45), ("Racines nues, Palmette Verrier", "2", 199),
                           ("Racines nues, Cordon simple (Hauteur livrée env. 60cm)", "3", 69))) == [
        ("45,00", "Racines nues", "Palmette simple U"), ("69,00", "Racines nues", "60 cm, Cordon simple"),
        ("199,00", "Racines nues", "Palmette Verrier")]


def test_picvert_deux_articles_au_meme_libelle():
    f = "Racines nues, Gobelet (Hauteur livrée env. 140/160cm)"
    assert [x.notes[-11:] for x in _picvert((f, "782991", 37.9), (f, "790611", 42.9))] == ["Réf. 782991", "Réf. 790611"]


def test_picvert_contenants():
    assert V.contenant_pv("pour 10 m?") == V.contenant_pv("pour 10 m²") == "Sachet de graines pour 10 m²"
    assert V.contenant_pv("Racines nues en motte") == "Racines nues en motte"
    assert V.contenant_pv("Racines nues, Gobelet (Hauteur livrée env. 140/160cm)") == "Racines nues"


# ---------- Meilland Richardier
def _meilland(*formats):
    g = {"name": "Abricotier 'X'", "description": "Prunus armeniaca", "hasVariant": [
        {"sku": s, "disambiguatingDescription": f, "offers": [{"price": p, "availability": "https://schema.org/InStock"}]} for f, s, p in formats]}
    return neuf(R)._analyser(Plante("P386", "Abricotier", [], [], "Prunus", "armeniaca", []), "https://x.test/a.html", g, "", "23/12/2026")[0]


def test_meilland():
    pot = "Pot de 7,5L/10L, %s (Hauteur livrée env. 125/150cm)"
    assert lignes(_meilland((pot % "Gobelet", "1", 49), (pot % "Demi-Tige", "2", 72.5))) == [
        ("49,00", "Pot 7,5 à 10 L", "125-150 cm, Gobelet"), ("72,50", "Pot 7,5 à 10 L", "125-150 cm, Demi-tige")]
    assert [x.contenant for x in _meilland(("Racines nues", "1", 14.5), ("Racines nues en motte", "2", 19.5))] == ["Racines nues", "Racines nues en motte"]
    assert ["Réf. 3609021" in x.notes or "Réf. 9615" in x.notes for x in _meilland(("Godet de 8/9 cm", "3609021", 3.9), ("Godet de 8/9 cm", "9615", 5.5))] == [True, True]


# ---------- Ripaud
def test_ripaud():
    def h(*libelles):
        fiche = {"nom": "PAULOWNIA tomentosa", "decls": [{"libelle": x, "prix": 100.0 + i, "dispo": True} for i, x in enumerate(libelles)]}
        o = neuf(I)._analyser(Plante("P1151", "Paulownia", [], [], "Paulownia", "tomentosa", []), "https://x.test/1-paulownia-tomentosa.html", fiche, "23/12/2026")[0]
        return {x.prix: x.hauteur_forme for x in o}
    assert list(h("Racines nues Scion 10/12", "Racines nues Scion 12/14").values()) == ["Scion, circonférence 10-12 cm", "Scion, circonférence 12-14 cm"]
    assert h("Pot Tige palissé 8/10")["100,00"] == "Tige, Palissé, circonférence 8-10 cm"
    assert h("Motte grillagée 1/2 tige Boule 60/70cm")["100,00"] == "Demi-tige, Boule, diamètre 60-70 cm"
    assert h("Racines nues Tige 8/10")["100,00"] == "Tige, circonférence 8-10 cm"
    assert h("Pot de 10L Baliveau Hauteur plante à la livraison 175/200cm")["100,00"].endswith("175-200 cm")


# ---------- Jardinerie.fr
def _jardinerie(tronc, *formats):
    a = neuf(J, pages={"u": {"formats": [{"titre": t, "prix": p, "barre": None} for t, p in formats], "indispo": False, "tronc": tronc}})
    p = {"url": "u", "titre": "Chalef", "latin": "Elaeagnus ebbingei", "dispo": True}
    return [x.hauteur_forme for x in a._analyser(Plante("P133", "Chalef", [], [], "Elaeagnus", "ebbingei", []), p, "23/12/2026")[0]]


def test_jardinerie():
    assert _jardinerie(True, ("4 - 6 cm - 150 cm", 179.99), ("4 - 6 cm - 180 cm", 199.99)) == [
        "Tronc 150 cm, circonférence 4-6 cm", "Tronc 180 cm, circonférence 4-6 cm"]
    assert _jardinerie(False, ("20 - 40 cm", 13.49), ("20 - 40 cm XXL", 23.99)) == ["20-40 cm", "20-40 cm, XXL"]
    assert _jardinerie(False, ("20 - 40 cm 3 L", 13.49)) == ["20-40 cm"]
