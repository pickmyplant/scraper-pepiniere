"""Clorofila : une fiche qui nomme une autre espèce n'est pas rangée sous la plante de même genre (vrais titres, 22/12/2026)."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from adapters import clorofila as C
from core.bdd import Plante, Variete


def plante(pid, nom, genre, espece, autres=(), synonymes=(), varietes=()):
    return Plante(id=pid, nom_commun=nom, autres_noms=list(autres), synonymes_latins=list(synonymes), genre=genre,
                  espece=espece, varietes=[Variete(nom=v, synonymes=[]) for v in varietes])


CITRONNIER = plante("P302", "Citronnier", "Citrus", "× limon", ["Citron"], ["Citrus limonum"], ["Yuma", "Eureka"])


def nommee(pl, titre, slug=None):
    return C.autre_espece_nommee(pl, titre, slug or titre.lower())


class AutreEspece(unittest.TestCase):
    def test_autres_especes(self):
        self.assertEqual(nommee(CITRONNIER, "Citrus hystrix (Citronnier combava)"), "citrus hystrix")
        self.assertEqual(nommee(CITRONNIER, "Citrus lumia Pyriformis (Citron poire)"), "citrus lumia")
        self.assertEqual(nommee(plante("P471", "Cerisier", "Prunus", "avium"), "Prunus serrulata (Cerisier de Chine)"),
                         "prunus serrulata")
        self.assertEqual(nommee(plante("P092", "Palmier dattier", "Phoenix", "dactylifera"),
                                "Phoenix roebelenii (dattier nain)"), "phoenix roebelenii")
        self.assertEqual(nommee(plante("P056", "Érythrine crête-de-coq", "Erythrina", "crista-galli"),
                                "Erythrina caffra (arbre corail)"), "erythrina caffra")

    def test_plante_hybride_ou_autre_genre(self):
        self.assertEqual(nommee(plante("P495", "Canna hybride à fleurs", "Canna", "× generalis"), "Canna indica vert"),
                         "canna indica")
        self.assertEqual(nommee(plante("P1305", "Lis glorieux", "Gloriosa", "superba"), "Yucca gloriosa (touffe)"),
                         "yucca gloriosa")

    def test_gardees(self):
        for pl, titre in [
            (CITRONNIER, "Citronnier 4 saisons"),
            (plante("P471", "Cerisier", "Prunus", "avium"), "Cerisier (cerasus)"),
            (plante("P058", "Cordyline", "Cordyline", "australis"), "Cordyline tango"),
            (plante("P802", "Guzmania", "Guzmania", "lingulata"), "Guzmania tempo"),
            (plante("P121", "Fittonia", "Fittonia", "albivenis"), "Fittonia verte"),
            (plante("P627", "Orchidée phalaenopsis", "Phalaenopsis", "Hybrides horticoles"), "orchidee phalaenopsis"),
            (plante("P793", "Philodendron hybride", "Philodendron", "Hybrides horticoles"), "philodendron imperial"),
            (plante("P335", "Palmier abricot", "Butia", "odorata", synonymes=["Butia capitata"]), "Butia capitata (arbre à laque)"),
            (plante("P615", "Pittospore à petites feuilles", "Pittosporum", "tenuifolium"), "Pittosporum tenuifolum"),
        ]:
            self.assertIsNone(nommee(pl, titre), titre)

    def test_espece_mal_ecrite_trouvee_sous_la_bonne_plante(self):
        url = C.BASE + "/produit/pittosporum-tenuifolum/"
        a = object.__new__(C.Adaptateur)
        a.urls = [url, C.BASE + "/produit/pittosporum-tobira-boule/"]
        self.assertEqual(a.candidats(plante("P615", "Pittospore à petites feuilles", "Pittosporum", "tenuifolium")),
                         [(url, "latin approché")])
        a.urls = [C.BASE + "/produit/prunus-serrulata-cerisier-de-chine/"]   # deux lettres : une autre espèce
        self.assertEqual(a.candidats(plante("P625", "Cerisier du Tibet", "Prunus", "serrula")), [])
        self.assertEqual(nommee(plante("P301", "Pittospore du Japon", "Pittosporum", "tobira"), "Pittosporum tenuifolum"),
                         "pittosporum tenuifolum")

    def test_melange_ecarte(self):
        t = '<script type="application/ld+json">%s</script>' % json.dumps(
            {"@type": "Product", "name": "Petunia en mélange", "description": "", "offers": {"price": "9", "availability": "InStock"}})
        offres, anomalies = object.__new__(C.Adaptateur)._analyser(
            plante("P1087", "Pétunia", "Petunia", "× atkinsiana"), C.BASE + "/produit/petunia/", t, "22/12/2026")
        self.assertEqual(offres, [])
        self.assertIn("Groupe", anomalies[0][1])

    def test_aucun_prix_releve(self):
        t = '<script type="application/ld+json">%s</script>' % json.dumps(
            {"@type": "Product", "name": "Citrus hystrix (Citronnier combava)", "description": "",
             "offers": {"price": "72", "availability": "http://schema.org/InStock"}})
        url = C.BASE + "/produit/citrus-hystrix-citronnier-combava/"
        a = object.__new__(C.Adaptateur)   # sans réseau
        offres, anomalies = a._analyser(CITRONNIER, url, t, "22/12/2026")
        self.assertEqual(offres, [])
        self.assertIn("Autre espèce", anomalies[0][1])
        offres, _ = a._analyser(plante("P620", "Combava", "Citrus", "hystrix"), url, t, "22/12/2026")
        self.assertEqual([o.prix for o in offres], ["72,00"])


if __name__ == "__main__":
    unittest.main()
