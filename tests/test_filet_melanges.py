"""Filet de run.py : mélanges retirés de tous les relevés ; plante sans autre offre = « Non trouvé » (22/12/2026)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import run
from core.bdd import Plante
from core.formatting import Offre

P = Plante(id="P853", nom_commun="Rose trémière", autres_noms=[], synonymes_latins=[], genre="Alcea", espece="rosea", varietes=[])


def offre(lien, variete="Espèce type", notes="", contenant="Pot 9 cm"):
    return Offre(P.id, P.nom_commun, variete, "Pépinière X", "https://x.fr/" + lien, "3,90", "EUR", contenant, "En stock", "",
                 "22/12/2026", "", "À vérifier", notes, "Alcea rosea", "", quantite="50 graines")


class Filet(unittest.TestCase):
    def test_melange_retire(self):
        garde, anomalies = run.hors_plante(P, [offre("rose-tremiere-halo-mixed.html"), offre("rose-tremiere-halo-rouge.html")])
        self.assertEqual([o.lien for o in garde], ["https://x.fr/rose-tremiere-halo-rouge.html"])
        self.assertIn("Mélange", anomalies[0][1])

    def test_plus_aucune_offre(self):
        garde, _ = run.hors_plante(P, [offre("a", notes="Lot/mélange de la même espèce (« Roses trémières en mélange »)")])
        self.assertEqual(len(garde), 1)
        ligne = garde[0].ligne()
        self.assertEqual((ligne[0], ligne[3], ligne[4], ligne[5], ligne[8], ligne[13], ligne[18]),
                         ("P853", "Pépinière X", "", "", "", "Non trouvé", ""))

    def test_non_trouve_inchange(self):
        o = offre("x"); o.lien, o.notes, o.prix = "", "Non trouvé", ""
        self.assertEqual(run.hors_plante(P, [o]), ([o], []))
        self.assertEqual(run.hors_plante(P, []), ([], []))

    def test_variete_melange_seule(self):   # kit ou nom de gamme noté « Mélange » par un adaptateur
        o = offre("nepeta-kit-cat", variete="Mélange", notes="Vendu sous : Mélange")
        self.assertEqual(run.hors_plante(P, [o])[0], [o])

    def test_adresse_ancienne(self):   # l'adaptateur a lu le vrai titre
        o = offre("graines-cosmos-capriola-mix")
        self.assertEqual(run.hors_plante(P, [o], adresse=False)[0], [o])
        self.assertNotEqual(run.hors_plante(P, [o])[0], [o])

    def test_varie_au_singulier(self):
        self.assertEqual(run.melange_ecarte(offre("4-tige-", notes="Vendu sous : VARIE")), "varie")   # plante à fleurs
        o = offre("pittosporum-tenuifolium-varie")
        o.plante, o.nom_latin = "Pittospore à petites feuilles", "Pittosporum tenuifolium"
        self.assertIsNone(run.melange_ecarte(o))
        self.assertEqual(run.melange_ecarte(offre("cosmos-sensation-varie-ab", contenant="Sachet de graines")), "varie")


if __name__ == "__main__":
    unittest.main()
