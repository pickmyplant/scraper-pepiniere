"""Rangements entre fiches validés par le propriétaire (22/12/2026) : règles « >!Pxxx:Nom » de data/corrections_varietes.txt."""
import csv
import os
import sys
import tempfile
import unittest

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [RACINE, os.path.join(RACINE, "outils")]
import corriger_offres as K   # noqa: E402

PLANTES = [("P408", "Lierre", "Hedera", "helix", ""), ("P1038", "Lierre d'Irlande", "Hedera", "hibernica", ""),
           ("P1081", "Thym précoce", "Thymus", "praecox", ""), ("P271", "Serpolet", "Thymus", "serpyllum", ""), ("P1080", "Thym groupe Coccineus", "Thymus", "groupe Coccineus", "Coccineus = x"),
           ("P840", "Sauge des bois", "Salvia", "nemorosa", "Caradonna = x"), ("P1370", "Sauge des bois", "Salvia", "× sylvestris", ""),
           ("P327", "Sauge de Greg", "Salvia", "greggii", "Royal Bumble = x"),
           ("P063", "Agapanthe", "Agapanthus", "praecox", "Queen Mum = x\nNorthern Star = x"), ("P583", "Agapanthe hybride", "Agapanthus", "Hybrides", "Queen Mum = x\nNorthern Star = x"),
           ("P441", "Saule pleureur", "Salix", "babylonica", ""), ("P505", "Saule pleureur", "Salix", "× sepulcralis", "Tristis = x"),
           ("P570", "Aster", "Symphyotrichum", "dumosum", "Lady in Blue = x"), ("P858", "Aster", "Symphyotrichum", "novi-belgii", "Lady in Blue = x"),
           ("P302", "Citronnier", "Citrus", "× limon", ""), ("P723", "Bergamotier", "Citrus", "bergamia", ""),
           ("P427", "Herbe aux écouvillons pourpres", "Cenchrus", "setaceus", "Rubrum = x\nFireworks = x\nRubrum Dwarf = x\nVertigo = x"), ("P1397", "Cenchrus × cupreus", "Cenchrus", "× cupreus", "")]


class Rangements(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        with open(os.path.join(self.d.name, "g%d.csv" % K.GID["Export"]), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["ID", "Nom commun", "Autres noms", "Synonymes", "Genre", "Espèce", "Variétés"])
            w.writerows([i, n, "", "", g, e, v] for i, n, g, e, v in PLANTES)
            # toutes les autres fiches citées par les règles « >Pxxx »
            w.writerows([f"P{i:03d}", "x", "", "", "Genrex", "especex", ""] for i in range(1, 1600)
                        if f"P{i:03d}" not in {p[0] for p in PLANTES})
        self.a = K.Analyse(self.d.name, offres=[K.COLONNES])

    def tearDown(self):
        self.d.cleanup()

    def test_deplacements(self):
        for p, v, cible, nom in [("P408", "Hibernica", "P1038", ""), ("P1081", "Coccineus", "P1080", "Coccineus"),
                                 ("P1081", "Purple Beauty", "P1080", "Purple Beauty"), ("P1081", "Red Carpet", "P271", "Red Carpet"), ("P1081", "Minor", "P271", "Minor"),
                                 ("P1081", "Albiflorus", "P271", "var. albus"), ("P840", "Mainacht", "P1370", "Mainacht"),
                                 ("P840", "Mainacht Violette", "P1370", "Mainacht"), ("P063", "Northern Star", "P583", "Northern Star"),
                                 ("P063", "Queen Mum", "P583", "Queen Mum"), ("P441", "Salix alba tristis", "P505", "Tristis"),
                                 ("P570", "Lady in Blue", "P858", "Lady in Blue"), ("P840", "Schneehügel", "P1370", "Schneehügel"),
                                 ("P840", "May Night", "P1370", "Mainacht"), ("P840", "Mai Nacht", "P1370", "Mainacht"), ("P840", "Mainacht (May Night)", "P1370", "Mainacht"),
                                 ("P840", "Rose Queen", "P1370", "Rose Queen"), ("P840", "Rosakönigin", "P1370", "Rose Queen"), ("P840", "Rosakoenigin", "P1370", "Rose Queen"),
                                 ("P840", "Rosakönigin (Rose Queen)", "P1370", "Rose Queen"),
                                 ("P840", "Schneehugel", "P1370", "Schneehügel"), ("P840", "Schneehuegel", "P1370", "Schneehügel"),
                                 ("P840", "Snow Hill", "P1370", "Schneehügel"), ("P840", "Schneehügel (Snow Hill)", "P1370", "Schneehügel"),
                                 ("P327", "Nem. Schneehügel", "P1370", "Schneehügel"), ("P327", "Schneehügel", "P1370", "Schneehügel"),
                                 ("P427", "Rubrum", "P1397", "Rubrum"), ("P427", "Fireworks", "P1397", "Fireworks")]:
            self.assertEqual(self.a.decider(p, v)[:2], (cible, nom), (p, v))

    def test_seulement_depuis_la_plante_visee(self):
        """Le même nom vendu dans toute autre fiche n'est déplacé par aucune de ces règles."""
        departs = {"Hibernica": "P408", "Coccineus": "P1081", "Purple Beauty": "P1081", "Red Carpet": "P1081", "Minor": "P1081", "Mainacht": "P840", "May Night": "P840", "Rose Queen": "P840", "Rosakönigin": "P840", "Northern Star": "P063",
                   "Queen Mum": "P063", "Alba Tristis": "P441", "Lady in Blue": "P570", "Schneehügel": ("P840", "P327"), "Snow Hill": ("P840", "P327"),
                   "Rubrum": "P427", "Fireworks": "P427", "Skyrocket": "P427"}
        for v, depart in departs.items():
            for p in self.a.plantes:
                if p not in depart if isinstance(depart, tuple) else p != depart:
                    self.assertIsNone(self.a.rangement(p, v), (p, v))

    def test_les_autres_noms_ne_bougent_pas(self):
        for p, v in [("P840", "Caradonna"), ("P840", "Pink Queen"), ("P840", "Blue Queen"), ("P327", "Royal Bumble"), ("P1081", "Pseudolanuginosus"), ("P1081", "Minor Albus"), ("P1081", "Purpurea Minor"), ("P1081", "Minority"), ("P1081", "Minus"), ("P408", "Goldheart"), ("P063", "Blue Triumphator"), ("P441", "Tortuosa"), ("P570", "Blue Lagoon"),
                     ("P427", "Cupreum"), ("P427", "Purpureum"), ("P427", "Red Riding Hood"), ("P427", "Rubrum Dwarf"), ("P427", "Vertigo"), ("P427", "Ruppellianum")]:
            self.assertEqual(self.a.decider(p, v)[0], p, (p, v))

    def test_sauge_de_jardin_tropic(self):
        """« Salvia nem. Schneehügel » (Salvia nemorosa au site), lue sous la Sauge de Greg, même mal encodée."""
        lien = "https://jardintropic.com/other/plante-vivace-salvia-nem-schneehugel-sauge-attire-abeilles-et-papillons-blanc-6-plantes"
        for v in ("Nem. Schneehügel", "Nem. SchneehÃ¼gel"):
            r = ["P327", "Sauge de Greg", v, "Jardin Tropic", lien, "8,98", "EUR", "Pot 11 cm", "En stock"] + [""] * 11
            corr = K.Analyse(self.d.name, offres=[K.COLONNES, r]).run()[0]
            c = corr[(r[0], r[3], r[4], r[2], r[15])]
            self.assertEqual((c[1], c[3]), ("P1370", "Schneehügel"), v)

    def test_pennisetum_par_le_lien(self):
        """Remarque 559 : page Clorofila gardée en P427 (variété non sûre) ; page « setaceum-rubrum » de Promesse de Fleurs nommée en P1397."""
        pdf = "https://www.promessedefleurs.com/annuelles/fleurs-annuelles-en-minimottes/annuelles-de-a-a-z/pennisetum-setaceum-"
        for p, v, pep, lien, attendu in [
                ("P427", "Rubrum", "Clorofila", "https://www.clorofila.ma/produit/pennisetum-setaceum/", ("P427", "Espèce type")),
                ("P427", "Rubrum", "Meilland Richardier", "https://www.meillandrichardier.com/pennisetum-setaceum-rubrum-x.html", ("P1397", "Rubrum")),
                ("P1397", "Espèce type", "Promesse de Fleurs", pdf + "rubrum-herbe-aux-ecouvillons-pourpres.html", ("P1397", "Rubrum")),
                ("P1397", "Espèce type", "Jardin Tropic", "https://jardintropic.com/other/4x-pennisetum-x-advena-rubrum-13-cm-h-50-60-cm", ("P1397", "Rubrum")),
                ("P427", "Ruppellianum", "Promesse de Fleurs", pdf + "herbe-aux-ecouvillons.html", ("P427", "Ruppellianum"))]:
            r = [p, "x", v, pep, lien, "9,90", "EUR", "Pot", "En stock"] + [""] * 11
            c = K.Analyse(self.d.name, offres=[K.COLONNES, r]).run()[0].get((r[0], r[3], r[4], r[2], r[15]))
            self.assertEqual((c[1], c[3] or "Espèce type"), attendu, lien)

    REGLE_SKYROCKET = "P427|sky ?rocket|>!P1397:Skyrocket"   # à confirmer : la ligne peut être retirée du fichier sans toucher aux tests

    def test_skyrocket(self):
        with open(os.path.join(RACINE, "data", "corrections_varietes.txt"), encoding="utf-8") as f:
            active = self.REGLE_SKYROCKET in f.read().split("\n")
        for v in ("Skyrocket", "Sky Rocket"):
            self.assertEqual(self.a.decider("P427", v)[0], "P1397" if active else "P427", v)

    def test_p427_espece_interdite(self):
        """P427 (Cenchrus setaceus) est interdite à la vente : une offre n'en sort que par 'Rubrum', 'Fireworks' ou 'Skyrocket', liste des couleurs
        comprise."""
        noms = {"Rubrum", "Fireworks", "Skyrocket", "Rubrum Dwarf", "Rubrum Vert", "Cupreum", "Purpureum", "Vertigo", "Red Riding Hood", "Ruppellianum",
                "Summer Samba", "Chelsea", "Tiny Tails", "Hameln", "Rouge", "Red", "Alba", "Nana", "Panaché", "Variegata", "Extra", "Espèce type"}
        with open(os.path.join(RACINE, "data", "couleurs_varietes.csv"), encoding="utf-8", newline="") as f:
            noms |= {r["Nom vendu"] for r in csv.DictReader(f) if r["ID"] in ("P427", "P1397")}
        lignes = [["P427", "x", v, "Pép", "https://x.test/pennisetum-setaceum-%d" % i, "9,90", "EUR", "Pot", "En stock"] + [""] * 11
                  for i, v in enumerate(sorted(noms))]
        corr = K.Analyse(self.d.name, offres=[K.COLONNES] + lignes).run()[0]
        sorties = {}
        for r in lignes:
            c = corr.get((r[0], r[3], r[4], r[2], r[15]))
            if c and c[1] != "P427":
                sorties.setdefault((c[1], c[3]), set()).add(r[2])
        self.assertLessEqual(set(sorties), {("P1397", "Rubrum"), ("P1397", "Fireworks"), ("P1397", "Skyrocket")}, sorties)

    def test_bergamotiers(self):
        o = lambda p, lien: [p, "x", "Espèce type", "Pép", lien, "10", "EUR", "Pot", "En stock"] + [""] * 11
        lignes = [o("P302", "https://x.test/bergamote"), o("P723", "https://x.test/bergamote"), o("P302", "https://x.test/citronnier")]
        a = K.Analyse(self.d.name, offres=[K.COLONNES] + lignes)
        corr = a.run()[0]
        self.assertEqual([corr.get((r[0], r[3], r[4], r[2], r[15]), [""])[0] for r in lignes], ["SUPPR", "", ""])


def rang(pid, variete, prix, notes="", lien="https://x.test/a", pot="Pot 3 L", hauteur=""):
    return [pid, "x", variete, "Pép", lien, prix, "EUR", pot, "En stock", "", "22/12/2026", "", "Actif", notes, "", hauteur, "", "", "", "Plants", "", "", ""]


class DoublonsArrivee(unittest.TestCase):
    DEP = "Déplacé depuis P063"

    def retirer(self, lignes, arrivee):
        return K.retirer_doublons_arrivee(lignes, arrivee)

    def test_meme_offre_retiree(self):
        garde, n, autres = self.retirer([rang("P583", "Queen Mum", "9,90", self.DEP)], [rang("P583", "Queen mum", "9,90")])
        self.assertEqual((garde, n, autres), ([], 1, []))

    def test_autre_prix_garde_et_signale(self):
        garde, n, autres = self.retirer([rang("P583", "Queen Mum", "9,90", self.DEP)], [rang("P583", "Queen Mum", "12,50")])
        self.assertEqual((n, len(garde), autres), (0, 1, [("P583", "https://x.test/a", "9,90", "12,50")]))
        self.assertIn("Autre prix dans la fiche P583 : 12,50", garde[0][13])
        self.assertEqual(self.retirer(garde, [rang("P583", "Queen Mum", "12,50")])[0], garde)   # second passage : note pas répétée

    def test_offres_differentes_gardees(self):
        d = rang("P583", "Queen Mum", "9,90", self.DEP)
        for autre in (rang("P583", "Queen Mum", "9,90", pot="Pot 5 L"), rang("P583", "Queen Mum", "9,90", hauteur="40 cm"),
                      rang("P583", "Queen Mum", "9,90", lien="https://x.test/b"), rang("P583", "Northern Star", "9,90"),
                      rang("P583", "Queen Mum", "9,90")[:22] + ["Blanc"], rang("P999", "Queen Mum", "9,90")):
            self.assertEqual(self.retirer([d], [autre])[1:], (0, []), autre)

    def test_ligne_non_deplacee_jamais_retiree(self):
        r = rang("P583", "Queen Mum", "9,90")
        self.assertEqual(self.retirer([r], [r]), ([r], 0, []))

    def test_dernier_releve_de_la_fiche_d_arrivee(self):
        """Fiche d'arrivée relevée dans un autre lot : le relevé le plus récent compte, sans les lignes venues d'ailleurs."""
        import json
        with tempfile.TemporaryDirectory() as d:
            def ecrire(nom, plantes, lignes, resultat="Complet"):
                with open(os.path.join(d, nom + ".tsv"), "w", encoding="utf-8", newline="") as f:
                    csv.writer(f, delimiter="\t").writerows([K.COLONNES] + lignes)
                with open(os.path.join(d, nom + ".json"), "w", encoding="utf-8") as f:
                    json.dump({"plantes": plantes, "resultat": resultat}, f)
            ecrire("PEP-2026-12-01-AUTO-L2", ["P583"], [rang("P583", "Queen Mum", "8,00")])
            ecrire("PEP-2026-12-15-AUTO-L2", ["P583"], [rang("P583", "Queen Mum", "9,90")])
            ecrire("PEP-2026-12-16-AUTO-L1", ["P063", "P583"], [rang("P063", "", "1"), rang("P583", "Queen Mum", "7,00", self.DEP)])
            ecrire("PEP-2026-12-17-AUTO-L2", ["P583"], [], "Échec")
            ecrire("AUT-2026-12-18-AUTO-L2", ["P583"], [rang("P583", "Queen Mum", "5,00")])
            r = K.lignes_arrivee(os.path.join(d, "PEP-2026-12-22-AUTO-L1.tsv"), {"P583"})
        self.assertEqual([x[5] for x in r], ["9,90"])


if __name__ == "__main__":
    unittest.main()
