"""Même offre affichée à deux prix sur une page : seule la moins chère est gardée (core/doublons_prix.py, décision du 26/12/2026)."""
import csv
import json
import os
import sys
import tempfile
import types
import unittest
from dataclasses import replace
from unittest import mock

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

import run
from core.bdd import Plante
from core.doublons_prix import garder_moins_chere, raison
from core.formatting import Offre
from tests.test_doublons_prix_a import pascal

BASE = Offre("P001", "Nom", "Fanal", "Pép", "https://x.test/a", "7,50", "EUR", "Pot 9 cm", "En stock", "", "26/12/2026", "",
             "À vérifier", "", "Genre espece", "20-30 cm")


def offre(prix, **champs):
    return replace(BASE, prix=prix, **champs)


def gardes(*offres):
    return [o.prix for o in garder_moins_chere(list(offres))[0]]


class Regle(unittest.TestCase):
    def test_moins_chere_gardee(self):
        garde, retirees = garder_moins_chere([offre("9,50"), offre("7,50"), offre("1 199,00"), offre("10,00")])
        self.assertEqual([o.prix for o in garde], ["7,50"])
        self.assertEqual([(x.prix, g.prix) for x, g in retirees], [("9,50", "7,50"), ("1 199,00", "7,50"), ("10,00", "7,50")])

    def test_ordre_et_autres_offres_inchanges(self):
        a, b, c = offre("30,00", contenant="Pot 3 L"), offre("9,50"), offre("7,50")
        self.assertEqual(garder_moins_chere([a, b, c])[0], [a, c])

    def test_notes_sur_le_prix_ou_la_reference_ignorees(self):
        self.assertEqual(gardes(offre("7,50", notes="aussi vendu par lots ; Réf. 028401"),
                                offre("6,50", notes="aussi vendu par lots ; Promotion (prix barré 8,00 €) ; Réf. 024322")), ["6,50"])
        self.assertEqual(gardes(offre("4,90", notes="Prix dégressifs : 3,90 € l'unité dès 3 ; Réf. 9615 ; Vendu sous : en plants"),
                                offre("3,90", notes="Prix dégressifs : 2,90 € l'unité dès 3 ; Réf. 3609021 ; Vendu sous : en plants")), ["3,90"])
        self.assertEqual(gardes(offre("9,50", notes="autres formats disponibles"), offre("7,50")), ["7,50"])

    def test_autre_note_garde_les_deux(self):
        for note in ("Label Rouge", "Prix sans cache-pot", "Âge 3 ans", "Forme : Tige", "lot de 3", "Format non reconnu : « XXL »"):
            self.assertEqual(gardes(offre("9,50", notes=note), offre("7,50")), ["9,50", "7,50"], note)

    def test_un_seul_champ_different_garde_les_deux(self):
        for champ, v in {"id": "P002", "plante": "Autre", "variete": "Alba", "pepiniere": "Pép - Vendeur", "devise": "MAD", "contenant": "Pot 2 L",
                         "frais_port": "6,90", "lien_affilie": "https://y.test", "nom_latin": "Genre alba", "hauteur_forme": "30-40 cm",
                         "lot": "3 ; 20,00", "expedie_de": "Angers (49)", "quantite": "10 g", "type_produit": "Graines",
                         "circonference": "12-14 cm", "age": "2 ans", "couleur": "Blanc"}.items():
            self.assertEqual(gardes(offre("9,50", **{champ: v}), offre("7,50")), ["9,50", "7,50"], champ)

    def test_pages_differentes(self):
        for lien in ("https://x.test/b", "https://x.test/a?variant=2", "https://x.test/a#summary-2"):
            self.assertEqual(gardes(offre("9,50", lien=lien), offre("7,50")), ["9,50", "7,50"], lien)
        self.assertEqual(gardes(offre("9,50", lien=""), offre("7,50", lien="")), ["9,50", "7,50"])

    def test_rupture(self):
        r = {"disponibilite": "Rupture"}
        self.assertEqual(gardes(offre("5,00", **r), offre("7,50")), ["7,50"])          # la disponible, même plus chère
        self.assertEqual(gardes(offre("7,50"), offre("7,50", **r)), ["7,50"])
        self.assertEqual(gardes(offre("5,00", **r), offre("9,50"), offre("7,50")), ["7,50"])
        self.assertEqual(gardes(offre("9,50", **r), offre("7,50", **r)), ["7,50"])

    def test_prix_vide_ou_nul(self):
        for p in ("", "0", "0,00", "sur devis"):
            self.assertEqual(gardes(offre(p), offre("7,50")), [p, "7,50"], p)
            self.assertEqual(gardes(offre(p), offre("7,50"), offre("9,50")), [p, "7,50"], p)
            self.assertEqual(gardes(offre(p), offre("7,50", disponibilite="Rupture")), [p, "7,50"], p)

    def test_prix_egaux_laisses(self):
        self.assertEqual(gardes(offre("7,50"), offre("7,50"), offre("9,50")), ["7,50", "7,50"])

    def test_texte_du_journal(self):
        self.assertEqual(raison(offre("7,50", notes="Réf. 028401"), offre("6,50", notes="x ; Réf. 024322")),
                         "Même offre à deux prix (« Fanal, Pot 9 cm, 20-30 cm ») : 7,50 EUR (Réf. 028401) retirée, 6,50 EUR (Réf. 024322) gardée")


class VraiesPages(unittest.TestCase):
    def test_pascal(self):
        """Griottier 'Montmorency' : 4 libellés écrits deux fois ; les 17 autres formats (tronc, âge, forme) restent."""
        o = pascal("jdp_montmorency.html", Plante("P999", "Griottier", [], [], "Prunus", "cerasus", []))
        garde, retirees = garder_moins_chere(o)
        self.assertEqual((len(o), len(garde)), (21, 17))
        self.assertEqual(sorted((x.prix, g.prix) for x, g in retirees),
                         [("115,50", "98,21"), ("143,50", "135,45"), ("66,50", "66,15"), ("87,50", "74,55")])

    def test_pascal_rien_a_retirer(self):
        o = pascal("jdp_leyland.html", Plante("P999", "Cyprès de Leyland", [], [], "Cupressocyparis", "leylandii", []))
        self.assertEqual(garder_moins_chere(o), (o, []))


class Releve(unittest.TestCase):
    """run.py de bout en bout, avec un faux adaptateur, dans un dossier vide."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        ancien = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, ancien)
        with open("plantes.csv", "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows([["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"],
                                     ["P001", "Nom", "", "", "Genre", "espece", ""]])

    def lancer(self, rid, offres):
        class Adaptateur:
            http = types.SimpleNamespace(nb_requetes=0)

            def releve(self, plante, jour):
                return [replace(o) for o in offres], []
        module = types.SimpleNamespace(NOM="Pép", PREFIXE="ZZZ", Adaptateur=Adaptateur)
        argv = ["run.py", "--pepiniere", "arborescence", "--plantes", "plantes.csv", "--releve", rid, "--silencieux"]
        with mock.patch.dict(sys.modules, {"adapters.arborescence": module}), mock.patch.object(sys, "argv", argv), \
                mock.patch.object(run, "journal", lambda s: "journal"), self.assertLogs("scraper", "WARNING") as log:
            run.main()
        with open(f"releves/{rid}.json", encoding="utf-8") as f:
            fiche = json.load(f)
        with open(f"releves/{rid}.tsv", encoding="utf-8", newline="") as f:
            lignes = list(csv.DictReader(f, delimiter="\t"))
        with open(f"releves/{rid}_anomalies.tsv", encoding="utf-8") as f:
            return fiche, lignes, f.read(), "\n".join(log.output)

    def test_journal_fiche_et_anomalies(self):
        fiche, lignes, anomalies, log = self.lancer("ZZZ-2026-12-26-AUTO-L1", [offre("9,50"), offre("7,50"), offre("20,00", contenant="Pot 3 L")])
        self.assertEqual([l["Prix"] for l in lignes], ["7,50", "20,00"])
        self.assertEqual((fiche["nb_lignes"], fiche["resultat"]), (2, "Complet"))
        self.assertIn("1 offre(s) au même libellé retirée(s)", fiche["remarques"])
        for texte in (anomalies, log):
            self.assertIn("9,50 EUR retirée, 7,50 EUR gardée", texte)
        self.assertIn("1 offre(s) retirée(s) : même libellé", log)

    def test_baisse_relue_ne_reprend_pas_le_prix_retire(self):
        """Érable 'Seiryu' (199,50 et 402,50 €) : la page relue pour une forte baisse donne aussi les deux prix, le moins cher reste."""
        self.lancer("ZZZ-2026-12-01-AUTO-L1", [offre("402,50"), offre("450,00")])
        _, lignes, _, _ = self.lancer("ZZZ-2026-12-26-AUTO-L1", [offre("199,50"), offre("402,50")])
        self.assertEqual([l["Prix"] for l in lignes], ["199,50"])
        self.assertIn("page relue, prix confirmé", lignes[0]["Notes"])


if __name__ == "__main__":
    unittest.main()
