"""Alertes « variété notée par une couleur ou une forme » (29/12/2026) : mentions et couleurs jamais décidées, et vrais noms
qui ne doivent pas être effacés."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402

PLANTES = [  # ID, nom commun, genre, espèce, variétés
    ("P035", "Hibiscus de Chine", "Hibiscus", "rosa-sinensis", ""),
    ("P216", "Anthurium", "Anthurium", "andraeanum", ""),
    ("P564", "Muguet", "Convallaria", "majalis", ""),
    ("P606", "Griottier", "Prunus", "cerasus", ""),
    ("P670", "Pachira", "Pachira", "aquatica", ""),
    ("P742", "Fusain de Fortune", "Euonymus", "fortunei", ""),
    ("P084", "Laurier-rose", "Nerium", "oleander", ""),
    ("P629", "Poinsettia", "Euphorbia", "pulcherrima", ""),
    ("P761", "Rhododendron hybride", "Rhododendron", "Hybrides horticoles", ""),
    ("P755", "Caryoptéris de Clandon", "Caryopteris", "× clandonensis", "Grand Bleu = fleurs bleues"),
    ("P814", "Échévéria elegans", "Echeveria", "elegans", "Rose = rosette rose"),
    ("P853", "Rose trémière", "Alcea", "rosea", ""),
    ("P1251", "Campanule à grosses fleurs", "Campanula", "medium", ""),
]


class AlertesCouleur(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f)
                w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
                w.writerows([i, n, "", "", g, e, v] for i, n, g, e, v in PLANTES)
            cls.a = K.Analyse(d, offres=[["ID"]])

    def decision(self, pid, nom):
        """(variété, formes, note)"""
        p, v, formes, _, _, raison = self.a.decider(pid, nom)
        self.assertEqual(p, pid)
        return v, formes, raison

    def test_couleurs_jamais_decidees(self):
        for pid, nom, couleur in [("P814", "Rose", "Rose"), ("P853", "Double Rouge", "Rouge, fleurs doubles"),
                                  ("P216", "Andreanum Rouge", "Rouge"), ("P216", "andreanum blanc", "Blanc")]:
            with self.subTest(nom=nom):
                v, _, raison = self.decision(pid, nom)
                self.assertEqual((v, raison), ("", "Couleur : " + couleur))

    def test_mentions_et_formes(self):
        for pid, nom in [("P035", "Double Fleur"), ("P1251", "à grosses fleurs doubles"), ("P1251", "Doubles"),
                         ("P742", "À Petites Feuilles"), ("P670", "M")]:
            with self.subTest(nom=nom):
                self.assertEqual(self.decision(pid, nom)[0], "")
        self.assertEqual(self.decision("P606", "Pleureur")[:2], ("", ["Pleureur"]))

    def test_latin_garde_sa_couleur(self):
        for pid in ("P084", "P629"):
            self.assertEqual(self.decision(pid, "lutea")[::2], ("", "Couleur : Jaune"))

    def test_rhododendron_rouge_de_jardinerie(self):
        r = ["P761", "", "Rouge", "Jardinerie.fr", "https://jardinerie.fr/p/rhododendron-rouge"]
        self.assertEqual(self.a.decision_lien(r + [""] * 18)[1::4], ("", "Couleur : Rouge"))
        self.assertEqual(self.decision("P761", "Rouge")[0], "Rouge")   # ailleurs : 'Rouge', accepté par la RHS

    def test_vrais_noms_gardes(self):
        self.assertEqual(self.decision("P755", "Grand Bleu")[0], "Grand Bleu")
        self.assertEqual(self.decision("P564", "Bordeaux")[0], "Bordeaux")


if __name__ == "__main__":
    unittest.main()
