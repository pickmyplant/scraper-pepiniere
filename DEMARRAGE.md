# Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README)

Ne lire PASSATION.md ou le README qu'en cas de doute précis (format des colonnes, décisions, historique).

## Règles essentielles
- Seulement le dépôt `pickmyplant/scraper-pepiniere`, sur sa propre branche (Claude A : `claude/vibrant-keller-jibr76`).
- Rien de secret ou de personnel dans les commits.
- robots.txt respecté, une requête à la fois ; sur 403, 405 ou captcha : arrêt et on prévient, sans contourner. Sur 429 ou 503 (15/12/2026) : pauses de 5 puis 15 min (ou `Retry-After`) et nouvel essai de la même page ; si le refus persiste, code 3 : le relevé automatique reporte le lot à l'étape suivante (reprise après 30 min) et ne le déclare « Échec » qu'au second refus. Botanic et Promesse de Fleurs sont relevés à 6-9 s. Un lot refusé (code 3) est réessayé dans le même job après 30 min s'il reste du temps.
- Bilan et relance (16/12/2026) : à la fin d'un run « Actualiser les offres », le résumé du run (job `bilan`, `outils/bilan_run.py`) donne les lots réussis, les lots à relancer avec la cause et la ligne à coller dans « Pépinières à relever » (`botanic:9,11 aquastore:2`) pour ne refaire que ces lots (nouveaux relevés à la date du jour). Ces changements de `actualiser.yml` et `etape.yml` ne jouent que s'ils sont aussi sur `main`. Import dans la Sheet (15/12/2026) : `outils/import_releve.gs` importe maintenant par lots de 25 relevés, toutes les 10 min (menu Relevés > Activer l'import automatique après avoir recollé le fichier dans Apps Script) ; la liste `releves/a_importer.txt` garde 2000 relevés (600 en faisaient perdre 134 sur un run complet).
- **Jamais d'écriture dans l'onglet Offres** (ni avec le connecteur) : l'utilisatrice importe elle-même avec Relevés > Importer un relevé (confirmé le 08/11/2026).
- Questions à trancher : une ligne dans l'onglet Remarques de la BDD (« Qui fait le travail » = « Ugo (à trancher) »), sans décider seul.

## État
- Coordination (15/12/2026) : `COORDINATION.md` (Sheet de coordination archivée ; le bouton d'import n'y écrit plus, `outils/import_releve.gs` à recoller). Avancement : `ls adapters/`, `releves/` et l'onglet Relevés de la BDD.
- Adaptateurs : un fichier par pépinière dans `adapters/` (`NOM`, `MISE_EN_SERVICE`, `PREFIXE` en tête ; liste :
  `ls adapters/`, préfixes pris : `grep -h '^PREFIXE' adapters/*.py`). Truffaut (TRU) : Truffaut + Arborix + Bloomique en un seul relevé.
- Frais de port (23/11/2026) : colonne J d'Offres = port du relevé (offre achetée seule), écrit par le bouton d'import ; J1 = simple en-tête (plus de formule). Règles complètes par pépinière : onglet Livraison de la BDD.
- Botanic (20/11/2026) : une plante livrée par un fournisseur est notée « Botanic - <fournisseur> » dans Pépinière (frais de port
  à part dans l'onglet Livraison de la BDD) ; le bouton d'import remplace ces lignes avec le relevé Botanic. Nouveau fournisseur :
  lui ajouter une ligne dans les onglets Pépinières et Livraison de la BDD.
- Truffaut (23/11/2026) : même principe pour la marketplace : « Truffaut - Arborix » et « Truffaut - Bloomique » (port offert,
  lignes dans Pépinières et Livraison) ; port par offre dans l'adaptateur (7,90 / 4,90 / offert dès 500 € pour Truffaut).
- Plantes Avenue (20/11/2026) : colonne R « Expédié de » d'Offres (relevés à 18 colonnes), remplie par l'adaptateur avec le lieu
  de la fiche (« Angers (49) », « Orleans (45) »… : `manufacturer_name` de la page) ; le site compte un port par lieu. Vide pour les
  autres pépinières. Le bouton d'import accepte toujours les relevés à 16 ou 17 colonnes. Après changement de
  `outils/import_releve.gs`, le recoller dans la Sheet (Extensions > Apps Script).
- Quantité et type de produit (20/12/2026, décision du propriétaire) : colonnes S « Quantité » (« 100 graines », « 10 g », vide si la page ne la donne pas ; jamais devinée) et T « Type de produit » (« Plants », « Graines », « Bulbes, racines et lots ») d'Offres, relevés à 20 colonnes. Calcul central dans `core/formatting.py` (`type_produit_de`, `quantite_de`, appelés par `Offre.ligne()`) ; Bakker, Willemse et Promesse de Fleurs lisent aussi la déclinaison. Vérifié en direct sur Alsagarden (38 sachets sur 38 avec quantité) ; Bakker, Willemse, Ferme de Sainte Marthe inaccessibles depuis la session du 20/12 (à contrôler avec `outils/lot.sh`). Avant le prochain import : ajouter « Quantité » en S1 et « Type de produit » en T1 de l'onglet Offres, puis recoller `outils/import_releve.gs`. Les anciens relevés (16 à 19 colonnes) restent importables.
- Circonférence du tronc et âge (22/12/2026, décision du propriétaire) : colonnes U « Circonférence du tronc » (« 12-14 cm », « 1 m ») et V « Âge » (« 2 ans », « 3 ou 4 ans ») d'Offres, relevés à 23 colonnes avec « Couleur » (W). Calcul central dans `core/formatting.py` (`circonference_de`, `age_de`, appelés par `Offre.ligne()`) d'après Notes, puis « Hauteur ou forme » ; vides si la page ne le dit pas ; la hauteur du tronc reste dans « Hauteur ou forme ». Un adaptateur n'a qu'à noter « Circonférence du tronc 12/14 cm » ou « Âge : 2 ans » dans Notes. Lots, doublons et baisses distinguent les offres par ces colonnes. Titres en U1, V1 et W1 (« Couleur »), puis recoller `outils/import_releve.gs` : une seule fois pour les trois. Les anciens relevés (16 à 22 colonnes) restent importables ; titres faux : rien n'est importé ni effacé, l'import automatique repart seul une fois corrigés.
- Couleurs notées comme variétés (22/12/2026, règle du propriétaire, pas encore en service) : `data/couleurs_varietes.csv`, une décision vérifiée (RHS, puis Kew) par plante et nom vendu ; règle, outils, colonne « Couleur » (W) et clés : `COULEURS.md`.
- Promesse de Fleurs : Claude B seulement. Mes Arbustes : abandonné (Cloudflare). Biotop (biotop-aromatiques.com) : écarté le 13/12/2026 (catalogue de gros sans boutique, tarifs 2024 pas à jour).
- Arborescence, décisions : prix en MAD sans conversion ; tout format vendu = « En stock » (stock non affiché, mention dans Notes) ;
  une fiche « Genre a / b » (deux espèces) est gardée pour les deux plantes.

## Branche commune
Chaque conversation travaille sur sa propre branche, mais publie sur `claude/vibrant-keller-jibr76` :
`outils/lot.sh` le fait tout seul (via `outils/publier.sh`). Pour tout autre travail (nouvel adaptateur, correction),
lancer `outils/publier.sh` après le commit. Ainsi chaque nouvelle conversation a tous les adaptateurs.

## Nouvelle pépinière
Parcours complet (15/12/2026) : compétence `.claude/skills/nouvel-adaptateur/SKILL.md` (étude et rapport, feu vert,
adaptateur, onglets Pépinières et Livraison de la BDD, essai sur GitHub, rodage, validation). En bref :
1. Étude du site (robots.txt, sitemap, plateforme, API, frais de port, affiliation) : rapport, attendre le feu vert.
2. Un seul fichier `adapters/<nom>.py` (`NOM`, `MISE_EN_SERVICE = "essai"`, `PREFIXE`, classe `Adaptateur`),
   d'après l'adaptateur de référence de la plateforme ; `data/essai/<nom>.txt` (≈ 10 plantes que le site vend).
3. Lignes Pépinières et Livraison dans la BDD, ligne Journal.
4. Mise en service progressive, lue par `actualiser.yml` et `outils/actualiser.sh` : `essai` (seulement la case
   « Essai » du workflow, relevé `<PREFIXE>-<date>-ESSAI` publié mais non importé, verdict GitHub accepté ou refusé
   dans le résumé du run) -> `rodage` (le run ne relève que le lot 1) -> `auto` (toute la BDD, sur accord de l'utilisatrice).

## Faire un lot (5 étapes)
1. Vérifier que personne d'autre ne relève ce site en ce moment (`COORDINATION.md`, « Éviter de travailler à deux sur le même site »).
2. Extraire le lot sans le lire : `python outils/extraire_lot.py P082 P120` (onglet Export de la BDD publié en CSV, lien dans `BDD_EXPORT_URL`). Secours : lire seulement `Export!A<n>:G<m>` avec le connecteur (une ligne par plante, déjà jointe). Ne jamais afficher la colonne Variétés en entier : elle est très longue.
3. Une seule commande, qui lance le relevé, affiche le résumé, fait le commit et le push :
   ```bash
   outils/lot.sh PLF-AAAA-MM-JJ-A5 data/plantes_<lot>.csv
   ```
4. Ne regarder que les cas « À vérifier » du résumé ; sur arrêt (code 2), prévenir.
5. Terminer la réponse par la ligne « Identifiant à importer : <ID> » (sans parenthèses ; le bouton trouve la branche tout seul). Identifiant unique : `ls releves/ | grep '^<PREFIXE>-<date>'` sur la branche commune donne le dernier numéro utilisé.

## Corriger les variétés de l'onglet Offres (sans écrire dans Offres)
1. `python outils/corriger_offres.py CORR-AAAA-MM-JJ-A1` : lit les onglets publiés (Offres, Export), nettoie la colonne Variété
   (formes, tailles, cache-pots, nom d'espèce répété), relie aux variétés de Fiches et écrit `corrections/<ID>*.tsv`.
   Synonymes, fiches mal rangées et erreurs : `data/corrections_varietes.txt` (une ligne par règle).
   Règle « lien:bout » (21/11/2026) : toute décision (déplacement >P123:Nom, variété, =ET, =SUPPR), prioritaire sur la variété ;
   sert quand la variété relevée est fausse (ex. épinettes blanches rangées en Épicéa du Colorado 'Glauca' -> P613).
   **Toute correction d'Offres doit aussi empêcher l'erreur au prochain relevé** (consigne de l'utilisatrice, 04/12/2026) :
   nom latin faux sur le site d'une pépinière (cerisiers doux écrits Prunus cerasus…) -> une ligne dans `data/hors_plante.csv`,
   lue par tous les adaptateurs (`M.latin_sur_fiche(..., url=, titre=)`), par run.py (filet) et par corriger_offres.py ;
   erreur de lecture propre à un site -> corriger `adapters/<nom>.py`.
   Autre espèce rapprochée par la variété (10/12/2026, remarque 190 : Cornus mas 'Aurea' sous Cornus alba 'Aurea') :
   `M.autre_espece` refuse le produit quand le texte nomme l'espèce d'une autre fiche de la BDD (`data/especes_bdd.csv`,
   réécrit par `extraire_lot.py`) et qu'une variété la relie ; tests : `python -m unittest tests.test_autre_espece`.
   Nom latin à 1 ou 2 lettres près (22/12/2026) : `M.latin_approche` garde les fautes de frappe (« Olea europea ») mais refuse
   l'espèce exacte d'une autre fiche (« Prunus serrulata » pour Prunus serrula) ; tests : `tests.test_latin_approche`.
   Autre genre (22/12/2026) : `M.autre_genre` refuse un titre qui commence par le nom français d'un autre genre (« Pommier Winter
   Banana » pour le bananier), sauf nom composé (« Vigne vierge », « Laitue d'eau ») ; tests : `tests.test_autre_genre`.
   Nouvelle fiche : `NOUVELLES` (et `COMPLEMENTS` : autres noms, synonymes) en tête de `corriger_offres.py` ; colonnes 6-7 de `<ID>_plantes.tsv`.
2. `python outils/decrire_varietes.py <ID> <cache.json>` : une page vendeur par variété absente de Fiches, pour le petit texte et la source
   (`corrections/<ID>_onglet_varietes.tsv`, aux colonnes de l'onglet Variétés). Depuis le 07/12/2026 (chantier « Variétés cherchables »
   de PickmyPlant), chaque variété est une ligne de l'onglet Variétés de la BDD ; la colonne Variétés de Fiches ne reçoit plus rien.
   Le scraper lit toujours les variétés dans la colonne G de l'onglet Export, qui reprend maintenant aussi l'onglet Variétés.
3. Commit, `outils/publier.sh`, puis l'utilisatrice clique dans la BDD : Relevés > Appliquer des corrections d'offres…,
   puis Relevés > Ajouter des variétés aux fiches… (même identifiant ; ajoute les lignes à la fin de l'onglet Variétés,
   après avoir recollé `outils/import_releve.gs` dans l'Apps Script de la BDD depuis le 07/12/2026). Ne lire que `corrections/<ID>_resume.txt`.

## Actualisation automatique (prix, stocks), sans Claude
- `.github/workflows/actualiser.yml` : le 1er et le 15 du mois, `outils/actualiser.sh <pépinière>` pour chaque adaptateur (relevé complet
  par lots de 100 plantes, un relevé par lot `<PREFIXE>-<date>-AUTO-L<n>`, variétés nettoyées), puis un commit sur la branche commune
  et la liste `releves/a_importer.txt`. Lot raté (listé dans le résumé de la tâche GitHub) : le relancer avec `outils/lot.sh` et le même identifiant (ajouté seul à `releves/a_importer.txt`, donc importé automatiquement).
  Garde-fous : 100 formats par produit, 1000 fiches par plante (`config.py`).
- Étapes (02/12/2026) : chaque site est relevé en étapes successives de 5 h 30 au plus (`.github/workflows/etape.yml`,
  9 étapes) : quand le temps manque, `actualiser.sh` ne lance plus de lot (`TEMPS_MAX_S`) et l'étape suivante reprend les lots
  restants (mêmes identifiants, date du début du run). Parties parallèles (liste PARTIES) : botanic, promessedefleurs, heijnen.
- Sites qui refusent les serveurs de GitHub (liste MAC : verdiagarden, truffaut, croux, gammvert) : hors du run automatique, relevés par le Mac
  de l'utilisatrice avec le workflow « Actualiser les offres (Mac) » (`actualiser_mac.yml`), lancé à la main dans la journée,
  un site après l'autre, chaque lot publié dès qu'il est fini. Pause : Cancel, puis relancer en cochant « Reprendre » (lots déjà publiés sautés). Robots.txt refusé (405 de Truffaut…) = site bloqué, relevé « Échec ».
- Les fichiers de workflow doivent être sur `main` pour être pris en compte (les y recopier après changement).
- La Sheet importe seule les relevés de cette liste (menu Relevés > Activer l'import automatique).
- `outils/lot.sh` nettoie aussi les variétés de chaque relevé manuel (`corriger_offres.py --releve`).
- Lots (colonne Q « Lot » d'Offres, 19/11/2026) : l'adaptateur note seulement « lot de N » dans Notes avec le prix du lot ;
  `core/lots.py` (appelé à l'export) regroupe : lot doublant une ligne à l'unité → reporté dans ses Notes ; vendu seulement
  par lot → Prix d'un plant, Lot = « N ; prix du lot » (plus petit lot), détail dans Notes. Relevés à 17 colonnes.
- Garde-fou (02/12/2026, `core/baisses.py`, appelé par `run.py`) : prix à l'unité en baisse de plus de moitié depuis le dernier
  relevé de la pépinière (releves/<PREFIXE>-*.tsv) -> page relue par un second adaptateur, résultat noté dans Notes (« Baisse de plus de moitié… »).
  Jardin Tropic : « Par 14/15cm », « Péri 50/60 » = circonférence, « N pieds » = même pot ; lot (22/12/2026) = « lot de N », « 24X … », « … - 12 plantes », « … - 2 pièces » (titre, sinon adresse) ; JDP : option grisée = Rupture.
- Même offre à deux prix (26/12/2026, décision du propriétaire, `core/doublons_prix.py`, appelé par `run.py`) : même lien et mêmes champs publiés, seul
  le prix change -> la moins chère est gardée. Dans Notes, « Réf. … », prix barré et prix dégressifs ne comptent pas. Une offre disponible l'emporte sur une
  rupture ; prix vide jamais comparé. Offres retirées : journal du relevé, `_anomalies.tsv` et Remarques. Une vraie différence y apparaît ? La faire lire par l'adaptateur.
- Panne silencieuse (23/12/2026, `core/chutes.py`, appelé par `run.py`) : si au moins 3 plantes, et plus de la moitié de celles qui avaient des
  offres, n'en ont plus aucune depuis leur dernier relevé, ces plantes sont retirées du relevé (l'import garde leurs anciennes offres), qui devient « Partiel »
  avec « Panne probable… » dans Erreurs. Vraie disparition, vue sur le site : une ligne dans `data/chutes_acceptees.txt`.
  Plante dont toutes les anciennes pages sont écartées exprès (mélange, groupe, arbre greffé, autre plante) : pas une panne, ses offres sont retirées
  (« Offres retirées exprès » dans Remarques). Nouvelle formule de refus dans un adaptateur : l'ajouter à `_VOULUE`, sinon elle compte comme une panne.
- Contrôle des 200 offres (26/12/2026, tests : `tests/test_controle_200.py`) : boutique PrestaShop en mode catalogue = offres en rupture (`core/prestashop.py`,
  Aromaticulture) ; Le Châtel des Vivaces : « uniquement disponible à la pépinière » lu format par format, Notes « Retrait sur place », sans port (le site lit cette mention et « Prix HT » :
  ne pas les reformuler) ; Jardin Tropic : « Hauteur ou forme » = taille totale, tronc dans Notes, « tronc … » si la page ne donne que lui ; Roses André Ève : « Tige »,
  et variété retenue seulement si le nom du rosier est entier.
- Claude n'intervient que si un adaptateur casse (tâche en échec dans l'onglet Actions de GitHub).
- Résultat de chaque relevé (01/12/2026, demande d'Ugo) : la fiche `releves/<ID>.json` porte `resultat` (Complet, Partiel :
  des plantes en erreur, Échec : site bloqué) et `erreurs` (« HTTP 500 : P109, P110 ; ReadTimeout : P118 ») ; le bouton
  d'import les écrit dans les colonnes J et K de l'onglet Relevés de la BDD, lues par la page /admin/comparateur/ du site.
  Site bloqué : le lot arrêté et les lots non lancés deviennent des relevés « Échec » sans offre (rien de remplacé dans Offres).
  Après changement de `outils/import_releve.gs`, le recoller dans la Sheet (Extensions > Apps Script).
- Import, correctif du 22/12/2026 (à recoller) : un relevé n'efface que les lignes des plantes qu'il a vraiment relevées ; une ligne
  « Déplacé depuis Pxxx » part avec le relevé de Pxxx, pas avec celui de sa fiche d'arrivée. Avant, un lot effaçait les offres rangées
  par un autre lot (liste : `corrections/import-2026-12-22_offres_perdues.tsv`). Import automatique : pour une plante,
  seul le relevé le plus récent compte, quel que soit l'ordre de la liste. Essais : `node tests/import_releve.js`.
  `outils/import_releve_22_colonnes.gs` : même correctif avec les colonnes tronc et âge, à mettre en service avec elles.

## Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues)
- Variété : `core/matching.variete_fiches` retient le nom de Fiches cité le plus tôt dans le texte, puis le plus long
  (« Endless Summer The Bride » -> The Bride grâce au synonyme ; « Cherry Bouquet Rouge » -> Cherry Bouquet).
  Une sous-variété vendue sous le nom d'une gamme se règle donc en l'ajoutant à Fiches > Variétés avec le nom complet en synonyme.
- Cultivar entre guillemets : `M.cultivar_cite` / `M._CITE` (apostrophe intérieure gardée : 'Rambour d'Hiver', 'Longue d'Août') ;
  `variete_du_titre` le lit avant de conclure à l'espèce type (‘Granny Smith’ chez Le Jardin de Pascal).
- Lots : `corriger_offres.regrouper_lots`, appliqué à chaque relevé (manuel et automatique) : une ligne de lot qui double la ligne
  à l'unité est retirée et notée sur celle-ci ; un produit vendu seulement par lot garde le prix d'un plant et la note
  « Vendu seulement par lot : … » (consignes de la BDD, section 7).
- Autres espèces exclues par leur lien et orthographes unifiées : bloc du 19/11/2026 de `data/corrections_varietes.txt`.

## Règles ajoutées le 29/12/2026 (qualité des offres du grand relevé)
- Synonyme latin revendiqué par deux fiches (« Malus communis » : Poirier et Pommier ; « Citrus bergamia » : Citronnier et
  Bergamotier) : deux lignes dans `data/hors_plante.csv`, l'adresse du vendeur l'emporte sur la fiche demandée.
- Offre déplacée en double (`corriger_offres.retirer_doublons_arrivee`) : si la fiche d'arrivée a été relevée avant, la même page et
  la même variété dans ses deux derniers relevés suffisent (prix ou forme changés depuis).
- Arborescence : présentation de chaque référence (port libre, bonsaï, touffe…) lue dans le titre du sitemap ou l'adresse.
- Connexion refusée : `core/http.py` arrête le lot (code 3) dès robots.txt, ou après `config.COUPURES_MAX` pages de suite.
- Deux fiches (31/12/2026) : bilan après rejeu des règles publiées dans `docs/deux-fiches/restantes-31-12.csv` (alertes restantes, par cause)
  et `noms-partages.csv` (noms portés par deux fiches). Un nom long d'une autre fiche peut être une variété (pommier 'Cannelle',
  rhubarbe géante 'Victoria') : exceptions dans `core/matching._VARIETE_HOMONYME`, tests `tests.test_deux_fiches`.
