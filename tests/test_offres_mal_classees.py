"""Offres mal classées (24/12/2026) : règles de data/corrections_varietes.txt tirées des pages relues (saules, figuiers, orangers,
cerisiers, pêchers, pruniers, amandiers, pommiers…), artichauts sortis du cardon, pervenches inversées."""
import contextlib
import csv
import io
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402

ET = "Espèce type"
PLANTES = [("P441", "Saule pleureur", "Salix", "babylonica", "Aurea = x"), ("P505", "Saule pleureur", "Salix", "× sepulcralis", "Tristis = x"),
           ("P943", "Saule blanc", "Salix", "alba", ""), ("P226", "Figuier", "Ficus", "carica", "Marseillaise = x\nFigue de Marseille = x\nDalmatie = x\nSucre = x\nSucrette = x\nBrown Turkey = x"),
           ("P598", "Figuier de Barbarie", "Opuntia", "ficus-indica", ""), ("P303", "Oranger doux", "Citrus", "× sinensis", "Navel = x\nWashington Navel = x\nSanguinelli = x\nSanguinello = x\nNewhall = x"),
           ("P471", "Cerisier", "Prunus", "avium", "Bing = x\nGarden Bing = x\nHedelfingen = x"), ("P387", "Pêcher", "Prunus", "persica", "Amsden June = x ; Synonymes : Amsden\nSurpasse Amsden = x\nMay Flower = x"),
           ("P388", "Prunier", "Prunus", "domestica", "Saint-Julien = x\nStanley = x\nDamassine = x"), ("P610", "Prunier japonais", "Prunus", "salicina", "Golden Japan = x"),
           ("P224", "Amandier", "Prunus", "amygdalus", "Lauranne = x"), ("P470", "Pommier", "Malus", "domestica", "Royale Delbard = x\nDelbardivine = x\nTopaz = x\nRed Topaz = x"),
           ("P658", "Groseillier", "Ribes", "rubrum", "Groseillier blanc = x"), ("P109", "Olivier", "Olea", "europaea", "Cailletier = x\nCayon = x"),
           ("P1120", "Cardon", "Cynara", "cardunculus", ""), ("P1528", "Artichaut", "Cynara", "cardunculus groupe Scolymus", "Violet de Provence = x\nImperial Star = x\nGros Vert de Laon = x"),
           ("P865", "Petite pervenche", "Vinca", "minor", ""), ("P1232", "Grande pervenche", "Vinca", "major", "")]


class OffresMalClassees(unittest.TestCase):
    def ranger(self, *offres, sans=()):
        """[(ID, variété, lien)] -> [(ID, variété) après correction, ou None si l'offre est retirée]"""
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
                w.writerows([i, n, "", "", g, e, v] for i, n, g, e, v in PLANTES if i not in sans)
                w.writerows([f"P{i:03d}", "x", "", "", "Genrex", "especex", ""] for i in range(1, 1600)
                            if f"P{i:03d}" not in {p[0] for p in PLANTES} | set(sans))
            lignes = [[p, "x", v, "Pépinière", "https://" + lien, "10"] + [""] * (len(K.COLONNES) - 6) for p, v, lien in offres]
            corr = K.Analyse(d, offres=[K.COLONNES] + lignes).run()[0]
        res = []
        for r in lignes:
            c = corr.get((r[0], r[3], r[4], r[2], r[15]))
            res.append((r[0], r[2]) if not c else None if c[0] == "SUPPR" else (c[1], c[3]))
        return res

    def verifier(self, *cas):
        for (offre, voulu), obtenu in zip(cas, self.ranger(*[c[0] for c in cas])):
            self.assertEqual(obtenu, voulu, offre)

    def test_saules(self):
        self.verifier((("P441", "Aurea", "ma-pepiniere.fr/fr/produit/saule-pleureur-aurea-salix-babylonica-aurea?variant=1"), ("P505", "Tristis")),
                      (("P441", ET, "www.planfor.fr/achat,saule-pleureur,1032,FR"), ("P505", "Tristis")),
                      (("P943", "Tristis", "www.planfor.fr/achat,saule-pleureur,1032,FR"), None),   # déjà en P505 et P441
                      (("P943", "Tristis", "www.ripaudpepinieres.com/arbres/2280-salix-alba-tristis.html"), ("P505", "Tristis")),
                      (("P943", ET, "www.planfor.fr/achat,saule-blanc,2323,FR"), ("P943", ET)),
                      (("P505", ET, "www.clorofila.ma/produit/salix-babylonica-saule-pleureur/"), None),
                      (("P441", ET, "www.clorofila.ma/produit/salix-babylonica-saule-pleureur/"), ("P441", ET)))

    def test_figuiers_et_figuiers_de_barbarie(self):
        t = "www.truffaut.com/ficus-carica-"
        self.verifier((("P226", "de barbarie", t + "figuier-pot-21cm-hauteur-70-90cm.html"), ("P226", ET)),
                      (("P226", "de barbarie", t + "set-de-2-fruitier-pot-21cm-hauteur-70-90cm.html"), ("P226", ET)),
                      (("P226", "de barbarie", t + "set-de-2-figuier-rustique-pot-9cm-hauteur-25-40cm.html"), ("P226", "Brown Turkey")),
                      (("P598", ET, "x.fr/figuier-de-barbarie-opuntia-ficus-indica"), ("P598", ET)),
                      (("P226", "Marseillaise", "aucoindufruit.fr/pepiniere/figuier/figue-de-marseille"), ("P226", "Figue de Marseille")),
                      (("P226", "Marseille", "www.planfor.fr/achat,figuier-de-marseille,8274,FR"), ("P226", "Marseillaise")),
                      (("P226", "San Pietro", "x.fr/1"), ("P226", "Dalmatie")), (("P226", "Sucrette", "x.fr/2"), ("P226", "Sucrette")))

    def test_orangers(self):
        self.verifier((("P303", "Navel", "x.fr/1"), ("P303", "Navel")), (("P303", "sanguinea", "x.fr/2"), ("P303", ET)),
                      (("P303", "Sanguinello", "x.fr/3"), ("P303", "Sanguinello")), (("P303", "Sanguinelli", "x.fr/4"), ("P303", "Sanguinelli")),
                      (("P303", "sanguine ou sanguinelli", "x.fr/5"), ("P303", "Sanguinelli")),
                      (("P303", "Navel", "www.clorofila.ma/produit/oranger-new-hall-navel/"), ("P303", "Newhall")))

    def test_fruits_a_noyau(self):
        self.verifier((("P471", "Bing", "www.georgesdelbard.com/product/cerisier-garden-bing"), ("P471", "Garden Bing")),
                      (("P471", ET, "www.ripaudpepinieres.com/fruitiers/2046-prunus-avium-geant-d-hedelfingen.html"), ("P471", "Hedelfingen")),
                      (("P471", "D Hedelfinguens", "x.fr/1"), ("P471", "Hedelfingen")),
                      (("P387", "Amsden June", "www.pepiniereauguste.com/produit/pecher-surpass-amsden/"), ("P387", "Surpasse Amsden")),
                      (("P387", "Surpass Amsden", "x.fr/2"), ("P387", "Surpasse Amsden")),
                      (("P387", "Surpasse Amsden", "lafermedemargaux.fr/vente-arbres-fruitiers-bio/peche-surpasse-amsden/"), ("P387", "Amsden June")),
                      (("P387", "Amsden June", "x.fr/11577-pecher-may-flower.html"), ("P387", "May Flower")),
                      (("P388", "Golden Japan", "x.fr/3"), ("P610", "Golden Japan")), (("P388", "Prune Goldenapan", "x.fr/4"), ("P610", "Golden Japan")),
                      (("P388", "Saint-Julien", "arbrefruitiers.com/products/frslbp20250467auto2026092455"), ("P388", "Stanley")),
                      (("P388", "Saint-Julien", "www.pepiniereauguste.com/produit/prunier-damassine/"), ("P388", "Damassine")),
                      (("P388", "Saint-Julien", "www.pepinieres-huchet.com/fruitiers/2165-prunus-saint-julien-.html"), None),
                      (("P224", "Nut Me Avijor", "x.fr/5"), ("P224", "Lauranne")), (("P224", "nain Avijor", "x.fr/6"), ("P224", "Lauranne")),
                      (("P224", ET, "www.ripaudpepinieres.com/fruitiers/2024-prunus-amygdalus-lauranne.html"), ("P224", "Lauranne")))

    def test_autres_fruitiers(self):
        self.verifier((("P470", "Royale Delbard", "www.georgesdelbard.com/product/pommier-divine"), ("P470", "Delbardivine")),
                      (("P470", "Royale Delbard", "www.georgesdelbard.com/product/pommier-royale-delbard"), ("P470", "Royale Delbard")),
                      (("P470", "Topaz", "www.aatreeshop.fr/pommier-red-topaz/a-1"), ("P470", "Red Topaz")),
                      (("P109", "Cailletier", "x.fr/olivier-cayon-olea-europaea/"), ("P109", "Cayon")))

    def test_laissees_de_cote(self):
        """Non retenues : groseilliers mélangés de Jabouin, « Giant » d'Arboriverse, amandiers Ripaud hors demande."""
        for offre in [("P658", "Groseillier blanc", "x.com/autres-plants/#summary-1007"), ("P388", "Saint-Julien", "arbrefruitiers.com/products/frslbp20250465auto2026092453"),
                      ("P224", ET, "www.ripaudpepinieres.com/fruitiers/2022-prunus-amygdalus-ferragnes.html")]:
            self.assertEqual(self.ranger(offre), [offre[:2]])

    ARTICHAUTS = [(("P1120", "Violet De Provence Scolymus", "fr-fr.bakker.com/products/artichaut-violet-de-provence"), ("P1528", "Violet de Provence")),
                  (("P1120", "Violet de Provence", "www.promessedefleurs.com/graines-d-artichauts/artichaud-violet-de-provence.html"), ("P1528", "Violet de Provence")),
                  (("P1120", "Gros Vert De Laon", "www.willemsefrance.fr/products/3-plants-d-artichaut-vert-de-laon"), ("P1528", "Gros Vert de Laon")),
                  (("P1120", "Impérial Star", "x.fr/artichaut-imperial-star"), ("P1528", "Imperial Star")),
                  (("P1120", "Amethyst F1", "x.fr/plant-d-artichaut-amethyst-f1"), ("P1528", "Amethyst F1")),
                  (("P1120", ET, "www.plantes-shopping.fr/article/1720-cynara-scolymus"), ("P1528", ET))]
    CARDONS = [("P1120", ET, "x.fr/cynara-cardunculus-cardon-ou-artichaut-bleu-p-1670.html"), ("P1120", ET, "fr-fr.bakker.com/products/cynara-scolymus-cardy"),
               ("P1120", "Rouge d'Alger", "x.fr/cardon-rouge-d-alger.html"), ("P1120", ET, "x.fr/1719-cynara-cardunculus")]

    def test_artichauts(self):
        self.verifier(*self.ARTICHAUTS, *[(o, o[:2]) for o in self.CARDONS])

    def test_fiche_pas_encore_creee(self):
        """Tant que P1528 n'est pas dans l'export, l'offre reste au cardon (avant : KeyError, tout le lot perdu)."""
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(self.ranger(self.ARTICHAUTS[3][0], sans=("P1528",))[0][0], "P1120")
        self.assertIn("P1528", err.getvalue())

    def test_pervenches(self):
        self.verifier((("P865", "Major", "x.fr/grande-pervenche"), ("P1232", ET)), (("P1232", "minor", "x.fr/petite-pervenche"), ("P865", ET)),
                      (("P865", "major Alba", "x.fr/3"), ("P1232", "Alba")), (("P865", "major Variegata", "x.fr/4"), ("P1232", "Variegata")),
                      (("P1232", "minor Marie", "x.fr/5"), ("P865", "Marie")), (("P1232", "Minor Grüner Teppich", "x.fr/6"), ("P865", "Grüner Teppich")),
                      (("P1232", "minor Gertrude Jekyll", "x.fr/7"), ("P865", "Gertrude Jekyll")), (("P1232", "minor Illumination", "x.fr/8"), ("P865", "Illumination")),
                      (("P1232", "minor Atropurpurea", "x.fr/9"), ("P865", "Atropurpurea")),
                      (("P865", ET, "x.fr/1"), ("P865", ET)), (("P1232", ET, "x.fr/2"), ("P1232", ET)))


if __name__ == "__main__":
    unittest.main()
