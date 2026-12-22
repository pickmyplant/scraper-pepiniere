"""Circonférence du tronc et Âge (colonnes U et V d'Offres, 22/12/2026) : vraies notes des adaptateurs."""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)

from core import baisses
from core.formatting import COLONNES, Offre, age_de, circonference_de
from core.lots import regrouper_lots


def offre(notes, prix="100,00", hauteur="200-250 cm", lien="https://x.fr/olivier"):
    return Offre("P109", "Olivier", "Espèce type", "Essai", lien, prix, "EUR", "Pot 50 L", "En stock", "", "22/12/2026",
                 "", "À vérifier", notes, "Olea europaea", hauteur)


def lignes(*offres):
    return [[str(v) for v in o.ligne()] for o in offres]


class Lecture(unittest.TestCase):
    def test_circonference(self):
        for notes, h, attendu in [
                ("Circonférence du tronc 12/14 cm ; Couleur : rose", "", "12-14 cm"), ("Circonférence du tronc 6-8 cm", "", "6-8 cm"),
                ("Circonférence : 5 cm", "50 cm", "5 cm"), ("Circonférence : 1 m", "", "1 m"),
                ("", "Haute-tige, circonférence 12-14 cm, tronc 180 cm, 400-450 cm", "12-14 cm")]:
            self.assertEqual(circonference_de(notes, h), attendu)

    def test_pas_une_circonference(self):
        for notes, h in [("Circonférence du tronc ---", ""), ("tronc 1m à 1m50", ""), ("Hauteur du tronc 150 cm", ""),
                         ("Diamètre de la tête 20-25 cm", ""), ("", "Tige, tronc 90-110 cm"), ("Circonférence de la tête 60 cm", ""),
                         ("Format non reconnu : « Tronc de 100/110cm- Total 200/225cm »", ""), ("Circonférence du tronc 12/14", "")]:
            self.assertEqual(circonference_de(notes, h), "", notes + h)

    def test_age(self):
        for notes, h, attendu in [
                ("Âge : 1 an", "", "1 an"), ("âge 1-2 ans", "", "1 ou 2 ans"), ("Scion d'un an", "", "1 an"),
                ("Format : Scion : arbre greffé d’un an", "", "1 an"), ("Format : Demi-tige : arbre formé de 3 ou 4 ans", "", "3 ou 4 ans"),
                ("Format : Pommier 'Benoni' - Demi-tige, 2-ans en conteneur", "", "2 ans"), ("Format : 80 - 100 ans", "", "80-100 ans"),
                ("Contenant non précisé (« Touffe de deux ans »)", "", "2 ans"), ("Format : « Plant 1/2 ans 60-120cm »", "", "1 ou 2 ans"),
                ("Format : Arbre greffé de 2 ou 3 ans avec 4 branches minimum. Tronc de 60cm. Production rapide", "", "2 ou 3 ans"),
                ("", "Scion 1 an", "1 an")]:
            self.assertEqual(age_de(notes, h), attendu)

    def test_pas_un_age(self):
        for notes in ("Garantie 5 ans", "Reprise garantie 1 an", "Récolte après 3 ans", "Pépinière depuis 40 ans", "Fructification au bout de 2 ans",
                      "Variété trouvée : Andenken an Ludwig Spath (absente de l'onglet Fiches)", "Vendu sous : ou Olivier 100 ans 60/80 cm",
                      "Format : Groseiller 'Ben Sarek' - 60CM sur tige an Container", "Option fructification : Fruits garantis", ""):
            self.assertEqual(age_de(notes), "", notes)


class Chaine(unittest.TestCase):
    def test_colonnes(self):
        self.assertEqual(COLONNES[20:], ["Circonférence du tronc", "Âge", "Couleur"])
        l = lignes(offre("Circonférence du tronc 8/10 cm ; Âge : 3 ans"))[0]
        self.assertEqual((len(l), l[20:], l[13]), (23, ["8-10 cm", "3 ans", ""], "Circonférence du tronc 8/10 cm ; Âge : 3 ans"))

    def test_lots_separes_par_le_tronc(self):
        l, n = regrouper_lots(lignes(offre("Circonférence du tronc 8/10 cm"), offre("Circonférence du tronc 10/12 cm ; lot de 2", "300,00")))
        self.assertEqual((n, l[0][5], l[1][5], l[1][16]), (0, "100,00", "150,00", "2 ; 300,00"))
        l, n = regrouper_lots(lignes(offre("Âge : 2 ans"), offre("Âge : 2 ans ; lot de 2", "150,00")))
        self.assertEqual((n, len(l)), (1, 1))

    def test_anciens_releves(self):
        for k in (16, 17, 18, 20, 22):
            l, _ = regrouper_lots([lignes(offre("Âge : 2 ans"))[0][:k]])
            self.assertEqual(len(l[0]), 23)

    def precedents(self, colonnes, *offres):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "ESS-2026-12-01-AUTO-L1.tsv"), "w", encoding="utf-8", newline="") as f:
                csv.writer(f, delimiter="\t").writerows([COLONNES[:colonnes]] + [l[:colonnes] for l in lignes(*offres)])
            return baisses.precedents("ESS", dossier=d)

    def test_baisses(self):
        a, b = offre("Circonférence du tronc 120/140 cm", "1000,00"), offre("Circonférence du tronc 350/400 cm", "3000,00")
        for k in (20, 22):  # relevé d'avant les colonnes, puis d'après
            anciens = self.precedents(k, a, b)
            self.assertEqual(baisses.suspectes([a, b], anciens), [])
            # baisse du gros tronc seul : 3000 -> 1200, invisible tant que les deux troncs étaient confondus
            c = offre("Circonférence du tronc 350/400 cm", "1200,00")
            self.assertEqual([x[1] for x in baisses.suspectes([a, c], anciens)], [3000.0])

    def test_baisse_quand_le_tronc_n_etait_pas_note(self):
        anciens = self.precedents(20, offre("Couleur : Vert", "544,07"))
        self.assertEqual(len(baisses.suspectes([offre("Circonférence du tronc 50/60 cm", "200,00")], anciens)), 1)

    def test_baisse_par_couleur(self):
        """Relevé précédent corrigé (« Espèce type », couleur à part, « Vendu sous : Alba ») ; l'adaptateur redonne « Alba »."""
        with tempfile.TemporaryDirectory() as d:
            blanc, rose = lignes(offre("Vendu sous : Alba", "10,00"), offre("Vendu sous : Rosea", "100,00"))
            for l, v, c in ((blanc, "Espèce type", "Blanc"), (rose, "Espèce type", "Rose")):
                l[2], l[22] = v, c
            with open(os.path.join(d, "ESS-2026-12-01-AUTO-L1.tsv"), "w", encoding="utf-8", newline="") as f:
                csv.writer(f, delimiter="\t").writerows([COLONNES, blanc, rose])
            anciens = baisses.precedents("ESS", dossier=d)
        a, r = offre("", "10,00"), offre("", "40,00")
        a.variete, r.variete = "Alba", "Rosea"
        self.assertEqual([x[1] for x in baisses.suspectes([a, r], anciens)], [100.0])
        a.variete = r.variete = "Espèce type"
        a.couleur, r.couleur = "Blanc", "Rose"
        self.assertEqual([x[1] for x in baisses.suspectes([a, r], anciens)], [100.0])

    def test_relecture_du_bon_tronc(self):
        anciens = self.precedents(22, offre("Circonférence du tronc 8/10 cm", "500,00"), offre("Circonférence du tronc 20/25 cm", "900,00"))
        o = [offre("Circonférence du tronc 8/10 cm", "200,00"), offre("Circonférence du tronc 20/25 cm", "900,00")]
        relues = [offre("Circonférence du tronc 8/10 cm", "200,00"), offre("Circonférence du tronc 20/25 cm", "900,00")]
        r, n = baisses.verifier(o, anciens, lambda: relues)
        self.assertEqual((n, r[0].prix), (1, "200,00"))
        self.assertIn("prix confirmé", r[0].notes)


@unittest.skipUnless(shutil.which("node"), "node absent")
class ScriptImport(unittest.TestCase):
    def test_entetes_acceptes(self):
        """lireTsv_ de outils/import_releve.gs : 16 à 23 colonnes acceptées, toujours complétées à 23."""
        gs = open(os.path.join(RACINE, "outils", "import_releve.gs"), encoding="utf-8").read()
        l = lignes(offre("Âge : 2 ans"))[0]
        cas = {k: "\t".join(COLONNES[:k]) + "\n" + "\t".join(l[:k]) + "\n" for k in (15, 16, 17, 18, 19, 20, 22, 23)}
        js = gs + "\nvar cas = " + json.dumps(cas) + """;var r = {};
        Object.keys(cas).forEach(function (k) { try { r[k] = lireTsv_(cas[k])[0].map(String); } catch (e) { r[k] = 'refus'; } });
        console.log(JSON.stringify([COLONNES, r]));"""
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
            f.write(js)
            f.flush()
            colonnes, r = json.loads(subprocess.run(["node", f.name], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(colonnes, COLONNES)
        self.assertEqual(r.pop("15"), "refus")
        for k, v in r.items():
            self.assertEqual((len(v), v[20:]), (23, ["", "2 ans", ""] if k in ("22", "23") else ["", "", ""]), k)


if __name__ == "__main__":
    unittest.main()
