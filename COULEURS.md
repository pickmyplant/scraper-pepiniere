# Couleurs notées comme variétés (22/12/2026)

Chantier « Qualité des offres du comparateur ». Relevés et import prêts (branche `claude/qualite-offres-trois-colonnes`) ; reste le site
et la reprise de l'historique, à faire avant la mise en service.

## Règle (décision du propriétaire, plante par plante)
1. La RHS accepte le nom : vraie variété. 2. Elle le donne comme synonyme d'un nom accepté : rattaché à ce nom.
3. Elle ne tranche pas (absent, « Unresolved », « Not established ») : autre source officielle (Kew, catalogue européen, registre).
4. Aucune source ne l'accepte : « Espèce type », couleur à part, nom du vendeur dans Notes (« Vendu sous : Alba »).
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

## Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge »
- Remplie seulement par `outils/corriger_offres.py`, quand la Variété devient « Espèce type » (« Blanc », « Rouge, fleurs simples »). Vide pour
  une vraie variété. La note « Couleur : jaune » de Jardin Tropic ou d'Arborescence décrit la plante : elle reste dans Notes.
- `outils/import_releve.gs` (23 colonnes) : relevés de 16 à 23 colonnes acceptés ; si un titre de la ligne 1 d'Offres n'est pas le bon, rien n'est lu,
  effacé ni noté, un message le dit à l'ouverture de la Sheet, et l'import repart seul dans les 10 minutes après la correction.

## Clés de rapprochement du scraper (faites)
`lien nu` = lien sans `?…`, `#…` ni `/` final. En gras, ce qui est ajouté.
- Doublon dans un relevé : (ID, lien, variété, prix, contenant, disponibilité, hauteur, **tronc, âge, couleur, ligne déplacée ou non**).
- Lots (`core/lots.py`) : (ID, lien nu, contenant, hauteur, variété, devise, **tronc, âge, couleur**).
- Baisses (`core/baisses.py`) : (ID, lien nu, contenant, hauteur, variété, **tronc, âge, couleur**) ; le relevé précédent est aussi retrouvé par
  son nom de vendeur (« Vendu sous : Alba »), car l'adaptateur redonne « Alba » avant la correction.
- Offre déplacée déjà dans la fiche d'arrivée : (ID, pépinière, lien entier, variété, contenant, hauteur, tronc, âge, couleur, vendu par lot,
  expédié de) ; même prix : retirée ; autre prix : gardée, « Autre prix dans la fiche P583 : 12,50 » dans Notes.

## Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`)
Clé avant : `ID|pépinière|variété|contenant|taille|devise|page`, puis `|#2`, `|#3`. Variété, contenant et taille passent par `cle()`
(minuscules, sans accents) ; la taille contient déjà le tronc et l'âge.
Clé après, proposée : la même, avec la couleur dans le 3e morceau quand la colonne W est remplie : `cle(variété) + ", " + cle(couleur)`.
| Offre | Avant | Après |
|---|---|---|
| Liatris « Alba », espèce type, blanc | `P1355\|Plantes Heijnen\|blanc\|pot\|\|EUR\|/plume-du-kansas-…` | `P1355\|Plantes Heijnen\|espece type, blanc\|pot\|\|EUR\|/plume-du-kansas-…` |
| Petite pervenche « Alba » | `P865\|Plantes Heijnen\|blanc\|…` | `P865\|Plantes Heijnen\|f. alba\|…` |
| Laurier-rose « Rouge simple » | `P084\|…\|rouge\|…` | `P084\|…\|espece type, rouge, fleurs simples\|…` |
| Forme ou support (« Tuteur », 50-60 cm) | `P413\|…\|tuteur\|\|50-60 cm\|…` | `P413\|…\|espece type\|\|50-60 cm, tuteur\|…` |
| Offre déplacée (agapanthe 'Queen Mum') | `P063\|…\|queen mum\|…` | `P583\|…\|queen mum\|…` |

Reprise : l'ancienne variété est lisible dans l'export précédent (même page, contenant, devise). Renommer la clé si l'ancienne a disparu et
qu'une seule offre correspond, sinon par le dernier prix ; en cas de doute, nouveau passé qui ne se compare pas. Pour une offre déplacée, chercher aussi
sous l'ID de « Déplacé depuis Pxxx » ; si elle a été retirée (doublon), le passé de la fiche d'arrivée suffit.
Environ 1 230 clés changent (derniers relevés du 22/12/2026). Même chose pour « offre choisie » (`offreCle`, `offreTrouve`).
À toucher aussi : `comparateur-suivi.mjs` (doublons, « plusieurs prix sans taille »), `offres-deplacees.mjs`, `build-pages.mjs`, `prix-pages.mjs`,
`pmp-common.js`, `comparateur.js`, `projet.js` (affichage, un prix par couleur).

## À faire après la mise en service : noms coupés
`nettoyer` (`outils/corriger_offres.py`) retire un par un, en tête du nom, les mots des autres noms communs de la plante (« Blue Maid » donnait
« Maid », houx bleu) et les mots de forme n'importe où (« Boule d'Or »). Les noms connus sont protégés par les règles « entier: » de
`data/corrections_varietes.txt` ; un nouveau nom du même genre serait encore coupé. Vrai remède : ne retirer un nom commun que s'il est cité en
entier. Beaucoup de lignes changeraient (« Bigarreau », « Nain », « de table » sont retirés exprès) : à mesurer sur tous les relevés.
