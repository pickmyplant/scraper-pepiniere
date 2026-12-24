"""Recherches par variété limitées (core/recherches.py) et leur emploi par Planfor (403 du 23/12/2026)."""
import csv
import os
import tempfile
import unittest

import config
from adapters import planfor as P
from core.bdd import Plante, Variete
from core.recherches import Varietes

COL = ["ID", "Variété", "Lien du produit", "Notes"]


def plante(*noms, pid="P882"):
    return Plante(pid, "Panic érigé", ["Panic"], [], "Panicum", "virgatum", [Variete(n, list(s)) for n, *s in noms])


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)

    def releve(self, nom, *lignes):
        with open(os.path.join(self.d.name, nom + ".tsv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow(COL)
            w.writerows([p, v, "https://x.test/" + "a" * 400, n] for p, v, n in lignes)

    def choix(self, p, **k):
        return Varietes("PLF", self.d.name, **k).a_chercher(p, P._variete_utile)


class Choix(Base):
    def test_deja_vendues_puis_trois_plus_vendues_ailleurs(self):
        self.releve("PLF-2026-11-01-AUTO-L1", ("P882", "Zeta", ""), ("P882", "Nom du vendeur", ""))   # ancien relevé : compte toujours
        self.releve("PLF-2026-12-20-AUTO-L1", ("P882", "Thêta", "Vendu sous : Thetta"), ("P999", "Ailleurs", ""))
        self.releve("AAA-2026-12-20-AUTO-L1", ("P882", "Delta", ""), ("P882", "Gamma", ""))
        self.releve("BBB-2026-12-20-AUTO-L1", ("P882", "Delta", ""), ("P882", "Gamma", ""), ("P882", "Bêta", ""))
        self.releve("CCC-2026-12-20-AUTO-L1", ("P882", "Delta", ""))
        noms, sautees, vendue = self.choix(plante(["Alpha"], ["Bêta"], ["Gamma"], ["Delta"], ["Epsilon"], ["Zeta"], ["Thêta"], ["Alba"], ["Espèce type"]))
        self.assertEqual(noms[:2], ["Zeta", "Thêta"])
        self.assertEqual(set(noms[2:4]), {"Nom du vendeur", "Thetta"})
        self.assertEqual(noms[4:], ["Delta", "Gamma", "Bêta"])
        self.assertEqual((sautees, vendue), (2, True))   # Alpha, Epsilon ; Alba est trop général

    def test_synonyme_et_offre_deplacee(self):
        self.releve("PLF-2026-12-20-AUTO-L1", ("P1", "Ancien Nom", "Déplacé depuis P882"))
        noms, sautees, vendue = self.choix(plante(["Alpha"], ["Nouveau", "Ancien Nom"]), limite=0)
        self.assertEqual((noms[0], sautees, vendue), ("Nouveau", 1, True))

    def test_essais_ignores(self):
        self.releve("PLF-2026-12-20-ESSAI", ("P882", "Alpha", ""))
        self.assertFalse(self.choix(plante(["Alpha"]))[2])


class Planfor(Base):
    def lancer(self, p, trouvees=()):
        """Planfor sans réseau : le moteur ne répond qu'aux noms de trouvees. Rend (offres, anomalies, noms cherchés)."""
        a, cherches = P.Adaptateur.__new__(P.Adaptateur), []
        a.pages, a.incompletes, a.varietes = {}, {}, Varietes("PLF", self.d.name)
        a._chercher = lambda t: cherches.append(t) or (["https://x.test/" + t] if t in trouvees else [])
        a._page = lambda url: url
        a._analyser = lambda pl, url, page, jour: ([P.Offre(pl.id, "x", "v", "Planfor", url, "5", "EUR", "", "En stock", "", jour, "", "", "", "", "")], [])
        o, an = a.releve(p, "24/12/2026")
        return o, an, cherches[3:]   # après le nom latin, le genre et les noms communs

    def noms(self, n):
        return plante(*[["Variété %02d" % i] for i in range(n)])

    def test_variete_jamais_cherchee_pas_non_trouve(self):
        o, an, cherches = self.lancer(self.noms(40))
        self.assertEqual((o, len(cherches)), ([], 4 if "Panic" in cherches else 3))
        self.assertIn("37 variété(s) non cherchée(s)", an[-1][1])

    def test_tout_cherche_non_trouve(self):
        self.assertEqual(self.lancer(self.noms(3))[0][0].notes, "Non trouvé")

    def test_variete_connue_toujours_cherchee(self):
        self.releve("PLF-2026-12-20-AUTO-L1", *[("P882", "Variété %02d" % i, "") for i in range(20, 30)])
        o, _, cherches = self.lancer(self.noms(40), {"Variété 29"})
        self.assertEqual([x.lien for x in o], ["https://x.test/Variété 29"])
        self.assertTrue({"Variété %02d" % i for i in range(20, 30)} <= set(cherches))
        self.assertEqual(self.lancer(self.noms(40))[0][0].notes, "Non trouvé")   # déjà vendues, toutes cherchées, disparues : l'import retire les offres

    def test_delai(self):
        self.assertGreaterEqual(config.DELAIS_PAR_SITE["planfor"][0], 3.0)


if __name__ == "__main__":
    unittest.main()
