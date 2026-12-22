"""Couleurs, formes et restes de nom commun notés comme variétés (règle du propriétaire du 22/12/2026)."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402
from core import couleurs as Q   # noqa: E402

LISTE = [  # ID, nom vendu, décision, nom retenu, couleur
    ("P1", "Alba", Q.SYNONYME, "f. alba", "Blanc"),
    ("P2", "Alba", Q.VARIETE, "Alba", "Blanc"),
    ("P3", "Alba", Q.ESPECE_TYPE, "", "Blanc"),
    ("P3", "Rose", Q.ESPECE_TYPE, "", "Rose"),
    ("P3", "Rosea", Q.A_TRANCHER, "", "Rose"),
    ("P4", "White Ball", Q.VARIETE, "White Ball", "Blanc"),
    ("P5", "Blanc", Q.ESPECE_TYPE, "", "Blanc"),
    ("P1", "Rosea", Q.AUTRE_FICHE, "P2:var. rosea", "Rose"),
    ("P4", "Butterfly Red", Q.NOM_GARDE, "Butterfly Red", "Rouge"),
    ("P5", "Alba", Q.VARIETE, "Alba", "Blanc"),
]
EXPORT = [
    ["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"],
    ["P1", "Petite pervenche", "", "", "Vinca", "minor", ""],
    ["P2", "Grande pervenche", "", "", "Vinca", "major", ""],
    ["P3", "Laurier-rose", "", "", "Nerium", "oleander", ""],
    ["P4", "Arbre aux papillons", "", "", "Buddleja", "davidii", ""],
    ["P5", "Gaura", "", "", "Oenothera", "lindheimeri", "Blanc = fleurs blanches ; Synonymes : Alba, White"],
    ["P6", "Andromède du Japon", "Lily of the valley shrub", "", "Pieris", "japonica", ""],
    ["P7", "Monstera", "", "", "Monstera", "deliciosa", "Mini Star = petite"],
]


def ligne(pid, variete, prix="10", hauteur="", notes="", lien="https://exemple.test/p"):
    return [pid, "x", variete, "Pépinière", lien, prix, "EUR", "Pot 3 L", "En stock", "", "22/12/2026", "", "Actif", notes, "",
            hauteur, "", "", "", "Plants"]


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(EXPORT)
        chemin = os.path.join(self.d.name, "couleurs.csv")
        with open(chemin, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(Q.COLONNES)
            w.writerows([i, v, dec, nom, c, "RHS", "", "", "22/12/2026"] for i, v, dec, nom, c in LISTE)
        self.chemin = chemin

    def tearDown(self):
        self.d.cleanup()

    def analyse(self, lignes=()):
        a = K.Analyse(self.d.name, offres=[K.COLONNES] + list(lignes))
        a.couleurs = Q.Liste(self.chemin)
        return a

    def corriger(self, *lignes):
        a = self.analyse(lignes)
        corr = a.run()[0]
        return [corr.get((r[0], r[3], r[4], r[2], r[15])) for r in lignes], a


class Vocabulaire(unittest.TestCase):
    def test_couleur(self):
        for nom, attendu in [("Alba", "Blanc"), ("f. rosea", "Rose"), ("À fleurs roses", "Rose"), ("White", "Blanc"),
                             ("Rouge Simple", "Rouge, fleurs simples"), ("Rouge double", "Rouge, fleurs doubles"),
                             ("Jaune et rouge", "Jaune et Rouge"), ("Rose Thé", ""), ("White Ball", ""), ("Alba Plena", ""),
                             ("Rouge de Bordeaux", ""), ("Grand Bleu", "")]:
            self.assertEqual(Q.couleur_de(nom), attendu, nom)

    def test_accords_latins(self):
        import re
        self.assertTrue(re.fullmatch(Q.motif_accord("Albus"), "alba"))
        self.assertTrue(re.fullmatch(Q.motif_accord("Rubra"), "ruber"))
        self.assertFalse(re.fullmatch(Q.motif_accord("Rosea"), "rose"))

    def test_rosea_n_est_pas_rose(self):
        self.assertNotEqual(Q._cle("P3", "Rosea"), Q._cle("P3", "Rose"))
        self.assertEqual(Q._cle("P3", "Roseus"), Q._cle("P3", "f. rosea"))


class Decisions(Base):
    def test_plante_par_plante(self):
        a = self.analyse()
        self.assertEqual(a.decider("P1", "Alba")[1], "f. alba")
        self.assertEqual(a.decider("P2", "Alba")[1], "Alba")
        self.assertEqual(a.decider("P3", "Alba")[1], "")

    def test_nom_latin_jamais_traduit(self):
        for p in ("P1", "P2", "P3", "P5"):
            self.assertNotIn(self.analyse().decider(p, "Alba")[1], ("Blanc", "Rose"))

    def test_rang_botanique_ecrit_sans_guillemets_ni_majuscule(self):
        (c,), _ = self.corriger(ligne("P1", "Alba"))
        self.assertEqual((c[3], c[6]), ("f. alba", "Vinca minor f. alba"))

    def test_espece_type_garde_couleur_et_nom_du_vendeur(self):
        (c,), _ = self.corriger(ligne("P3", "Alba"))
        self.assertEqual(c[3], "Espèce type")
        self.assertIn("Couleur : Blanc", c[5])
        self.assertIn("Vendu sous : Alba", c[5])

    def test_couleur_deja_decrite_suit_la_regle(self):
        (c,), _ = self.corriger(ligne("P5", "Blanc"))
        self.assertEqual(c[3], "Espèce type")
        self.assertEqual(self.analyse().decider("P5", "Alba")[1], "Alba")   # pas « Blanc », dont Alba est synonyme dans la BDD

    def test_vraie_variete_pas_reduite_a_une_couleur(self):
        self.assertEqual(self.analyse().decider("P4", "White Ball")[1], "White Ball")
        a = self.analyse()
        self.assertEqual(a.decider("P6", "Valley Rose")[1], "Valley Rose")
        self.assertIn(("P6", "Valley Rose"), a.couleurs_inconnues)

    def test_accepte_sous_l_espece_d_une_autre_fiche(self):
        (c,), _ = self.corriger(ligne("P1", "Rosea"))
        self.assertEqual((c[1], c[3], c[6]), ("P2", "var. rosea", "Vinca major var. rosea"))
        self.assertIn("Déplacé depuis P1", c[5])
        self.assertNotIn("Couleur", c[5])

    def test_nom_garde_sans_note(self):
        (c,), a = self.corriger(ligne("P4", "Butterfly Red"))
        self.assertTrue(c is None or (c[3] == "Butterfly Red" and "Couleur" not in c[5]))
        self.assertFalse(a.couleurs_inconnues)

    def test_nom_complet_deja_decrit(self):
        """« Lennei Alba » décrit dans la fiche : jamais ramené à « Alba », même si « Lennei » est un autre nom de la plante."""
        a = self.analyse()
        a.fiche["P6"][K.cle("Valley Alba")] = "Valley Alba"
        self.assertEqual(a.decider("P6", "Valley Alba")[1], "Valley Alba")
        self.assertFalse(a.couleurs_inconnues)

    def test_orthographe_retenue_l_emporte(self):
        a = self.analyse([ligne("P4", "White Bal", lien="l%d" % i) for i in range(3)] + [ligne("P4", "White Ball")])
        a.run()
        self.assertEqual(set(a.ref.values()), {("N", "White Ball")})

    def test_couple_inconnu_signale_sans_decision(self):
        (c,), a = self.corriger(ligne("P2", "Rosea"))
        self.assertEqual(c[3], "Rosea")
        self.assertIn("Couleur à vérifier", c[5])
        self.assertEqual(dict(a.couleurs_inconnues), {("P2", "Rosea"): 1})

    def test_a_trancher_garde_le_nom(self):
        (c,), a = self.corriger(ligne("P3", "Rosea"))
        self.assertEqual(c[3], "Rosea")
        self.assertIn("Couleur à trancher", c[5])
        self.assertFalse(a.couleurs_inconnues)


class FormesEtRestes(Base):
    def test_support_dans_hauteur_ou_forme(self):
        (a, b, c), _ = self.corriger(ligne("P7", "Tuteur", hauteur="50-60 cm"), ligne("P7", "Panier", lien="l2"),
                                     ligne("P7", "Tronc Tressé", hauteur="140 cm", lien="l3"))
        self.assertEqual((a[3], a[7]), ("Espèce type", "50-60 cm, Tuteur"))
        self.assertEqual((b[3], b[7]), ("Espèce type", "Panier"))
        self.assertEqual((c[3], c[7]), ("Espèce type", "140 cm, Tronc tressé"))

    def test_vrai_nom_avec_un_mot_de_forme(self):
        self.assertEqual(self.analyse().decider("P7", "Mini Star")[1], "Mini Star")


class Releve(Base):
    def passer(self, chemin):
        ancien, analyse = K.lire, K.Analyse
        try:
            K.lire = lambda nom, dossier: ancien(nom, self.d.name)
            K.Analyse = lambda offres: self._brancher(analyse(offres=offres))
            K.corriger_releve(chemin)
        finally:
            K.lire, K.Analyse = ancien, analyse
        with open(chemin, encoding="utf-8") as f:
            return list(csv.reader(f, delimiter="\t"))[1:]

    def test_deux_couleurs_ne_sont_pas_un_doublon(self):
        """Même page, même pot, même prix : les deux couleurs restent deux offres."""
        chemin = os.path.join(self.d.name, "r.tsv")
        with open(chemin, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t").writerows([K.COLONNES, ligne("P3", "Alba"), ligne("P3", "Rose"),
                                                     ligne("P3", "Rose", prix="80", notes="lot de 10")])
        r = self.passer(chemin)
        self.assertEqual([(x[2], x[22]) for x in r], [("Espèce type", "Blanc"), ("Espèce type", "Rose")])
        self.assertNotIn("Couleur :", r[0][13] + r[1][13])
        self.assertNotIn("lot de 10", r[0][13])   # le lot de la rose ne va pas sur la blanche
        self.assertIn("lot de 10", r[1][13])

    def test_note_du_vendeur_reste_dans_notes(self):
        """« Couleur : jaune » écrit par un adaptateur décrit la plante : ni déplacé, ni pris pour la couleur vendue."""
        self.assertEqual(Q.couleur_vendue(["Vendu sous : Alba", "Couleur : Blanc"]), ("Blanc", ["Vendu sous : Alba"]))
        chemin = os.path.join(self.d.name, "r.tsv")
        with open(chemin, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t").writerows([K.COLONNES[:20], ligne("P3", "Alba", notes="Couleur : crème"),
                                                     ligne("P3", "Espèce type", notes="Couleur : jaune", lien="l2")])
        for _ in range(2):   # second passage sans effet
            r = self.passer(chemin)
            self.assertEqual([x[22] for x in r], ["Blanc", ""])
            self.assertIn("Couleur : crème", r[0][13])
            self.assertEqual(r[1][13], "Couleur : jaune")

    def _brancher(self, a):
        a.couleurs = Q.Liste(self.chemin)
        return a


class ListeVersionnee(unittest.TestCase):
    def test_liste_du_depot(self):
        """Décisions connues, source et lien présents, nom retenu cohérent avec la décision."""
        l = Q.Liste()
        for r in l.lignes.values():
            self.assertIn(r["Décision"], (Q.VARIETE, Q.SYNONYME, Q.ESPECE_TYPE, Q.AUTRE_FICHE, Q.NOM_GARDE, Q.A_TRANCHER, Q.NON_VERIFIE), r)
            self.assertEqual(bool(r["Nom retenu"]), r["Décision"] in (Q.VARIETE, Q.SYNONYME, Q.AUTRE_FICHE, Q.NOM_GARDE), r)
            if r["Décision"] == Q.AUTRE_FICHE:
                self.assertRegex(r["Nom retenu"], r"^P\d+:\S", r)
                self.assertNotEqual(r["Nom retenu"].split(":")[0], r["ID"], r)
            if r["Décision"] in (Q.VARIETE, Q.SYNONYME, Q.AUTRE_FICHE):
                self.assertRegex(r["Lien"], r"^https://", r)

    def test_plus_de_traduction_generale(self):
        with open(os.path.join(RACINE, "data", "corrections_varietes.txt"), encoding="utf-8") as f:
            generales = [x for x in f if x.startswith("*|")]
        for x in generales:
            self.assertNotRegex(x, r"\b(alba|rosea|rubra|lutea|violacea)\b")


if __name__ == "__main__":
    unittest.main()
