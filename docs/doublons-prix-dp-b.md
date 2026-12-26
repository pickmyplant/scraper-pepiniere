# Un même produit à deux prix : lot dp-b (24/12/2026)

283 offres de 19 pépinières (toutes sauf Le Jardin de Pascal et Aatreeshop), comptées avec la même clé que `scripts/comparateur-suivi.mjs`
du dépôt pickmyplant. Vérifié en rejouant les adaptateurs sur les vraies pages du 24/12/2026. Tests : `tests/test_doublons_prix_b.py`.

| | Offres |
|---|---|
| Réglées par les corrections de ce lot (9 adaptateurs) | 48 |
| Déjà réglées par `claude/qualite-offres-publication-1` (Ripaud 12, Pic Vert 13, Meilland 10, Jardinerie.fr 8) | 43 |
| Déjà réglées par le code du 22/12, visibles au prochain relevé | 19 |
| Réglées par ses colonnes « Circonférence du tronc » et « Âge » | 137 |
| Restent : la page ne dit pas la différence | 36 |

Cette branche part de `claude/qualite-offres-publication-1` (5dd054e, fusionnée ici) : pour les quatre adaptateurs communs, sa version est gardée
telle quelle. Rien de tout cela n'est réglé dans le comparateur avant la mise en service décrite dans `docs/doublons-prix-a.md` (lot dp-a).

## Par pépinière

| Pépinière | Offres | Cause | Correction | Reste |
|---|---|---|---|---|
| Pépinières Jabouin | 71 | Figuiers de 1 à 6 ans, même pot | Âge déjà dans Notes (« Âge : 3 ans ») : colonne Âge | 0 |
| Jardin Tropic | 70 | 54 : tour du tronc. 14 : hauteur du tronc des palmiers, 2e tronc, « multi troncs », « exemplaire unique » | 54 : déjà dans Notes, colonne Circonférence. 14 : ajouté à « Hauteur ou forme » | 2 |
| Plantes Avenue | 20 | 12 : Label Rouge. 8 : boîtes de 5 ou 10 mètres, sachet économique | « Gobelet, Label Rouge » ; les graines étaient réglées le 22/12 | 0 |
| Le Jardin du Pic Vert | 17 | Palmettes non lues, « Racines nues en motte » lu « Racines nues », « pour 10 m² » non lu | Forme, contenant « Racines nues en motte », contenant « Sachet de graines pour 10 m² » | 4 |
| Meilland Richardier | 12 | « Racines nues en motte » ; gobelet et demi-tige de même hauteur | Contenant ; forme ajoutée à la hauteur | 2 |
| Ripaud Pépinières | 12 | Force du scion et de la tige palissée, diamètre de la boule non lus | « Scion, circonférence 10-12 cm », « Boule, diamètre 60-70 cm » | 0 |
| Promesse de Fleurs | 11 | 2 : tour du tronc. 2 : racines nues en motte. 5 : collections de variétés | Colonne Circonférence ; le reste réglé le 22/12 (les collections ne sont plus relevées) | 2 |
| Pépinières Rouxel | 10 | 8 : tour du tronc. 2 : hauteur du tronc | Colonne Circonférence ; « Tige, tronc 120 cm » | 0 |
| Bakker, Willemse | 10 + 10 | « Le pot / 9cm » et « Le pot / 9cm #1 » | Aucune | 20 |
| Jardinerie.fr | 8 | Tour du tronc lu comme une hauteur ; XXL non lu | « Tronc 150 cm, circonférence 4-6 cm » ; « 20-40 cm, XXL » | 0 |
| La Maison du Bananier | 8 | « Pot de 3 litres - sur commande » | Contenant « Pot 3 L, sur commande » | 2 |
| Plantes Heijnen | 6 | Dimension du palissage, écrite seulement dans la liste des formats | « palissage 150 x 120 cm » | 4 |
| Le Jardin des Gazelles | 4 | Codes « G9 20/+ » et « C3 40/+ » non lus | « Godet 9 cm », « Pot 3 L », « 40+ cm » | 0 |
| La Pépinière des Fruitiers | 4 | « 1 à 2 branches », « 3 à 5 branches » non lus | Ajouté à « Hauteur ou forme » | 0 |
| Planfor | 4 | Autre espèce ou autre variété sur la même page | Réglé le 22/12 | 0 |
| Pépinière Jardin Forêt | 2 | Asiminier de 1 ou 2 ans | Âge déjà dans Notes : colonne Âge | 0 |
| Penty Fruits | 2 | Avec ou sans le pot | Contenant « Pot 1 L, vendu sans le pot » | 0 |
| Roué Pépinières | 2 | Hauteur du tronc non lue | « tronc 30-40 cm » | 0 |

## Restent (36 offres) : rien sur la page ne dit la différence

Décidé le 26/12/2026 : seule la moins chère est gardée (`core/doublons_prix.py`).

- Bakker et Willemse (20) : lippia, pivoine 'Félix Crousse', rosier 'Red Leonardo da Vinci', hémérocalle 'Stella de Oro', astilbe 'Fanal'. Seul « #1 » change.
- Le Jardin du Pic Vert (4) : pommier 'Reine des Reinettes' et cerisier 'Cœur de Pigeon', deux gobelets de 140-160 cm au même texte.
- Plantes Heijnen (4) : cerisier 'Autumnalis', circonférence 10-12 et 12-14 cm. Même tronc, même hauteur, même texte.
- Meilland (2) et Promesse de Fleurs (2) : verveine citronnelle, deux « Godet de 8/9 cm ».
- Jardin Tropic (2) : oranger, pot de 180 L, 200-250 cm, tronc de 60/70 cm, à 812,13 et 973,47 €.
- La Maison du Bananier (2) : bananier 'Orinoco', deux « Pot de 2 litres ».

## Circonférence et âge

Les adaptateurs du lot les écrivent déjà dans Notes ; `circonference_de` et `age_de` (`core/formatting.py`) les mettent dans leurs colonnes.
Les 137 offres ont été comptées avec ces deux fonctions : toutes sont distinguées.

## Choix faits

- La précision n'est écrite que sur les formats qui se ressemblent (même page, même pot, même taille, prix différents), dans les adaptateurs Heijnen, Jardin
  Tropic, Rouxel, Plantes Avenue, Roué, Pépinière des Fruitiers, Penty Fruits et La Maison du Bananier. Ailleurs le libellé, donc l'historique des prix, ne
  change pas. Un format en rupture compte aussi, pour que le libellé ne change pas avec le stock. Gazelles : 4 libellés changent, les 4 à deux prix.
- Jardin Tropic : « fût 225-250 cm », « 2e fût 10-50 cm », « multitroncs », et non « tronc » : avec ce mot, le site ne lit plus la hauteur de la plante.
  Contrôlé avec `PMP.taille` et `PMP.hautCm` de `site/js/pmp-common.js`.
- Phacélie du Pic Vert : la page dit « pour 10 m² », sans écrire « graines ». `publication-1` note « Sachet de graines pour 10 m² » : gardé.
- Meilland : `publication-1` ajoutait la forme aux 111 offres qui ont une forme et une hauteur, pour 2 offres à deux prix. Limité ici aux formats qui se
  ressemblent (accord de la coordination, 24/12) ; ailleurs la forme reste dans Notes. Son test passe sans changement.
