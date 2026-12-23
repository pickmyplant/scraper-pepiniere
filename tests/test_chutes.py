"""Pannes silencieuses (core/chutes.py) : offres disparues d'un coup dans un relevé « Complet » (Arborescence, 26/11/2026)."""
import csv
import glob
import json
import os
import re
import sys
import tempfile
import types
import unittest
from unittest import mock

import run
from core import chutes
from core.formatting import Offre

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def offre(pid, prix="5,00", lien="https://x.test/u", dispo="En stock"):
    return Offre(pid, "Nom", "", "Pép", lien, prix, "EUR", "", dispo if lien else "", "", "23/12/2026", "", "À vérifier",
                 "" if lien else "Non trouvé", "Genre espece", "")


class Regle(unittest.TestCase):
    def juger(self, avant, apres):
        return chutes.juger({p: (n, "2026-11-24") for p, n in avant.items()}, apres)

    def test_tout_disparu(self):
        c = self.juger({"P1": 4, "P2": 2, "P3": 9, "P4": 0}, {"P1": 0, "P2": 0, "P3": 0, "P4": 0})
        self.assertTrue(c.panne)
        self.assertEqual((c.perdues, c.avant, c.apres, c.date), (["P1", "P2", "P3"], 15, 0, "24/11/2026"))

    def test_moitie_des_plantes_ne_suffit_pas(self):
        self.assertFalse(self.juger({f"P{i}": 1 for i in range(6)}, {f"P{i}": i % 2 for i in range(6)}).panne)

    def test_deux_plantes_ne_suffisent_pas(self):
        self.assertFalse(self.juger({"P1": 2, "P2": 1}, {"P1": 0, "P2": 0}).panne)

    def test_formats_regroupes_simple_baisse(self):
        c = self.juger({"P1": 20, "P2": 20}, {"P1": 5, "P2": 6})
        self.assertEqual((c.panne, c.baisse), (False, True))

    def test_plante_absente_du_releve_precedent(self):
        self.assertFalse(self.juger({}, {"P1": 0, "P2": 0, "P3": 0}).panne)

    def test_offre(self):
        self.assertTrue(chutes.est_offre("u", "", "Rupture"))
        self.assertFalse(chutes.est_offre("u", "", "En stock"))   # prix devenu illisible
        self.assertFalse(chutes.est_offre("", "", ""))

    def test_offre_deplacee_comptee_a_l_origine(self):
        r = {"ID": "P1041", "Notes": "Déplacé depuis P614", "Lien du produit": "u", "Prix": "5", "Disponibilité": "En stock"}
        self.assertEqual(chutes.compter([r]), {"P614": 1})


class Voulues(unittest.TestCase):
    def test_raisons_voulues(self):
        for r in ("Mélange de couleurs ou de variétés (« melange ») : aucun prix relevé", "Groupe de plantes différentes (« Collection 4 Hortensias ») : aucun prix relevé",
                  "Arbre greffé de plusieurs variétés (« Pommier 3 variétés anciennes ») : aucun prix relevé", "Composition ou collection (« X ») : aucun prix relevé",
                  "Autre plante (« X » : zanthoxylum) : non relevé", "Autre espèce sur la fiche « X » (citrus hystrix) : aucun prix relevé",
                  "Écarté de P002 (nom latin faux) : relevé sous P010", "Fiche « Mûre » : le titre nomme la plante P714, pas Rubus idaeus"):
            self.assertTrue(chutes.voulue("https://x.test/a", r), r)

    def test_autres_raisons(self):
        for r in ("Prix introuvable sur la fiche « X »", "Pas de données produit (JSON-LD)", "Aucune offre dans les données produit", "Fiche illisible : x",
                  "Interdit par robots.txt, non lu", "Erreur de lecture : ReadTimeout", "Fiche retirée du site (404)", "Raison jamais vue",
                  "Pas de formats en vente (window.__variants__) sur « Rosier »", "Nom latin Rosa rugosa absent de la fiche « » : aucun prix relevé"):
            self.assertFalse(chutes.voulue("https://x.test/a", r), r)

    def test_titre_sans_le_nom_seulement_s_il_est_bien_lu(self):   # Jarine : pommiers rangés sous Bois-joli et Pommier cannelle
        u, fin = "https://www.pepinieredelajarine.fr/pommier-alfred-jolibois-scion-sur-porte-greffe-franc-p26300.htm", " sans le nom commun de Daphne mezereum : non relevé"
        self.assertTrue(chutes.voulue(u, "Nom « Pommier Alfred Jolibois, Scion sur porte-greffe Franc »" + fin))
        for titre in ("Pépinière de la Jarine", "Accueil", u):   # titre mal lu après un changement du site
            self.assertFalse(chutes.voulue(u, f"Nom « {titre} »" + fin), titre)

    def test_toutes_les_pages(self):
        m, prix = "Mélange de couleurs ou de variétés (« mix »)", "Prix introuvable sur la fiche « X »"
        avant = {"P1": {"https://x.test/a", "https://x.test/b"}}
        for anomalies, attendu in [([("P1", "https://x.test/a/", m), ("P1", "https://x.test/b?variant=2", m)], {"P1"}),
                                   ([("P1", "https://x.test/a", m)], set()),   # b n'a pas été lue
                                   ([("P1", "https://x.test/a", m), ("P1", "https://x.test/b", prix)], set()),
                                   ([("P1", "https://x.test/a", m), ("P1", "https://x.test/b", m), ("P1", "https://x.test/b", prix)], set()),
                                   ([("P2", "https://x.test/a", m), ("P2", "https://x.test/b", m)], set())]:
            self.assertEqual(chutes.ecartees_expres(avant, anomalies), attendu, anomalies)


class VraisReleves(unittest.TestCase):
    def test_arborescence_toutes_les_alertes(self):
        """Tous les relevés automatiques d'Arborescence, dans l'ordre : les 42 alertes sortent, avec la raison que l'adaptateur donnait alors."""
        fichiers = glob.glob(os.path.join(ICI, "releves", "ARB-*-AUTO-L*.tsv"))
        ordre = lambda f: (re.search(r"\d{4}-\d\d-\d\d", f)[0], int(re.search(r"L(\d+)", f)[1]))
        avant, pages, alertes = {}, {}, 0
        for f in sorted((f for f in fichiers if ordre(f)[0] <= "2026-12-22"), key=ordre):
            with open(f, encoding="utf-8", newline="") as fh:
                vues = {}
                apres = chutes.compter(csv.DictReader(fh, delimiter="\t"), vues)
            anomalies = [(p, u, "Pas de formats en vente (window.__variants__) sur « X »") for p in apres for u in pages.get(p, ())]
            c = chutes.juger(avant, apres, chutes.ecartees_expres(pages, anomalies))
            self.assertEqual(c.voulues, [])
            alertes += c.panne
            for p, n in apres.items():
                if not (c.panne and p in c.perdues):   # plante retirée du relevé : l'ancienne référence reste
                    avant[p] = (n, ordre(f)[0])
                    pages[p] = vues.get(p, set())
        self.assertEqual(alertes, 42)

    def test_arborescence_26_novembre(self):
        """Lot 1 du 26/11 : 54 plantes sur 54 vidées, marqué alors comme réussi."""
        dossier = os.path.join(ICI, "releves")
        def lire(i):
            with open(os.path.join(dossier, i + ".tsv"), encoding="utf-8", newline="") as f:
                return chutes.compter(csv.DictReader(f, delimiter="\t"))
        avant = {}
        for n in range(1, 7):
            avant.update({p: (k, "2026-11-24") for p, k in lire(f"ARB-2026-11-24-AUTO-L{n}").items()})
        c = chutes.juger(avant, lire("ARB-2026-11-26-AUTO-L1"))
        self.assertTrue(c.panne)
        self.assertEqual((len(c.perdues), c.plantes_avant, c.apres), (54, 54, 0))


class Relevé(unittest.TestCase):
    """run.py de bout en bout, avec un faux adaptateur, dans un dossier vide."""
    PLANTES = ["P001", "P002", "P003", "P004", "P005"]

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        ancien = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, ancien)
        self.ecrire_plantes()

    def ecrire_plantes(self):
        with open("plantes.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([[p, "Nom", "", "", "Genre", "espece", ""] for p in self.PLANTES])

    def lancer(self, rid, vendues, raisons={}):
        class Adaptateur:
            http = types.SimpleNamespace(nb_requetes=0)

            def releve(self, plante, jour):
                u = "https://x.test/" + plante.id   # une page par plante
                return [offre(plante.id, lien=u) if plante.id in vendues else offre(plante.id, "", "")], \
                    [(u, raisons[plante.id])] if plante.id in raisons else []
        module = types.SimpleNamespace(NOM="Pép", PREFIXE="ZZZ", Adaptateur=Adaptateur)
        argv = ["run.py", "--pepiniere", "arborescence", "--plantes", "plantes.csv", "--releve", rid, "--silencieux"]
        env = {k: v for k, v in os.environ.items() if not k.startswith("GITHUB_")}
        with mock.patch.dict(sys.modules, {"adapters.arborescence": module}), mock.patch.object(sys, "argv", argv), \
                mock.patch.dict(os.environ, env, clear=True), mock.patch.object(run, "journal", lambda s: "journal"):
            run.main()
        fiche = json.load(open(f"releves/{rid}.json", encoding="utf-8"))
        with open(f"releves/{rid}.tsv", encoding="utf-8", newline="") as f:
            ids = [r["ID"] for r in csv.DictReader(f, delimiter="\t")]
        self.assertEqual(fiche["nb_lignes"], len(ids))   # l'import refuse un relevé dont le nombre de lignes diffère
        return fiche, ids

    def test_panne_puis_correction(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES[:4])
        for jour in ("2026-11-26", "2026-12-01"):   # signalée à chaque relevé, pas seulement au premier
            fiche, ids = self.lancer(f"ZZZ-{jour}-AUTO-L1", ["P004"])
            self.assertEqual(fiche["resultat"], "Partiel")
            self.assertIn("Panne probable : 4 offres au relevé du 24/11/2026, 1 aujourd'hui", fiche["erreurs"])
            self.assertEqual((fiche["plantes"], ids), (["P004", "P005"],) * 2)   # P001-P003 gardées dans la Sheet
        fiche, ids = self.lancer("ZZZ-2026-12-23-AUTO-L1", self.PLANTES[:4])
        self.assertEqual((fiche["resultat"], fiche["erreurs"], ids), ("Complet", "", self.PLANTES))

    MELANGE, PRIX = "Collection ou mélange (« X ») : aucun prix relevé", "Prix introuvable sur la fiche « X »"

    def test_toutes_ecartees_expres(self):
        self.lancer("ZZZ-2026-12-20-AUTO-L1", self.PLANTES)
        fiche, ids = self.lancer("ZZZ-2026-12-23-AUTO-L1", ["P005"], {p: self.MELANGE for p in self.PLANTES[:4]})
        self.assertEqual((fiche["resultat"], fiche["erreurs"]), ("Complet", ""))
        self.assertEqual((fiche["plantes"], ids), (self.PLANTES, self.PLANTES))   # lignes « Non trouvé » : l'import retire leurs offres
        self.assertIn("Offres retirées exprès (mélange, groupe ou autre plante) : P001, P002, P003, P004.", fiche["remarques"])

    def test_toutes_en_panne(self):
        self.lancer("ZZZ-2026-12-20-AUTO-L1", self.PLANTES)
        fiche, ids = self.lancer("ZZZ-2026-12-23-AUTO-L1", ["P005"], {p: self.PRIX for p in self.PLANTES[:4]})
        self.assertEqual((fiche["resultat"], ids), ("Partiel", ["P005"]))

    def test_lot_mele(self):
        """8 plantes : 3 mélanges écartés exprès, 3 vraies pannes, 2 vendues. Sans sortir les mélanges du total, 3 pannes sur 8 passeraient inaperçues."""
        self.PLANTES = [f"P00{i}" for i in range(1, 9)]
        self.ecrire_plantes()
        self.lancer("ZZZ-2026-12-20-AUTO-L1", self.PLANTES)
        raisons = {**{p: self.MELANGE for p in ("P001", "P002", "P003")}, **{p: self.PRIX for p in ("P004", "P005")}}   # P006 : page non lue, sans raison
        fiche, ids = self.lancer("ZZZ-2026-12-23-AUTO-L1", ["P007", "P008"], raisons)
        self.assertEqual((fiche["resultat"], ids), ("Partiel", ["P001", "P002", "P003", "P007", "P008"]))
        self.assertIn("3 plantes sur 5 n'ont plus aucune offre, anciennes offres gardées : P004, P005, P006", fiche["erreurs"])

    def test_disparition_acceptee(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES)
        os.makedirs("data")
        with open("data/chutes_acceptees.txt", "w", encoding="utf-8") as f:
            f.write("# commentaire\nAAA 2027-01-01\nZZZ 2026-11-25  # boutique vidée, vu sur le site\n")
        fiche, ids = self.lancer("ZZZ-2026-11-26-AUTO-L1", [])
        self.assertEqual((fiche["resultat"], ids), ("Complet", self.PLANTES))

    def test_essai_non_concerne(self):
        self.lancer("ZZZ-2026-11-24-AUTO-L1", self.PLANTES)
        self.assertEqual(self.lancer("ZZZ-2026-11-26-ESSAI", [])[0]["resultat"], "Complet")


if __name__ == "__main__":
    unittest.main()
