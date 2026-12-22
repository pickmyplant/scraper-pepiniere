"""Rangements entre fiches validés par le propriétaire (22/12/2026) : règles « >!Pxxx:Nom » de data/corrections_varietes.txt."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402

PLANTES = [("P408", "Lierre", "Hedera", "helix", ""), ("P1038", "Lierre d'Irlande", "Hedera", "hibernica", ""),
           ("P1081", "Thym précoce", "Thymus", "praecox", ""), ("P1080", "Thym groupe Coccineus", "Thymus", "groupe Coccineus", "Coccineus = x"),
           ("P840", "Sauge des bois", "Salvia", "nemorosa", "Caradonna = x"), ("P1370", "Sauge des bois", "Salvia", "× sylvestris", ""),
           ("P063", "Agapanthe", "Agapanthus", "praecox", "Queen Mum = x\nNorthern Star = x"), ("P583", "Agapanthe hybride", "Agapanthus", "Hybrides", "Queen Mum = x\nNorthern Star = x"),
           ("P441", "Saule pleureur", "Salix", "babylonica", ""), ("P505", "Saule pleureur", "Salix", "× sepulcralis", "Tristis = x"),
           ("P570", "Aster", "Symphyotrichum", "dumosum", "Lady in Blue = x"), ("P858", "Aster", "Symphyotrichum", "novi-belgii", "Lady in Blue = x"),
           ("P302", "Citronnier", "Citrus", "× limon", ""), ("P723", "Bergamotier", "Citrus", "bergamia", "")]


class Rangements(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([i, n, "", "", g, e, v] for i, n, g, e, v in PLANTES)
            # toutes les autres fiches citées par les règles « >Pxxx »
            w.writerows([f"P{i:03d}", "x", "", "", "Genrex", "especex", ""] for i in range(1, 1600)
                        if f"P{i:03d}" not in {p[0] for p in PLANTES})
        self.a = K.Analyse(self.d.name, offres=[K.COLONNES])

    def tearDown(self):
        self.d.cleanup()

    def test_deplacements(self):
        for p, v, cible, nom in [("P408", "Hibernica", "P1038", ""), ("P1081", "Coccineus", "P1080", "Coccineus"),
                                 ("P1081", "Purple Beauty", "P1080", "Purple Beauty"), ("P840", "Mainacht", "P1370", "Mainacht"),
                                 ("P840", "Mainacht Violette", "P1370", "Mainacht"), ("P063", "Northern Star", "P583", "Northern Star"),
                                 ("P063", "Queen Mum", "P583", "Queen Mum"), ("P441", "Salix alba tristis", "P505", "Tristis"),
                                 ("P570", "Lady in Blue", "P858", "Lady in Blue")]:
            self.assertEqual(self.a.decider(p, v)[:2], (cible, nom), (p, v))

    def test_seulement_depuis_la_plante_visee(self):
        """Le même nom vendu dans toute autre fiche n'est déplacé par aucune de ces règles."""
        departs = {"Hibernica": "P408", "Coccineus": "P1081", "Purple Beauty": "P1081", "Mainacht": "P840", "Northern Star": "P063",
                   "Queen Mum": "P063", "Alba Tristis": "P441", "Lady in Blue": "P570"}
        for v, depart in departs.items():
            for p in self.a.plantes:
                if p != depart:
                    self.assertIsNone(self.a.rangement(p, v), (p, v))

    def test_les_autres_noms_ne_bougent_pas(self):
        for p, v in [("P840", "Caradonna"), ("P1081", "Red Carpet"), ("P408", "Goldheart"), ("P063", "Blue Triumphator"), ("P441", "Tortuosa"), ("P570", "Blue Lagoon")]:
            self.assertEqual(self.a.decider(p, v)[0], p, (p, v))

    def test_bergamotiers(self):
        o = lambda p, lien: [p, "x", "Espèce type", "Pép", lien, "10", "EUR", "Pot", "En stock"] + [""] * 11
        lignes = [o("P302", "https://x.test/bergamote"), o("P723", "https://x.test/bergamote"), o("P302", "https://x.test/citronnier")]
        a = K.Analyse(self.d.name, offres=[K.COLONNES] + lignes)
        corr = a.run()[0]
        self.assertEqual([corr.get((r[0], r[3], r[4], r[2], r[15]), [""])[0] for r in lignes], ["SUPPR", "", ""])


if __name__ == "__main__":
    unittest.main()
