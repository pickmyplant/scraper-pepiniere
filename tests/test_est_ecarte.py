"""Mélanges de couleurs ou de variétés écartés partout (décision du propriétaire, 22/12/2026) : vrais titres et adresses."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core import matching as M


class EstEcarte(unittest.TestCase):
    def test_melanges(self):
        for t in ("Graines de Canna indica  - Balisier en mélange", "Graines de Pétunia hybrida Duo Mixed F1",
                  "Graines de Zinnia elegans Cresto! Citrus Mixture", "Graines de Souci des jardins varié - Calendula officinalis",
                  "Bégonia double Mix 8 couleurs - Begonia Grandiflora", "Collection 3 cosmos doubles variés",
                  "rose-tremiere-halo-mixed", "ficus-elastica-mix-pot-d-21cm-1114315", "allium-en-melange",
                  "528500 cordyline-australis-variees-en-pot-de-2-l-vert", "Variétés Assorties",
                  "12 Plumes du Kansas mauves et blanches", "Bourrache Bleu et Blanche"):
            self.assertTrue(M.est_ecarte(t), t)
        self.assertEqual(M.est_ecarte("Halo", "24455-rose-tremiere-halo-mixed"), "mixed")

    def test_ciboulette_mixed_one(self):
        self.assertIsNone(M.est_ecarte("100002999-ciboulette-mixed-one-3565421235846", "Mixed One"))

    def test_pin_marie_bregeon(self):
        self.assertIsNone(M.est_ecarte("Pin noir (Pinus nigra) 'Marie Brégéon': pot 3L (mix 2)"))

    def test_chlorophytum_varie(self):
        self.assertIsNone(M.est_ecarte("Chlorophytum varié", "chlorophytum-comosum-varie"))

    def test_varie_au_singulier(self):
        for t in ("pittosporum-tenuifolium-varie-le-pot-de-3-litres", "Rhododendron ponticum varié : H 40/50 cm, ctr 7 litres",
                  "fusain-du-japon-compact-varie-vert-le-pot-de-5-litres", "acer-palmatum-varie-erable-du-japon-en-pot"):
            self.assertIsNone(M.est_ecarte(t), t)
        self.assertEqual(M.est_ecarte("cosmos-sensation-varie-ab", graines=True), "varie")
        self.assertEqual(M.est_ecarte("Géante variée", "99998900-graines-de-pensee-geante-variee"), "variee")

    def test_plants_a_fleurs_varies(self):
        for t in ("nerium-oleander-varie-pot-de-20l", "100003347-pensee-a-grosses-fleurs-variee-3565421319270",
                  "100004315-rose-tremiere-variee-3565421207041", "oeillet-de-poete-varie-ab-plant", "Azalée japonaise variée"):
            self.assertTrue(M.est_ecarte(t), t)
        self.assertEqual(M.est_ecarte("VARIE", plante="Laurier-rose Nerium oleander"), "varie")
        for t in ("lagerstroemia-indica-varie-rose-le-pot-de-4-litres-forme-touffe", "Potentille variée orange"):   # couleur donnée
            self.assertIsNone(M.est_ecarte(t), t)

    def test_tibetan_mix(self):
        self.assertIsNone(M.est_ecarte("Clématite - Clematis tangutica Tibetan Mix"))

    def test_noms_de_variete_gardes_par_jardin_tropic(self):   # titre, variété et fin d'adresse (filet de run.py)
        for t in ("Dahlia 'Mix Max' - Ø12 cm", "dahlia-mix-max-o12-cm", "Rosa 'Magic Mix' - Ø17 cm", "rosa-magic-mix-o17-cm"):
            self.assertIsNone(M.est_ecarte(t), t)
        self.assertEqual(M.est_ecarte("Dahlia mix"), "mix")

    def test_lots_de_plantes_identiques_de_truffaut(self):
        for t in ("Mélange de 50 - muscari armeniacum - jacinthe de raisin - raisins bleus - pousse jusqu'à 10-15 cm",
                  "melange-de-50-muscari-armeniacum-jacinthe-de-raisin-raisins-bleus-pousse-jusqu-a-10-15-cm",
                  "passiflora-edulis-melange-de-6-plantes-grimpante-pot-9cm-hauteur-25-40cm"):
            self.assertIsNone(M.est_ecarte(t), t)
        for t in ("Mélange de 3 - hydrangea macrophylla - rose, bleu, blanc - hortensia", "hydrangea-macrophylla-melange-de-3-hortensia-pot-9cm",
                  "plants-de-raisin-melange-de-3-vitis-vinifera-pot-9cm", "plants-de-raisin-melange-de-6-vitis-vinifera-pot-9cm",
                  "Muscari en mélange"):
            self.assertIsNotNone(M.est_ecarte(t), t)

    def test_arbre_greffe(self):
        for t in ("Pommier sur tige 3 variétés en 1", "pommier-sur-tige-3-varietes-en-1", "Pommier 5 variétes anciennes: Croque de l'Ain",
                  "pommier-2-varietes-anciennes-cusset-la-nationale-gobelet-sur-franc-p114487"):
            self.assertIsNotNone(M.est_ecarte(t), t)
        for t in ("oliviers-varietes-de-production", "Acer palmatum nain : C10L - Variétés variables", "ficus-benjamina-figuier-pleureur-3-varietes",
                  "Clématite integrifolia SAPHYRA Duo Rose 'Cleminov29'", "Peperomia Duo Rosso", "Pommier, 3 variétés anciennes au choix"):
            self.assertIsNone(M.est_ecarte(t), t)

    def test_terreau(self):
        for t in ("Ficus avec mélange de terreau offert", "Mélange pour terreau", "Pothos et son terreau en mélange",
                  "Orchidée et son cache-pot assorti", "3 cactus et pots assortis"):
            self.assertIsNone(M.est_ecarte(t), t)

    def test_autres_gardes(self):
        for t in ("Hortensia tricolore", "Hibiscus tricolore sur tige", "Galïeul ou Gladiolus Tricolore", "Camélia bicolore",
                  "Osmanthe à feuilles variables", "Monstera Deliciosa Variegata", "Ciste - Cistus varius", "", None):
            self.assertIsNone(M.est_ecarte(t), t)


if __name__ == "__main__":
    unittest.main()
