# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 121 files · ~126,440 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1946 nodes · 5590 edges · 118 communities (95 shown, 23 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 401 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `10b3482`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- corriger_offres.py + notions.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- verifier_couleurs.py
- aatreeshop.py + gaujard.py
- bdd.py + test_autre_espece.py
- lots.py + corriger_offres.py
- heijnen.py + planfor.py
- jardintropic.py
- test_couleurs.py
- extraire_lot.py + remplacement.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- test_couleurs.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- alsagarden.py
- couleurs.py + verifier_couleurs.py
- lagreentouch.py
- run.py + http.py
- clorofila.py
- COORDINATION.md
- hippuris.py + lesjardinssereins.py
- zfarm.py
- formatting.py + test_tronc_age.py
- test_jardintropic.py
- lejardindesgazelles.py
- arboriverse.py + http.py
- asimine.py
- gammvert.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- etape.yml
- test_tronc_age.py
- arborescence.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- meillandrichardier.py + truffaut.py
- pepinieresrouxel.py
- verdiagarden.py
- baisses.py
- import_releve.js
- attitudejardin.py
- fermedesaintemarthe.py
- plantandstories.py
- serreodelices.py
- aromaticulture.py
- aucoindufruit.py
- jardindupicvert.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
- actualiser.yml
- import_releve.js
- aquastore.py
- aromatiques.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lesjardinsdhautiere.py
- naudet.py
- rosesandreeve.py
- croux.py
- foudebassin.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- lafermedemargaux.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- decrire_varietes.py
- PASSATION.md
- test_jardintropic.py
- chateldesvivaces.py
- jabouin.py
- lejardindepascal.py
- pepinieredesfruitiers.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_latin_approche.py
- test_rangements.py
- bakker.py
- mapepiniere.py
- pepinieredelajarine.py
- rayondeserre.py
- willemse.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- actualiser.yml
- aatreeshop.py
- plantesavenue.py
- DEMARRAGE.md
- actualiser.yml
- etape.yml + actualiser.sh
- README.md
- test_noms_entiers.py
- test_rangements.py
- pepinieredelarz.py
- pepinieres_huchet.py
- COULEURS.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- bilan_run.py
- test_type_quantite.py + formatting.py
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

## Communities (118 total, 23 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (31): _format(), _format(), _hauteur(), _format(), _port(), _port(), _format_option(), _format() (+23 more)

### Community 1 - "corriger_offres.py + notions.py"
Cohesion: 0.07
Nodes (11): Analyse, cle(), norm(), k(), nom_du_groupe(), charger(), empreinte(), _formes() (+3 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (30): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+22 more)

### Community 3 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "verifier_couleurs.py"
Cohesion: 0.09
Nodes (17): Couleurs notées comme variétés : décision vérifiée plante par plante (RHS, puis Kew), candidats(), client(), espece_de(), fiche_rhs(), fiches_par_espece(), index_rhs(), lire() (+9 more)

### Community 6 - "aatreeshop.py + gaujard.py"
Cohesion: 0.09
Nodes (20): contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _prix(), _texte(), hauteur_taille() (+12 more)

### Community 7 - "bdd.py + test_autre_espece.py"
Cohesion: 0.10
Nodes (13): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+5 more)

### Community 8 - "lots.py + corriger_offres.py"
Cohesion: 0.10
Nodes (12): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve() (+4 more)

### Community 9 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _est_bulbe(), _format(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare() (+2 more)

### Community 11 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 12 - "extraire_lot.py + remplacement.py"
Cohesion: 0.13
Nodes (13): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire(), ecrire_especes(), main(), num() (+5 more)

### Community 13 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "test_couleurs.py"
Cohesion: 0.10
Nodes (3): ListeVersionnee, Vocabulaire, ImportReleve

### Community 16 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 17 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 18 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 19 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.16
Nodes (10): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+2 more)

### Community 20 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 21 - "run.py + http.py"
Cohesion: 0.14
Nodes (8): Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 22 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 23 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 24 - "hippuris.py + lesjardinssereins.py"
Cohesion: 0.21
Nodes (6): Adaptateur, nom_corrige(), _texte(), Adaptateur, Adaptateur, Offre

### Community 25 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 26 - "formatting.py + test_tronc_age.py"
Cohesion: 0.15
Nodes (10): age_de(), circonference_de(), frais_port(), _frais_port(), _segments(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros) (+2 more)

### Community 27 - "test_jardintropic.py"
Cohesion: 0.22
Nodes (5): Fiche, fiche(), Kits, Lots, plante()

### Community 28 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 29 - "arboriverse.py + http.py"
Cohesion: 0.18
Nodes (4): Adaptateur, _texte(), ClientPoli, pause_refus()

### Community 30 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 31 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 33 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 34 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 35 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 36 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 37 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 38 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 39 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 40 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 42 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 43 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 44 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 45 - "import_releve.js"
Cohesion: 0.15
Nodes (3): charger(), ctx, Feuille

### Community 46 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 47 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 48 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 49 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 51 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 52 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 53 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 54 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 55 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 56 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 57 - "import_releve.js"
Cohesion: 0.15
Nodes (6): assert, essais, FICHIERS, fs, path, vm

### Community 58 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 59 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 61 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 62 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 65 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 67 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 68 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 69 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 70 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 71 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 73 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 74 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 75 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 76 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 77 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 78 - "jabouin.py"
Cohesion: 0.31
Nodes (5): _cle(), _grille(), _num(), _texte(), _variete()

### Community 79 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 85 - "actualiser.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, name, on, schedule, permissions, actions, contents (+1 more)

### Community 93 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 94 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 95 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 97 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "DEMARRAGE.md"
Cohesion: 0.32
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 99 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 100 - "etape.yml + actualiser.sh"
Cohesion: 0.32
Nodes (6): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 101 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 104 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 106 - "COULEURS.md"
Cohesion: 0.29
Nodes (6): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante)

### Community 107 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 108 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 109 - "bilan_run.py"
Cohesion: 0.40
Nodes (3): ecrire(), fusionner(), resumer()

### Community 111 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 112 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 113 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 114 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 115 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 116 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 606 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `hippuris.py + lesjardinssereins.py` to `formatting.py`, `aatreeshop.py + gaujard.py`, `lots.py + corriger_offres.py`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `test_couleurs.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `lagreentouch.py`, `clorofila.py`, `zfarm.py`, `formatting.py + test_tronc_age.py`, `lejardindesgazelles.py`, `arboriverse.py + http.py`, `asimine.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `test_tronc_age.py`, `arborescence.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `meillandrichardier.py + truffaut.py`, `pepinieresrouxel.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `rosesandreeve.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `jabouin.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `SKILL.md`, `aatreeshop.py`, `plantesavenue.py`, `pepinieredelarz.py`, `pepinieres_huchet.py`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05520794994479205 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `arboriverse.py + http.py` to `formatting.py`, `verifier_couleurs.py`, `aatreeshop.py + gaujard.py`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `lagreentouch.py`, `clorofila.py`, `hippuris.py + lesjardinssereins.py`, `zfarm.py`, `lejardindesgazelles.py`, `asimine.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `meillandrichardier.py + truffaut.py`, `pepinieresrouxel.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `rosesandreeve.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `chateldesvivaces.py`, `jabouin.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `SKILL.md`, `aatreeshop.py`, `plantesavenue.py`, `pepinieredelarz.py`, `pepinieres_huchet.py`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `corriger_offres.py + notions.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06818181818181818 - nodes in this community are weakly interconnected._