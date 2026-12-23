# Couleurs notées comme variétés (22/12/2026)

Chantier « Qualité des offres du comparateur ». Rien n'est en service tant que la colonne « Couleur » n'existe pas.

## Règle (décision du propriétaire, plante par plante)
1. La RHS accepte le nom : vraie variété. 2. Elle le donne comme synonyme d'un nom accepté : rattaché à ce nom.
3. Elle ne tranche pas (absent, « Unresolved », « Not established ») : autre source officielle (Kew, catalogue européen, registre).
4. Aucune source ne l'accepte : « Espèce type », couleur à part, nom du vendeur dans Notes (« Couleur : Blanc ; Vendu sous : Alba »).
En cas de désaccord, la RHS l'emporte sur Kew. Un site de vendeur n'est pas une preuve.
Nom accepté sous l'espèce d'une autre fiche : l'offre va dans cette fiche, sous le nom accepté (« autre fiche ») ; espèce sans fiche chez nous,
ou plus qu'une couleur (« Green Ball ») : nom vendu gardé (« nom gardé »). Nom « misapplied » ou « ambig. » à la RHS : espèce type + couleur.

## Outils
- `data/couleurs_varietes.csv` : une ligne par couple (ID, nom vendu), lue par `outils/corriger_offres.py` (`core/couleurs.py`).
  Accords latins réunis (Alba, Albus, Album) ; « Rosea » (latin) reste distinct de « Rose ».
- Couple absent de la liste : jamais décidé, nom du vendeur gardé, « Couleur à vérifier » dans Notes et dans le résumé du relevé.
- `python outils/verifier_couleurs.py verifier <couples.csv> --plantes <csv> --ecrire` : plans de site de la RHS (tous les noms),
  fiches utiles seulement, fichier public WCVP de Kew (POWO refuse les robots). Cache dans `cache/`, arrêt sur 403, 405, 429, 503.
- Formes et supports seuls (Tuteur, Tronc, Panier…) : dans « Hauteur ou forme » (« 50-60 cm, Tuteur »).

## Colonne « Couleur » (W), à faire après U « Circonférence du tronc » et V « Âge »
Sans elle, deux couleurs d'une même espèce type au même format passent pour deux prix de la même offre.
- Relevés : `COLONNES` et `Offre.couleur` dans `core/formatting.py` (lue dans Notes par `couleurs.couleur_notee`) ; `NB_COLONNES` et clé des
  lots dans `core/lots.py` ; clé de `core/baisses.py` ; clé de `noter_references` ; `corriger_offres.py` écrit la colonne au lieu de la note.
- Import (`outils/import_releve.gs`) : « Couleur » à la fin de `COLONNES`, un cran de plus dans la liste des en-têtes acceptés (relevés
  d'avant toujours importables), titre en W1, fichier recollé. « Appliquer des corrections » : clé et écriture de la couleur.
- Site (dépôt `pickmyplant`) : `scripts/export.mjs` (clé d'historique), `scripts/taille-offre.mjs` ou un module voisin,
  `scripts/comparateur-suivi.mjs` (doublons, « plusieurs prix sans taille »), `scripts/offres-deplacees.mjs`, `scripts/build-pages.mjs`
  (nouvelle case [18] de l'offre), `site/js/pmp-common.js` (`offreCle`, `offreTrouve`), `comparateur.js`, `projet.js` et
  `scripts/prix-pages.mjs` (affichage ; un prix « dès » par couleur).

## Historique des prix
La clé de `historique/prix.json` contient la variété : « blanc » devient « f. alba » ou « espece type ». Sans reprise, l'offre perd son
passé, et une clé « espece type » déjà utilisée peut recevoir le prix d'une autre offre (fausse baisse). À prévoir dans `reprendrePasse` :
- mettre la couleur dans la clé (comme le tronc et l'âge) avant le premier relevé corrigé ;
- renommer la clé quand la page, la pépinière, le contenant, la taille et la devise sont les mêmes, que l'ancienne clé a disparu et qu'une
  seule offre correspond (sinon par le prix) ; en cas de doute, nouveau passé marqué « ne se compare pas » ;
- même chose dans `core/baisses.py` : comparer aussi avec l'ancien nom (« Vendu sous »).

## À faire après la mise en service : noms coupés
`nettoyer` (`outils/corriger_offres.py`) retire un par un, en tête du nom, les mots des autres noms communs de la plante (« Blue Maid » donnait
« Maid », houx bleu) et les mots de forme n'importe où (« Boule d'Or »). Les noms connus sont protégés par les règles « entier: » de
`data/corrections_varietes.txt` ; un nouveau nom du même genre serait encore coupé. Vrai remède : ne retirer un nom commun que s'il est cité en
entier. Beaucoup de lignes changeraient (« Bigarreau », « Nain », « de table » sont retirés exprès) : à mesurer sur tous les relevés.
