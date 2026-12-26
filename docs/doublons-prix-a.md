# Un même produit à deux prix : lot dp-a (24/12/2026)

Le Jardin de Pascal, Aatreeshop, et les colonnes « Circonférence du tronc » et « Âge ».

## En bref
La correction était déjà écrite, mais pas en service : elle est sur `claude/qualite-offres-publication-1` (5dd054e), jamais publiée sur la
branche commune. Ce lot la reprend telle quelle (fusion), la mesure sur les offres du 22 et du 23/12 et ajoute des tests sur vraies pages.
Aucun adaptateur ni code commun n'est changé en plus.

| Pépinière | À deux prix | Réglées par les colonnes | Réglées par la forme ou la taille (pages lues) | Rien ne les distingue | Pages non lues |
|---|---|---|---|---|---|
| Aatreeshop | 402 | 402 | – | 0 | 0 |
| Le Jardin de Pascal | 648 | 503 | 69 | 25 | 51 |

Contrôle avec `scripts/comparateur-suivi.mjs` du site, colonnes remplies d'après les Notes actuelles de ces deux pépinières : 1 333 -> 428
offres au total, Aatreeshop 402 -> 0, Pascal 648 -> 145. Ces 145 dépendent de la forme : 94 contrôlées sur 17 pages, 51 (23 pages) non lues.

## Causes
- **Aatreeshop** : même forme à 2 et à 3 ans (« Gobelet, 2 ans » 25,50 €, « Gobelet, 3 ans » 28,50 €). L'âge n'était que dans Notes ; il va en « Âge ».
- **Pascal, circonférence** : même pot, même hauteur de tronc, troncs de 12-14 ou 14-16 cm. Elle n'était que dans Notes ; elle va dans sa colonne.
- **Pascal, forme** : spirale, pompons, bonsaï, cépée, diamètre d'une boule ou d'une tête, largeur d'un buisson n'étaient pas relevés. Ils vont
  dans « Hauteur ou forme » (`hauteur_forme`, commits fe52acc, 9ada220 et 06df50a).
- **Pascal, libellés identiques** : le site écrit deux fois exactement le même format, à deux prix, les deux en vente. Sur quatre pages de
  déclinaison ouvertes (Lagerstroemia 'Margaux', érable 'Seiryu'), référence, photo et stock sont les mêmes. Rien n'est inventé : la référence
  de la déclinaison va dans Notes (« Réf. 36856 »), et le contrôle du site les signale toujours.

## Les deux colonnes : où en est-on
- Site : prêt (affichage, clé d'historique, contrôle, pépinières « en attente » de `bascules-prix.json`, sur `main`).
- Relevé et import : prêts dans `publication-1`, avec la colonne « Couleur ». Le relevé remplit les colonnes d'après Notes.
- Sheet : l'onglet Offres s'arrête toujours à T (lu en direct le 24/12/2026).

Solution la plus simple : mettre en service ce qui est prêt, dans cet ordre.
1. Offres : écrire « Circonférence du tronc » en U1, « Âge » en V1, « Couleur » en W1.
2. Recoller `outils/import_releve.gs` (version de cette branche) dans Extensions > Apps Script. Il accepte aussi les anciens relevés.
   Si un titre manque, il n'importe rien et n'efface rien, puis repart seul une fois le titre corrigé.
3. Publier `publication-1` (ou cette branche, qui la contient) sur la branche commune ; ses changements de `actualiser.yml` sont aussi à recopier sur `main`.
4. Les doublons partent au relevé suivant de chaque pépinière.

Publier avant l'étape 2 bloquerait les nouveaux relevés : l'ancien script refuse leur en-tête à 23 colonnes.
Écarté : mettre circonférence et âge dans « Hauteur ou forme ». Pas de changement de la Sheet, mais contraire à la décision du 22/12.

## Libellés identiques trouvés sur les 17 pages lues (à trancher)
Griottier 'Montmorency' (4 formats), poiriers 'Beurré Hardy', 'Conférence', 'Doyenné du Comice', 'Williams Rouge' (89,21 € et 128 €), chêne-liège
(2 formats), Albizia 'Ombrella', Lagerstroemia 'Margaux', érable 'Seiryu' (199,50 € et 402,50 €).
Question : garder les deux prix, ou seulement le moins cher ? Avis : le moins cher, l'autre prix écrit dans Notes, car le client peut
l'acheter et la page ne justifie pas l'écart.
Décidé le 26/12/2026 : seulement le moins cher (`core/doublons_prix.py`, pour toutes les pépinières) ; l'autre prix est dans le journal du relevé, pas dans Notes.

## Tests
`tests/test_doublons_prix_a.py`, pages réduites au titre et aux formats dans `tests/pages/`.
