# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 121 files · ~126,356 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1944 nodes · 5588 edges · 122 communities (97 shown, 25 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 401 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f3341c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- http.py
- etape.yml
- test_couleurs.py
- actualiser_mac.yml
- matching.py + DEMARRAGE.md
- heijnen.py + planfor.py
- aatreeshop.py + gaujard.py
- jardintropic.py
- corriger_offres.py
- rosesandreeve.py + formatting.py
- bdd.py + test_autre_genre.py
- test_jardintropic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- baisses.py + formatting.py
- test_tronc_age.py + lots.py
- botanic.py
- asimine.py
- lagreentouch.py
- lapepinieredufruitier.py
- alsagarden.py
- clorofila.py
- test_type_quantite.py + formatting.py
- corriger_offres.py + lots.py
- DEMARRAGE.md + etape.yml
- DEMARRAGE.md + lot.sh
- plantearomatique.py
- zfarm.py
- SKILL.md + DEMARRAGE.md
- etape.yml
- notions.py
- arborescence.py
- aucoindufruit.py
- lamaisondubananier.py
- pepinieresrouxel.py
- verdiagarden.py
- import_releve.js
- aromaticulture.py + http.py
- attitudejardin.py
- fermedesaintemarthe.py
- gammvert.py
- jabouin.py
- leaderplant.py
- lejardindesgazelles.py
- serreodelices.py
- extraire_lot.py
- couleurs.py
- verifier_couleurs.py
- arboriverse.py + lesjardinssereins.py
- chateldesvivaces.py
- georgesdelbard.py
- jardindupicvert.py
- jardinecologique.py
- naudet.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- import_releve.js
- aquastore.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lesjardinsdhautiere.py
- plantandstories.py
- ripaud.py
- decrire_varietes.py
- actualiser.yml
- construire-map.py
- test_rangements.py
- bakker.py
- croux.py
- foudebassin.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- lafermedemargaux.py
- lejardindepascal.py
- mapepiniere.py
- pentyfruits.py
- pepinieres_huchet.py
- promofleur.py
- rouepepinieres.py
- willemse.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- remplacement.py + resume.py
- PASSATION.md
- aromatiques.py
- pepinieredesfruitiers.py
- promessedefleurs.py
- senteursduquercy.py
- truffaut.py
- hippuris.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- couleurs.py + verifier_couleurs.py
- test_import_releve.py
- test_noms_entiers.py
- test_autre_espece.py
- aatreeshop.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_rangements.py
- pepinieredelarz.py
- COULEURS.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- verifier_couleurs.py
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
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (122 total, 25 thin omitted)

### Community 0 - "http.py"
Cohesion: 0.05
Nodes (30): _format(), _attribut(), _contenant(), _port(), _skus(), _contenant(), _port(), option_grisee() (+22 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "matching.py + DEMARRAGE.md"
Cohesion: 0.09
Nodes (19): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+11 more)

### Community 5 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 6 - "aatreeshop.py + gaujard.py"
Cohesion: 0.11
Nodes (18): contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _prix(), _texte(), lire_fiche() (+10 more)

### Community 7 - "jardintropic.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _est_bulbe(), _format(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare() (+2 more)

### Community 8 - "corriger_offres.py"
Cohesion: 0.15
Nodes (5): Analyse, cle(), corriger_releve(), norm(), k()

### Community 9 - "rosesandreeve.py + formatting.py"
Cohesion: 0.11
Nodes (11): _format(), _format_option(), _format(), _format(), Adaptateur, _formats(), _rosa(), _texte() (+3 more)

### Community 10 - "bdd.py + test_autre_genre.py"
Cohesion: 0.11
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 11 - "test_jardintropic.py"
Cohesion: 0.13
Nodes (8): Fiche, fiche(), Kits, Lots, option(), plante(), Tailles, titre()

### Community 12 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (7): Adaptateur, facturation(), _format(), _hauteur(), _prix(), _texte(), test_facturation()

### Community 13 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 16 - "test_tronc_age.py + lots.py"
Cohesion: 0.17
Nodes (6): n_lot(), regrouper_lots(), Chaine, lignes(), offre(), ScriptImport

### Community 17 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 18 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 19 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 20 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 21 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 22 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 23 - "test_type_quantite.py + formatting.py"
Cohesion: 0.14
Nodes (10): frais_port(), _frais_port(), quantite_de(), État, Couleurs notées comme variétés : décision vérifiée plante par plante (RHS, puis Kew), Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026) (+2 more)

### Community 24 - "corriger_offres.py + lots.py"
Cohesion: 0.15
Nodes (7): completer(), _fr(), _nombre(), reparer(), lignes_arrivee(), plantes_relevees(), retirer_doublons_arrivee()

### Community 25 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 26 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.15
Nodes (11): Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76 (+3 more)

### Community 27 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 28 - "zfarm.py"
Cohesion: 0.17
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 29 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.14
Nodes (13): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+5 more)

### Community 30 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 31 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 32 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 33 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 34 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 35 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 36 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 37 - "import_releve.js"
Cohesion: 0.15
Nodes (3): charger(), ctx, Feuille

### Community 39 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 40 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 41 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 42 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 43 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 44 - "lejardindesgazelles.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 45 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 46 - "extraire_lot.py"
Cohesion: 0.25
Nodes (7): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), lire(), ecrire_especes(), main(), num()

### Community 47 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 48 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 49 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 50 - "chateldesvivaces.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 51 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 52 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 53 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 55 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 56 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 58 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 59 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 60 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 61 - "import_releve.js"
Cohesion: 0.15
Nodes (6): assert, essais, FICHIERS, fs, path, vm

### Community 62 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 64 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 65 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 67 - "plantandstories.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _format_titre(), _hauteur(), _nb(), _texte()

### Community 68 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 69 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 70 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 73 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _format(), _texte()

### Community 75 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 76 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 77 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 78 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 79 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 81 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 82 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 84 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _format(), _texte()

### Community 86 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 87 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 88 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 89 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 95 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 99 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 104 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 105 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 106 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 107 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 110 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 111 - "COULEURS.md"
Cohesion: 0.29
Nodes (6): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante)

### Community 112 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 113 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 605 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `http.py`, `heijnen.py + planfor.py`, `aatreeshop.py + gaujard.py`, `jardintropic.py`, `rosesandreeve.py + formatting.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `test_tronc_age.py + lots.py`, `botanic.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `test_type_quantite.py + formatting.py`, `plantearomatique.py`, `zfarm.py`, `SKILL.md + DEMARRAGE.md`, `arborescence.py`, `aucoindufruit.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `verdiagarden.py`, `aromaticulture.py + http.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `leaderplant.py`, `lejardindesgazelles.py`, `serreodelices.py`, `chateldesvivaces.py`, `georgesdelbard.py`, `jardindupicvert.py`, `jardinecologique.py`, `naudet.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `plantandstories.py`, `ripaud.py`, `bakker.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `lejardindepascal.py`, `mapepiniere.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `promofleur.py`, `rouepepinieres.py`, `willemse.py`, `aromatiques.py`, `pepinieredesfruitiers.py`, `promessedefleurs.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `aatreeshop.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.189) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `http.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051500789889415484 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py` to `heijnen.py + planfor.py`, `aatreeshop.py + gaujard.py`, `jardintropic.py`, `rosesandreeve.py + formatting.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `plantearomatique.py`, `zfarm.py`, `SKILL.md + DEMARRAGE.md`, `arborescence.py`, `aucoindufruit.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `verdiagarden.py`, `aromaticulture.py + http.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `leaderplant.py`, `lejardindesgazelles.py`, `serreodelices.py`, `arboriverse.py + lesjardinssereins.py`, `chateldesvivaces.py`, `georgesdelbard.py`, `jardindupicvert.py`, `jardinecologique.py`, `naudet.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verifier_couleurs.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `plantandstories.py`, `ripaud.py`, `decrire_varietes.py`, `bakker.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `lejardindepascal.py`, `mapepiniere.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `promofleur.py`, `rouepepinieres.py`, `willemse.py`, `aromatiques.py`, `pepinieredesfruitiers.py`, `promessedefleurs.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `aatreeshop.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._