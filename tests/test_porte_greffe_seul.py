"""Porte-greffes vendus seuls (Ma Pépinière) : écartés de l'oranger et du cognassier ; un fruitier greffé dessus reste (propriétaire, 23/12/2026)."""
import unittest

import run
from core import chutes, matching as M
from core.bdd import Plante
from core.formatting import Offre

ORANGER = Plante("P303", "Oranger", [], [], "Citrus", "sinensis", [])
COGNASSIER = Plante("P389", "Cognassier", [], [], "Cydonia", "oblonga", [])
MPE = "https://ma-pepiniere.fr/fr/produit/"


def garde(plante, slug, variete="Espèce type"):
    """(offre gardée ?, anomalies) après le filet de run.py."""
    o = Offre(plante.id, plante.nom_commun, variete, "Ma Pépinière", slug if "//" in slug else MPE + slug, "9,99", "EUR", "Godet", "En stock", "", "23/12/2026", "",
              "À vérifier", "", plante.nom_latin, "")
    offres, anomalies = run.hors_plante(plante, [o])
    return bool(offres[0].lien), anomalies


class PorteGreffeSeul(unittest.TestCase):
    def test_vendu_seul_ecarte(self):
        for p, slug, v in [(ORANGER, "citrange-c35-citrus-sinensis-x-poncirus-trifoliata-c35?variant=94488", "x poncirus trifoliata C35"),
                           (ORANGER, "citrange-carrizo-citrus-sinensis-washington-x-poncirus-trifoliata-carrizo?variant=94482", "Washington"),
                           (ORANGER, "citrange-troyer-citrus-inensis-l-osb-x-poncirus-trifoliata-l?variant=94401", "Espèce type"),
                           (COGNASSIER, "cognassier-ba29-provence-ba29-cydonia-oblonga-provence-ba29?variant=97067", "Provence ba29")]:
            reste, anomalies = garde(p, slug, v)
            self.assertFalse(reste, slug)
            self.assertIn("porte-greffe", anomalies[0][1])
            self.assertTrue(chutes.voulue(*anomalies[0]), anomalies)   # jamais pris pour une panne

    def test_fruitier_greffe_garde(self):
        for p, slug in [(ORANGER, "oranger-navel-citrus-sinensis-navel"), (ORANGER, "oranger-navel-greffe-sur-citrange-carrizo"),
                        (ORANGER, "oranger-valencia-porte-greffe-citrange-c35"), (ORANGER, "citrus-sinensis-tarocco-greffe-sur-citrange-troyer"),
                        (COGNASSIER, "https://www.pepinieredelajarine.fr/cognassier-champion-scion-sur-ba29--p154460.htm"),
                        (COGNASSIER, "cognassier-vranja-greffe-sur-cognassier-ba29")]:
            self.assertTrue(garde(p, slug)[0], slug)

    def test_autres_fiches_non_touchees(self):   # le citronnier épineux a sa fiche ; un poirier sur BA29 est un poirier
        self.assertIsNone(M.hors_plante("P971", ["Citrus trifoliata", MPE + "poncirus-trifoliata"]))
        self.assertIsNone(M.hors_plante("P390", ["Conférence", "https://x.test/poirier-conference-quenouille-sur-porte-greffe-ba29"]))


if __name__ == "__main__":
    unittest.main()
