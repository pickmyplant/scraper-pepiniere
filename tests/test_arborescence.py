"""Arborescence : formats lus dans `const VARIANTS` (site changé vers le 25/11/2026) et, comme avant, dans `window.__variants__` ;
une fiche qui affiche un prix sans formats lisibles est une erreur, plus un « Non trouvé » silencieux."""
import json
import os
import tempfile
import unittest
from unittest import mock

import requests

import config
from adapters import arborescence as A
from core.bdd import Plante
from core.http import Bloque

URL = A.BASE + "/produit/9250/passiflora-edulis-fruit-de-la-passion"
FORMATS = [
    {"id": 40302, "product_id": "9250", "taille": "HT.80-100Cm", "couleur": "", "contenant": "Sachet ou Godet",
     "fm": "Standard", "price": "65.00", "original_price": "65.00", "reduction": 0, "promo": False},
    {"id": 40303, "product_id": "7132", "taille": "HT.100-120Cm", "couleur": "", "contenant": "CT.10L",
     "fm": "Standard", "price": "179.00", "original_price": "199.00", "reduction": 10, "promo": True},
]
PRIX = '<span class="current_price">À partir de <span id="displayPrice">65,00</span> DH</span>'
H1 = '<h1 class="product_title">PASSIFLORA EDULIS (FRUIT DE LA PASSION)</h1>'


def page(script, prix=PRIX):
    return f"<html>{H1}{prix}<script>\n        (function() {{\n            {script}\n            const INITIAL_ID = 1;\n</script></html>"


class FauxHttp:
    def __init__(self, texte):
        self.texte = texte

    def get(self, url):
        return self


    @property
    def text(self):
        return self.texte


def releve(texte):
    ad = A.Adaptateur.__new__(A.Adaptateur)
    ad.http, ad.entrees, ad.url_par_id = FauxHttp(texte), [[URL, "PASSIFLORA EDULIS (FRUIT DE LA PASSION)"]], {"9250": URL}
    plante = Plante("P001", "Grenadille", ["Fruit de la passion"], [], "Passiflora", "edulis", [])
    return ad.releve(plante, "23/12/2026")


class Formats(unittest.TestCase):
    def verifier(self, script):
        offres, _ = releve(page(script))
        self.assertEqual([(o.prix, o.contenant, o.hauteur_forme, o.devise) for o in offres],
                         [("65,00", "Godet", "80-100 cm", "MAD"), ("179,00", "Pot 10 L", "100-120 cm", "MAD")])
        self.assertIn("Prix barré avant promotion : 199,00", offres[1].notes)

    def test_page_actuelle(self):
        self.verifier(f"const VARIANTS = {json.dumps(FORMATS)};")

    def test_ancienne_page(self):
        self.verifier(f"window.__variants__ = {json.dumps(FORMATS)};")

    def test_variable_renommee_a_nouveau(self):
        with self.assertRaises(A.FicheIllisible):
            releve(page(f"const FORMATS_FICHE = {json.dumps(FORMATS)};"))

    def test_formats_abimes(self):
        with self.assertRaises(A.FicheIllisible):
            releve(page('const VARIANTS = [{"id": 1,];'))

    def test_aucun_format_en_vente(self):
        for texte in (page("const VARIANTS = [];"), page("", prix="")):
            offres, anomalies = releve(texte)
            self.assertEqual([o.notes for o in offres], ["Non trouvé"])
            self.assertIn("Pas de formats en vente", anomalies[0][1])

    def test_page_courte(self):
        """200 avec une page courte ou coupée : relue une fois, puis plante en erreur ; jamais « sans format »."""
        bonne = page(f"const VARIANTS = {json.dumps(FORMATS)};")
        class Http:
            def __init__(self, *textes):
                self.textes, self.lues = list(textes), 0
            def get(self, url):
                self.lues += 1
                return FauxHttp(self.textes.pop(0))
        plante = Plante("P001", "Grenadille", [], [], "Passiflora", "edulis", [])
        for courte in ("<html><head><title>Arborescence</title></head><body></body></html>", f"<html>{H1}", ""):
            for textes, erreur in (((courte, bonne), False), ((courte, courte), True)):
                ad = A.Adaptateur.__new__(A.Adaptateur)
                ad.http, ad.entrees, ad.url_par_id = Http(*textes), [[URL, "PASSIFLORA EDULIS"]], {}
                if erreur:
                    self.assertRaises(A.FicheIllisible, ad.releve, plante, "23/12/2026")
                else:
                    self.assertEqual(len(ad.releve(plante, "23/12/2026")[0]), 2)
                self.assertEqual(ad.http.lues, 2)

    def test_sitemap_vide_ou_coupe(self):
        """Ni lu ni gardé en cache : le lot est à reprendre plus tard."""
        bon = f"<urlset><url><loc>{URL}</loc><image:title>PASSIFLORA EDULIS</image:title></url></urlset>"
        with tempfile.TemporaryDirectory() as d, mock.patch.object(config, "DOSSIER_CACHE", d):
            ad = A.Adaptateur.__new__(A.Adaptateur)
            ad.entrees, ad.url_par_id = None, {}
            for xml in ("", "<urlset></urlset>", bon[:-9]):
                ad.http = FauxHttp(xml)
                with self.assertRaises(Bloque) as e:
                    ad._sitemap()
                self.assertTrue(e.exception.temporaire)
                self.assertEqual(os.listdir(d), [])
            ad.http = FauxHttp(bon)
            self.assertEqual(ad._sitemap(), [[URL, "PASSIFLORA EDULIS"]])

    def test_page_sans_reponse(self):
        """Délai dépassé : plante en erreur (anciennes offres gardées), sauf si une autre page donne déjà ces formats."""
        class Http(FauxHttp):
            def get(self, url):
                if "/7132/" in url:
                    raise requests.ReadTimeout()
                return self
        autre = A.BASE + "/produit/7132/passiflora-edulis"
        for formats, erreur in ((FORMATS, False), (FORMATS[:1], True)):
            ad = A.Adaptateur.__new__(A.Adaptateur)
            ad.http = Http(page(f"const VARIANTS = {json.dumps(formats)};"))
            ad.entrees, ad.url_par_id = [[autre, "PASSIFLORA EDULIS"], [URL, "PASSIFLORA EDULIS"]], {}
            plante = Plante("P001", "Grenadille", [], [], "Passiflora", "edulis", [])
            if erreur:
                self.assertRaises(requests.ReadTimeout, ad.releve, plante, "23/12/2026")
            else:
                self.assertEqual(len(ad.releve(plante, "23/12/2026")[0]), 2)


if __name__ == "__main__":
    unittest.main()


class Presentation(unittest.TestCase):
    """La page réunit plusieurs références sous un titre : leur présentation vient du sitemap ou de l'adresse (29/12/2026)."""

    def test_port_libre_et_bonsai(self):
        lien = "https://www.arborescence.ma/produit/2/citrus-aurantium-bigaradier-port-libre"
        self.assertEqual(A.presentation("CITRUS AURANTIUM (BIGARADIER) (PORT LIBRE)", lien), "Port libre")
        self.assertEqual(A.presentation("PACHIRA AQUATICA", "https://x/produit/3/pachira-aquatica-bonsai"), "Bonsaï")
        self.assertEqual(A.presentation("CITRUS AURANTIUM (BIGARADIER)", "https://x/produit/1/citrus-aurantium-bigaradier"), "")
        self.assertEqual(A.presentation("PHORMIUM TENAX (CHANVRE DE NOUVELLE ZELANDE)", "https://x/produit/4/phormium"), "")
