# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 120 files · ~126,026 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1934 nodes · 5569 edges · 122 communities (98 shown, 24 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 401 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `025a6d8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- test_couleurs.py
- actualiser_mac.yml
- bakker.py + willemse.py
- baisses.py + formatting.py
- jardintropic.py
- bdd.py + test_autre_genre.py
- test_jardintropic.py
- corriger_offres.py
- import_releve.js
- pepiniereauguste.py + test_pepiniereauguste.py
- corriger_offres.py
- matching.py + DEMARRAGE.md
- pepinierejardinforet.py
- botanic.py
- gaujard.py + lesjardinssereins.py
- asimine.py
- lapepinieredufruitier.py
- run.py + export.py
- alsagarden.py
- clorofila.py
- pepinieresrouxel.py
- truffaut.py + promessedefleurs.py
- COORDINATION.md
- aatreeshop.py
- lagreentouch.py
- zfarm.py
- test_tronc_age.py
- foudebassin.py + lesjardinssereins.py
- lejardindesgazelles.py
- gammvert.py
- heijnen.py
- plantearomatique.py
- DEMARRAGE.md + etape.yml
- etape.yml
- notions.py
- arborescence.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- verdiagarden.py
- http.py + test_robots.py
- attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- serreodelices.py
- decrire_varietes.py
- couleurs.py
- verifier_couleurs.py
- aromaticulture.py
- jardindupicvert.py
- plantesshopping.py
- santonine.py
- lots.py + reparer_lots.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- gaujard.py
- jabouin.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- naudet.py
- actualiser.yml
- construire-map.py
- verifier_couleurs.py
- test_refus_temporaire.py
- croux.py
- jardinnelumbo.py
- lafermedemargaux.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- matching.py + DEMARRAGE.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- matching.py + SKILL.md
- http.py
- DEMARRAGE.md
- test_rangements.py
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- DEMARRAGE.md + verdict_essai.py
- couleurs.py + verifier_couleurs.py
- test_autre_espece.py
- plantesavenue.py
- SKILL.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_rangements.py
- arboriverse.py
- pentyfruits.py
- pepinieredelarz.py
- COULEURS.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 280 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 141 edges
4. `contenant()` - 128 edges
5. `InterditParRobots` - 120 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 64 edges
9. `forme()` - 62 edges
10. `lot()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py

## Import Cycles
- None detected.

## Communities (122 total, 24 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (26): _format(), _format(), _port(), _port(), _texte(), _texte(), _contenant(), _format() (+18 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "bakker.py + willemse.py"
Cohesion: 0.09
Nodes (9): Adaptateur, _texte(), Adaptateur, _texte(), quantite_de(), type_produit_de(), Quantite, TypeProduit (+1 more)

### Community 5 - "baisses.py + formatting.py"
Cohesion: 0.10
Nodes (20): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+12 more)

### Community 6 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 7 - "bdd.py + test_autre_genre.py"
Cohesion: 0.11
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 8 - "test_jardintropic.py"
Cohesion: 0.13
Nodes (8): Fiche, fiche(), Kits, Lots, option(), plante(), Tailles, titre()

### Community 9 - "corriger_offres.py"
Cohesion: 0.16
Nodes (5): Analyse, cle(), corriger_releve(), norm(), k()

### Community 10 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (7): Adaptateur, facturation(), _format(), _hauteur(), _prix(), _texte(), test_facturation()

### Community 12 - "corriger_offres.py"
Cohesion: 0.13
Nodes (8): lignes_arrivee(), lire(), plantes_relevees(), ecrire_especes(), main(), num(), lire(), main()

### Community 13 - "matching.py + DEMARRAGE.md"
Cohesion: 0.12
Nodes (14): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+6 more)

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 16 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.12
Nodes (11): _format(), _format(), lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire() (+3 more)

### Community 17 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 18 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 19 - "run.py + export.py"
Cohesion: 0.14
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 20 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 21 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 22 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 23 - "truffaut.py + promessedefleurs.py"
Cohesion: 0.16
Nodes (4): Adaptateur, Adaptateur, _port(), _texte()

### Community 24 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 25 - "aatreeshop.py"
Cohesion: 0.16
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 26 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 27 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 28 - "test_tronc_age.py"
Cohesion: 0.22
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 29 - "foudebassin.py + lesjardinssereins.py"
Cohesion: 0.20
Nodes (5): Adaptateur, _texte(), Adaptateur, Offre, Export

### Community 30 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 31 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 32 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 33 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 34 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.17
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 35 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 36 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 37 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 38 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 39 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 40 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 41 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 42 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 43 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 44 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 45 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 46 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _port(), _texte()

### Community 47 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 48 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 49 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 50 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 51 - "decrire_varietes.py"
Cohesion: 0.22
Nodes (7): retirer_doublons_arrivee(), extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 52 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 53 - "verifier_couleurs.py"
Cohesion: 0.20
Nodes (7): client(), fiche_rhs(), index_rhs(), lire(), nom_court(), plans_de_site(), _texte()

### Community 55 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 56 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 57 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 58 - "lots.py + reparer_lots.py"
Cohesion: 0.26
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 59 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 60 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 61 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 63 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 64 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 65 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 66 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 69 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 71 - "verifier_couleurs.py"
Cohesion: 0.26
Nodes (7): candidats(), espece_de(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 72 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 74 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 75 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 77 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 78 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 79 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 80 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 81 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 83 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 86 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 90 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 92 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 97 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 98 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 100 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 101 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 102 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 103 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 108 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 109 - "COULEURS.md"
Cohesion: 0.29
Nodes (6): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante)

### Community 110 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 111 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 112 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 115 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 116 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 117 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 118 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 119 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 120 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 598 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `foudebassin.py + lesjardinssereins.py` to `formatting.py`, `bakker.py + willemse.py`, `baisses.py + formatting.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `asimine.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `truffaut.py + promessedefleurs.py`, `aatreeshop.py`, `lagreentouch.py`, `zfarm.py`, `test_tronc_age.py`, `lejardindesgazelles.py`, `gammvert.py`, `heijnen.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `planfor.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `croux.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `plantesavenue.py`, `arboriverse.py`, `pentyfruits.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.193) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06193208990913439 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `bakker.py + willemse.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `asimine.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `truffaut.py + promessedefleurs.py`, `aatreeshop.py`, `lagreentouch.py`, `zfarm.py`, `foudebassin.py + lesjardinssereins.py`, `lejardindesgazelles.py`, `gammvert.py`, `heijnen.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `planfor.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `decrire_varietes.py`, `verifier_couleurs.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `croux.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `http.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `plantesavenue.py`, `arboriverse.py`, `pentyfruits.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._