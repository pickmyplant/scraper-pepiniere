# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 116 files · ~121,952 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1855 nodes · 5405 edges · 116 communities (88 shown, 28 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9a75572`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- aquastore.py
- verifier_couleurs.py + couleurs.py
- jardintropic.py + gaujard.py
- promessedefleurs.py + test_type_quantite.py
- formatting.py + naudet.py
- etape.yml
- formatting.py
- actualiser_mac.yml
- corriger_offres.py
- baisses.py + run.py
- bdd.py + test_autre_espece.py
- test_jardintropic.py
- test_couleurs.py + corriger_offres.py
- notions.py
- heijnen.py + planfor.py
- test_refus_temporaire.py + http.py
- test_couleurs.py
- pepinierejardinforet.py
- pepiniereauguste.py + test_pepiniereauguste.py
- alsagarden.py
- aatreeshop.py
- pentyfruits.py + arboriverse.py
- lagreentouch.py
- botanic.py
- clorofila.py
- pepinieresrouxel.py
- DEMARRAGE.md + extraire_lot.py
- COORDINATION.md
- matching.py
- zfarm.py
- lots.py + export.py
- asimine.py
- jardintropic.py
- lapepinieredufruitier.py
- pepinieres_huchet.py + test_huchet.py
- plantearomatique.py
- etape.yml
- georgesdelbard.py
- lamaisondubananier.py
- leaderplant.py
- lejardindesgazelles.py
- verdiagarden.py
- DEMARRAGE.md + etape.yml
- arborescence.py
- aucoindufruit.py
- gammvert.py
- jabouin.py
- plantesshopping.py
- serreodelices.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardindupicvert.py
- jardinecologique.py
- http.py + jardinerie.py
- plantandstories.py
- actualiser.yml
- attitudejardin.py
- gaujard.py
- lesjardinsdhautiere.py
- rosesandreeve.py
- santonine.py
- decrire_varietes.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- croux.py
- heijnen.py
- jardinerie.py
- lafermedemargaux.py
- lejardindeau.py
- planfor.py
- promofleur.py
- ripaud.py
- truffaut.py + http.py
- matching.py + DEMARRAGE.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- aromatiques.py
- chateldesvivaces.py
- foudebassin.py
- jardinnelumbo.py
- lejardindepascal.py
- mapepiniere.py
- naudet.py
- rouepepinieres.py
- senteursduquercy.py
- vegetaleo.py
- matching.py + SKILL.md
- test_rangements.py
- hippuris.py
- meillandrichardier.py
- pepinieredesfruitiers.py
- DEMARRAGE.md + verdict_essai.py
- pepinieredelajarine.py
- plantesavenue.py
- rayondeserre.py
- SKILL.md
- actualiser.yml
- README.md
- test_noms_entiers.py
- test_rangements.py
- asimine.py
- lapepinieredufruitier.py
- pepiniereauguste.py
- pepinieredelarz.py
- actualiser.yml
- remplacement.py
- lesjardinssereins.py
- vegetaleo.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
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
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `Colonne « Couleur » (W), à faire après U « Circonférence du tronc » et V « Âge »` --references--> `noter_references()`  [INFERRED]
  COULEURS.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `Colonne « Couleur » (W), à faire après U « Circonférence du tronc » et V « Âge »` --references--> `couleur_notee()`  [INFERRED]
  COULEURS.md → core/couleurs.py

## Import Cycles
- None detected.

## Communities (116 total, 28 thin omitted)

### Community 0 - "aquastore.py"
Cohesion: 0.09
Nodes (14): _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte() (+6 more)

### Community 1 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.05
Nodes (32): _cle(), couleur_de(), couleur_notee(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+24 more)

### Community 2 - "jardintropic.py + gaujard.py"
Cohesion: 0.06
Nodes (27): _format(), _texte(), _format(), _contenant(), _texte(), _format(), _contenant(), _contenant() (+19 more)

### Community 3 - "promessedefleurs.py + test_type_quantite.py"
Cohesion: 0.05
Nodes (19): Adaptateur, _texte(), Adaptateur, _fiches_validees(), Adaptateur, _texte(), frais_port(), _frais_port() (+11 more)

### Community 4 - "formatting.py + naudet.py"
Cohesion: 0.11
Nodes (11): _port(), _sans_zeros(), _format_naudet(), _txt(), _rosa(), forme(), hauteur(), lot() (+3 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 6 - "formatting.py"
Cohesion: 0.10
Nodes (8): _texte(), _texte(), _texte(), _texte(), _texte(), _fr(), _nombre(), ecrire()

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "corriger_offres.py"
Cohesion: 0.13
Nodes (7): Analyse, cle(), corriger_releve(), lire(), norm(), retirer_doublons_arrivee(), k()

### Community 9 - "baisses.py + run.py"
Cohesion: 0.11
Nodes (16): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+8 more)

### Community 10 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 11 - "test_jardintropic.py"
Cohesion: 0.13
Nodes (8): Fiche, fiche(), Kits, Lots, option(), plante(), Tailles, titre()

### Community 12 - "test_couleurs.py + corriger_offres.py"
Cohesion: 0.10
Nodes (6): lignes_arrivee(), plantes_relevees(), lire(), main(), ListeVersionnee, Vocabulaire

### Community 13 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 14 - "heijnen.py + planfor.py"
Cohesion: 0.10
Nodes (12): _attribut(), _contenant(), _hauteur(), _jsonld(), _prop(), option_grisee(), _groupe(), _decoller() (+4 more)

### Community 15 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 16 - "test_couleurs.py"
Cohesion: 0.15
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 17 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 18 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 19 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 20 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 21 - "pentyfruits.py + arboriverse.py"
Cohesion: 0.18
Nodes (5): Adaptateur, Adaptateur, Adaptateur, _en_tete(), Offre

### Community 22 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 23 - "botanic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, fournisseur(), _hauteur(), _slug(), _texte()

### Community 24 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 25 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 26 - "DEMARRAGE.md + extraire_lot.py"
Cohesion: 0.18
Nodes (11): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme) (+3 more)

### Community 27 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 28 - "matching.py"
Cohesion: 0.15
Nodes (11): autre_espece(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), especes_bdd(), est_candidat(), est_melange() (+3 more)

### Community 29 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 30 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 31 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 32 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 33 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 34 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _nombre(), note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 35 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 36 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 37 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _port(), _skus()

### Community 38 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 39 - "leaderplant.py"
Cohesion: 0.19
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 40 - "lejardindesgazelles.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _hauteur(), _slug()

### Community 41 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 42 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 43 - "arborescence.py"
Cohesion: 0.19
Nodes (5): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo()

### Community 44 - "aucoindufruit.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _objet()

### Community 45 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 46 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 47 - "plantesshopping.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _port(), _prix()

### Community 48 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 50 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 51 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 52 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 53 - "http.py + jardinerie.py"
Cohesion: 0.19
Nodes (3): Bloque, ClientPoli, pause_refus()

### Community 54 - "plantandstories.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb()

### Community 55 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 56 - "attitudejardin.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _hauteur(), _prix()

### Community 59 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _produit(), _texte()

### Community 60 - "santonine.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _num(), _var()

### Community 61 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 62 - "actualiser.yml + bilan_run.py"
Cohesion: 0.18
Nodes (8): env, BRANCHE, name, permissions, actions, contents, fusionner(), resumer()

### Community 63 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 64 - "aquastore.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _var()

### Community 66 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 67 - "jardinerie.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 68 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 69 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 72 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 74 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 75 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 76 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 78 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 81 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 87 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 89 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 92 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 94 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 96 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 97 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 98 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 105 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 106 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 109 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 110 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 111 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 112 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 113 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 114 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 567 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pentyfruits.py + arboriverse.py` to `aquastore.py`, `jardintropic.py + gaujard.py`, `promessedefleurs.py + test_type_quantite.py`, `formatting.py + naudet.py`, `formatting.py`, `heijnen.py + planfor.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `asimine.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `georgesdelbard.py`, `lamaisondubananier.py`, `leaderplant.py`, `lejardindesgazelles.py`, `verdiagarden.py`, `arborescence.py`, `aucoindufruit.py`, `gammvert.py`, `jabouin.py`, `plantesshopping.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardindupicvert.py`, `jardinecologique.py`, `plantandstories.py`, `attitudejardin.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `santonine.py`, `aquastore.py`, `croux.py`, `heijnen.py`, `jardinerie.py`, `lafermedemargaux.py`, `lejardindeau.py`, `planfor.py`, `promofleur.py`, `ripaud.py`, `truffaut.py + http.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `naudet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `matching.py + SKILL.md`, `hippuris.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `pepinieredelajarine.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepiniereauguste.py`, `pepinieredelarz.py`, `lesjardinssereins.py`, `vegetaleo.py`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `aquastore.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08561643835616438 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + jardinerie.py` to `aquastore.py`, `verifier_couleurs.py + couleurs.py`, `jardintropic.py + gaujard.py`, `promessedefleurs.py + test_type_quantite.py`, `formatting.py + naudet.py`, `formatting.py`, `heijnen.py + planfor.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `aatreeshop.py`, `pentyfruits.py + arboriverse.py`, `lagreentouch.py`, `botanic.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `asimine.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `georgesdelbard.py`, `lamaisondubananier.py`, `leaderplant.py`, `lejardindesgazelles.py`, `verdiagarden.py`, `arborescence.py`, `aucoindufruit.py`, `gammvert.py`, `jabouin.py`, `plantesshopping.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardindupicvert.py`, `jardinecologique.py`, `plantandstories.py`, `attitudejardin.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `santonine.py`, `decrire_varietes.py`, `aquastore.py`, `croux.py`, `heijnen.py`, `jardinerie.py`, `lafermedemargaux.py`, `lejardindeau.py`, `planfor.py`, `promofleur.py`, `ripaud.py`, `truffaut.py + http.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `naudet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `matching.py + SKILL.md`, `hippuris.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `pepinieredelajarine.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepiniereauguste.py`, `pepinieredelarz.py`, `lesjardinssereins.py`, `vegetaleo.py`?**
  _High betweenness centrality (0.131) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `verifier_couleurs.py + couleurs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05222734254992319 - nodes in this community are weakly interconnected._