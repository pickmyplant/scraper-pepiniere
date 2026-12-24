"""Vrais noms qui contiennent un mot de forme : gardés entiers (chou « Branchu du Poitou », 23/12/2026)."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402


class NomsEntiers(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([f"P{i:03d}", "x", "", "", "Genrex", "especex", ""] for i in range(1, 1600))
        self.a = K.Analyse(self.d.name, offres=[K.COLONNES])

    def tearDown(self):
        self.d.cleanup()

    def test_nom_garde_entier(self):
        for p, v, nom in [("P557", "Branchu du Poitou", "Branchu du Poitou"), ("P1161", "Gold Cone", "Gold Cone"),
                          ("P1131", "jaune Boule d Or", "Jaune Boule d'Or"), ("P1131", "Boule d’or", "Boule d'Or"),
                          ("P698", "Ronde Ice Ball HF1", "Ice Ball"), ("P698", "Eight & One Ball", "Eight & One Ball"),
                          ("P651", "Mr Bowling Ball", "Mr. Bowling Ball"), ("P1129", "Blanc Fuseau", "Fuseau"),
                          ("P451", "Petit Nuage® 'RS-BW", "Petit Nuage")]:
            r = self.a.decider(p, v)
            self.assertEqual((r[0], r[1], r[2]), (p, nom, []), v)

    def test_premier_mot_dans_un_autre_nom_commun(self):
        """« Song of India » est un autre nom du dracaena : « Song of Jamaica » ne devient plus « Jamaica »."""
        for p, autres, v, nom, formes in [("P1254", "Pléomèle, Song of India", "Song of Jamaica ramifié", "Song of Jamaica", ["Ramifié"]),
                                          ("P648", "Blue holly", "Blue Maid", "Blue Maid", []), ("P1146", "Red maple", "red sunset", "Red Sunset", []),
                                          ("P650", "Butterfly bush", "Butterfly Candy® Little Ruby 'BotEx006", "Little Ruby", [])]:
            self.a.mots[p] |= set(K.norm(autres).split())
            r = self.a.decider(p, v)
            self.assertEqual((r[1], r[2]), (nom, formes), v)

    def test_forme_du_reste_du_titre(self):
        self.assertEqual(self.a.decider("P1161", "Gold Cone demi-tige")[1:3], ("Gold Cone", ["Demi-tige"]))

    def test_les_formes_restent_des_formes(self):
        for p, v, nom, forme in [("P468", "boule", "", "Boule"), ("P557", "ramifié", "", "Ramifié"), ("P044", "Branchu", "", "Ramifié"),
                                 ("P395", "Robusta Bush", "Robusta", "Buisson"), ("P1300", "Belissima rose touffe", "Belissima rose", "Touffe")]:
            r = self.a.decider(p, v)
            self.assertEqual((r[1], r[2]), (nom, [forme]), v)


if __name__ == "__main__":
    unittest.main()
