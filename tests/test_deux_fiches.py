"""« Même produit dans deux fiches » (26/12/2026) : règles de data/corrections_varietes.txt et « Variété=COUL:couleur »."""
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

FICHES = {"P390": "Williams = x", "P470": "Akane = x", "P853": "Chater's Double = x", "P654": "Huldine = x\nJackmanii = x",
          "P226": "Dauphine = x", "P950": "Walker's Low = x"}


class DeuxFiches(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([i, "x", "", "", "Genrex", "especex", FICHES.get(i, "")] for i in ("P%03d" % n for n in range(1, 1600)))

    def tearDown(self):
        self.d.cleanup()

    def corriger(self, p, variete, lien):
        """(ID, variété, couleur) après correction, None si la ligne est retirée."""
        r = [p, "x", variete, "Pépinière", lien, "10", "EUR", "", "En stock", "", "26/12/2026", "", "Actif"] + [""] * 10
        c = K.Analyse(self.d.name, offres=[K.COLONNES, r]).run()[0].get((p, r[3], lien, variete, ""))
        if not c:
            return p, variete, ""
        return None if c[0] == "SUPPR" else (c[1], c[3], K.Q.couleur_vendue(c[5].split(" ; "))[0])

    def test_pages_pommier_retirees_du_poirier_seulement(self):
        pommier = "https://aucoindufruit.fr/pepiniere/pommier/akane"
        self.assertIsNone(self.corriger("P390", "Espèce type", pommier))
        self.assertEqual(self.corriger("P470", "Akane", pommier)[0], "P470")
        with open(os.path.join(RACINE, "releves", "ACF-2026-12-20-AUTO-L4.tsv"), encoding="utf-8") as f:
            poires = {r[4] for r in csv.reader(f, delimiter="\t") if r[0] == "P390"}
        self.assertGreater(len(poires), 15)
        for lien in poires:
            self.assertIsNotNone(self.corriger("P390", "Williams", lien), lien)

    def test_couleur_des_roses_tremieres(self):
        for couleur in ("Jaune", "Pourpre", "Rose"):
            self.assertEqual(self.corriger("P853", "Chater's Double %s" % couleur.lower(), "https://exemple.fr/a"),
                             ("P853", "Chater's Double", couleur))

    def test_liens_et_rangements(self):
        self.assertEqual(self.corriger("P654", "Jackmanii", "https://exemple.fr/6x-clematis-jackmanii-huldine-blanc")[:2], ("P654", "Huldine"))
        self.assertEqual(self.corriger("P226", "Espèce type", "https://ma-pepiniere.fr/fr/produit/figuier-dauphine?variant=1")[:2], ("P226", "Dauphine"))
        for p, v, cible in [("P841", "Walker’s Low", "P950"), ("P1014", "Bremen", "P872"), ("P1014", "Arizona Apricot", "P872"),
                            ("P840", "Bumblesky", "P1370"), ("P1161", "Pyramidalis", "P1416")]:
            self.assertEqual(self.corriger(p, v, "https://exemple.fr/b")[0], cible, v)

    def test_noms_d_une_autre_fiche_qui_sont_des_varietes(self):
        gunnera = ("P173", "gunnera manicata", "rhubarbe geante")
        ancien, M._NOMS = M._NOMS, [("P1304", "annona squamosa", "pommier cannelle"), gunnera]
        try:
            pommier = Plante("P470", "Pommier", [], [], "Malus", "domestica", [])
            rhubarbe = Plante("P1122", "Rhubarbe", [], [], "Rheum", "× hybridum", [])
            self.assertTrue(M.candidat_nom_commun(pommier, "Pommier Cannelle Blanche scion sur porte-greffe franc"))
            self.assertTrue(M.candidat_nom_commun(rhubarbe, "Rhubarbe Géante ‘Victoria’ Graines"))
            self.assertIsNotNone(M.nom_d_une_autre_fiche(pommier, "Pommier cannelle (Annona squamosa)"))
        finally:
            M._NOMS = ancien

    def test_hors_plante_du_31_12(self):
        for pid, titre, vers in [("P793", "Philodendron selloum", "P680"), ("P793", "Philodendron scandens", "P679"),
                                 ("P793", "Philodendron monstera pertusum", "P626"), ("P793", "Philodendron Xanadu vert", "P029"),
                                 ("P041", "Goyavier fraise (psidum littorale)", "P040"), ("P246", "Pêcher de vigne blanche", "P387"),
                                 ("P634", "Vigne Clinton (raisin framboise)", "P246"), ("P108", "Absinthe (CHIBA)", "P1140"),
                                 ("P1304", "Pommier Cannelle Verte scion sur porte-greffe franc", "P470")]:
            self.assertEqual((M.hors_plante(pid, [titre]) or [None])[0], vers, titre)
        for pid, titre in [("P793", "Philodendron Birkin"), ("P041", "Goyave Psidium guajava limon Psidium littorale"),
                           ("P1304", "Pommier cannelle (Annona squamosa)"), ("P246", "Vigne Chasselas")]:
            self.assertIsNone(M.hors_plante(pid, [titre]), titre)


if __name__ == "__main__":
    unittest.main()
