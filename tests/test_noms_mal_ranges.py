"""Offres mal rangées ou mal nommées dans l'export du 23/12/2026 : corrections de outils/corriger_offres.py et de core/matching.py."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402
from core import matching as M   # noqa: E402
from core.bdd import Plante   # noqa: E402

PLANTES = [("P687", "Maranta", "Maranta", "leuconeura", "Fascinator = x"), ("P689", "Gardénia", "Gardenia", "jasminoides", "Kleim's Hardy = x ; Synonymes : Klein's Hardy\nCrown Jewel = x"),
           ("P759", "Hortensia arborescent", "Hydrangea", "arborescens", "Annabelle = x\nPink Annabelle = x ; Synonymes : Invincibelle, Invincibelle Spirit"),
           ("P778", "Chèvrefeuille du Japon", "Lonicera", "japonica", "Hall's Prolific = x\nHalliana = x"), ("P631", "Tomate", "Solanum", "lycopersicum", ""),
           ("P1116", "Radis", "Raphanus", "raphanistrum subsp. sativus", "Rose d'Hiver de Chine = x")]


class CitronPasLime(unittest.TestCase):
    def test_citrus_limon_n_est_pas_limonia(self):
        """« Citrus limon » (P302) était pris pour une faute de frappe de « Citrus × limonia » (P952, lime Rangpur) : 32 offres en double."""
        rangpur = Plante("P952", "Lime Rangpur", [], [], "Citrus", "× limonia", [])
        for t in ("Citrus limon", "Citronnier Citrus limon 40 cm", "Citrus × limon", "Citrus limon 'Meyer'", "citrus-lemon"):
            self.assertFalse(M.latin_sur_fiche(rangpur, [t]) or M.latin_approche(rangpur, [t]), t)
        self.assertTrue(M.latin_sur_fiche(rangpur, ["Citrus limonia"]))
        self.assertTrue(M.latin_sur_fiche(Plante("P302", "Citronnier", [], ["Citrus limon"], "Citrus", "× limon", []), ["Citrus limon"]))


class Noms(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([i, n, "", "", g, e, v] for i, n, g, e, v in PLANTES)
            w.writerows([f"P{i:03d}", "x", "", "", "Genrex", "especex", ""] for i in range(1, 1600) if f"P{i:03d}" not in {p[0] for p in PLANTES})

    def corriger(self, cas):
        lignes = [[p, "x", v, "Pép", "https://x.test/" + lien, "9,90", "EUR", "Pot", "En stock"] + [""] * 11 for p, v, lien, _ in cas]
        corr = K.Analyse(self.d.name, offres=[K.COLONNES] + lignes).run()[0]
        for r, (p, v, lien, attendu) in zip(lignes, cas):
            c = corr.get((r[0], r[3], r[4], r[2], r[15]))
            self.assertEqual((c[1], c[3]) if c else (p, v), (p, attendu), (v, lien))

    def test_apostrophe(self):
        self.corriger([("P778", "Hall s Prolific", "a", "Hall's Prolific"), ("P778", "hall s prolific", "b", "Hall's Prolific"),
                       ("P778", "Halls prolific", "c", "Hall's Prolific"), ("P778", "Hall", "lonicera-japonica-hall-s-prolific-chevrefeuille", "Hall's Prolific"),
                       ("P778", "Halliana", "lonicera-japonica-halliana", "Halliana"), ("P689", "Kleim s Hardy", "d", "Kleim's Hardy"),
                       ("P689", "kleim s hardy", "e", "Kleim's Hardy"), ("P689", "Crown Jewel - Jasmin du cap", "f", "Crown Jewel")])

    def test_annabelle(self):
        self.corriger([("P759", "Annabelle", "hydrangea-arborescens-pink-annabelle-ou-invincibeller.html", "Pink Annabelle"),
                       ("P759", "Annabelle", "2565-hydrangea-pink-anabelle.html", "Pink Annabelle"), ("P759", "Annabelle", "hortensia-strong-annabelle", "Strong Annabelle"),
                       ("P759", "Annabelle", "2607-hydrangea-arborescens-ruby-annabelle-.html", "Ruby Annabelle"), ("P759", "Annabelle", "22084-sweet-annabelle.html", "Sweet Annabelle"),
                       ("P759", "Annabelle", "22082-golden-annabelle.html", "Golden Annabelle"), ("P759", "Annabelle", "hortensia-annabelle", "Annabelle")])

    def test_maranta(self):
        self.corriger([("P687", "Fascinator Lemon Lime", "maranta-leuconeura-fascinator-lemon-lime-12-cm", "Lemon Lime"),
                       ("P687", "Fascinator", "maranta-leuconeura-fascinator-lemon-lime-en-pot-suspendu", "Lemon Lime"),
                       ("P687", "Fascinator Silverband", "maranta-fascinator-silverband-pet-friendly", "Silver Band"),
                       ("P687", "Fascinator Kerchoveana", "maranta-fascinator-kerchoveana-plante-de-priere", "Kerchoveana"),
                       ("P687", "Fascinator Tricolour", "maranta-fascinator-tricolour-pet-friendly", "Tricolor"),
                       ("P687", "Fascinator Tricolor", "maranta-leuconeura-fascinator-tricolor-dans-elho", "Tricolor"), ("P687", "Fascinator", "maranta-fascinator", "Fascinator")])

    def test_antigaspi(self):
        self.corriger([("P1116", "Rose D Hiver De Chine Nt - Antigaspi", "radis-rose-d-hiver-de-chine-nt", "Rose d'Hiver de Chine"),
                       ("P631", "Carbon Ab - Antigaspi", "tomate-carbon-ab-antigaspi", "Carbon"), ("P631", "Pêche Ab - Antigaspi", "tomate-peche-ab-antigaspi", "Pêche")])


if __name__ == "__main__":
    unittest.main()
