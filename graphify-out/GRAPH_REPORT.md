# Graph Report - scraper-pepiniere  (2026-12-20)

## Corpus Check
- 95 files · ~101,480 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1493 nodes · 4403 edges · 103 communities (74 shown, 29 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 343 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1b2c792`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + pepinieresrouxel.py
- plantandstories.py + gaujard.py
- aquastore.py
- etape.yml
- promessedefleurs.py + bakker.py
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- aromatiques.py
- heijnen.py + planfor.py
- notions.py
- botanic.py
- pepinierejardinforet.py
- http.py + plantandstories.py
- alsagarden.py
- clorofila.py
- leaderplant.py + plantesshopping.py
- aatreeshop.py
- run.py + export.py
- bdd.py + test_autre_espece.py
- corriger_offres.py
- georgesdelbard.py
- pepiniereauguste.py
- extraire_lot.py
- arborescence.py
- lapepinieredufruitier.py
- etape.yml
- lagreentouch.py
- lamaisondubananier.py
- pepinieresrouxel.py
- plantearomatique.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- gammvert.py
- jabouin.py
- jardindupicvert.py + http.py
- naudet.py
- serreodelices.py
- actualiser.yml + bilan_run.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardintropic.py
- DEMARRAGE.md + verdict_essai.py
- lots.py + reparer_lots.py
- actualiser.yml
- attitudejardin.py
- gaujard.py
- jardinerie.py
- plantesshopping.py
- santonine.py
- decrire_varietes.py
- actualiser.yml
- test_refus_temporaire.py
- aquastore.py
- arboriverse.py + formatting.py
- jardintropic.py
- lejardindeau.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- remplacement.py + resume.py
- PASSATION.md
- aromatiques.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- lejardindepascal.py
- mapepiniere.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py
- vegetaleo.py
- DEMARRAGE.md
- etape.yml + actualiser.sh
- aucoindufruit.py
- chateldesvivaces.py
- hippuris.py
- meillandrichardier.py
- pepinieredesfruitiers.py
- SKILL.md
- test_autre_espece.py
- rayondeserre.py
- COORDINATION.md
- actualiser.yml
- README.md
- aucoindufruit.py
- leaderplant.py
- lejardindepascal.py
- plantesavenue.py
- DEMARRAGE.md
- DEMARRAGE.md + lot.sh
- actualiser.yml
- gammvert.py
- planfor.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 239 edges
2. `ClientPoli` - 183 edges
3. `prix_fr()` - 121 edges
4. `contenant()` - 103 edges
5. `InterditParRobots` - 101 edges
6. `repartis()` - 83 edges
7. `taille_contenant()` - 82 edges
8. `hauteur()` - 55 edges
9. `forme()` - 54 edges
10. `lot()` - 36 edges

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

## Communities (103 total, 29 thin omitted)

### Community 0 - "formatting.py + pepinieresrouxel.py"
Cohesion: 0.09
Nodes (17): _format(), _format(), _port(), _format(), _texte(), _format(), _format(), _pot() (+9 more)

### Community 1 - "plantandstories.py + gaujard.py"
Cohesion: 0.08
Nodes (22): _texte(), _contenant(), _texte(), _prix(), _texte(), lire_fiche(), _prix(), _texte() (+14 more)

### Community 2 - "aquastore.py"
Cohesion: 0.11
Nodes (7): _var(), _variete(), _nombre(), _var(), _texte(), InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 3 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 4 - "promessedefleurs.py + bakker.py"
Cohesion: 0.08
Nodes (10): Adaptateur, _texte(), Adaptateur, _fiches_validees(), Adaptateur, _texte(), quantite_de(), type_produit_de() (+2 more)

### Community 5 - "matching.py + DEMARRAGE.md"
Cohesion: 0.10
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "aromatiques.py"
Cohesion: 0.11
Nodes (8): _format(), _texte(), _jsonld(), _groupe(), _donnees(), _prix(), _prix(), ecrire()

### Community 8 - "heijnen.py + planfor.py"
Cohesion: 0.11
Nodes (8): Adaptateur, _contenant(), _hauteur(), _n(), _prop(), _slug(), Adaptateur, noter_references()

### Community 9 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 10 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 11 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 12 - "http.py + plantandstories.py"
Cohesion: 0.12
Nodes (5): Adaptateur, Bloque, ClientPoli, pause_refus(), Robots

### Community 13 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 14 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 15 - "leaderplant.py + plantesshopping.py"
Cohesion: 0.13
Nodes (8): _hauteur(), _port(), _texte(), _port(), _texte(), _port(), _texte(), prix_fr()

### Community 16 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 17 - "run.py + export.py"
Cohesion: 0.14
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 18 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 19 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 20 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 21 - "pepiniereauguste.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _prix(), _texte()

### Community 22 - "extraire_lot.py"
Cohesion: 0.18
Nodes (6): frais_port(), _frais_port(), lire(), ecrire_especes(), main(), num()

### Community 23 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 24 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 25 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 26 - "lagreentouch.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _format_titre(), _hauteur(), _nb(), _port(), _producteur()

### Community 27 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 28 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 30 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 31 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 32 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 33 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 34 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 36 - "naudet.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 37 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 38 - "actualiser.yml + bilan_run.py"
Cohesion: 0.16
Nodes (9): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, fusionner() (+1 more)

### Community 40 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 41 - "jardintropic.py"
Cohesion: 0.17
Nodes (6): _format(), _format_titre(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 42 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 43 - "lots.py + reparer_lots.py"
Cohesion: 0.26
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 44 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 45 - "attitudejardin.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _hauteur(), _prix()

### Community 47 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 48 - "plantesshopping.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _prix()

### Community 49 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 50 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 51 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 52 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 53 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 54 - "arboriverse.py + formatting.py"
Cohesion: 0.33
Nodes (4): Adaptateur, ligne(), Offre, Export

### Community 56 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 59 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 60 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 61 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 66 - "lafermedemargaux.py"
Cohesion: 0.36
Nodes (3): Adaptateur, _porte_greffe(), _texte()

### Community 73 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 74 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 77 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 80 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 83 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 84 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 85 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 86 - "aucoindufruit.py"
Cohesion: 0.29
Nodes (3): hauteur_taille(), _objet(), _texte()

### Community 88 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): option_grisee(), _prix(), _sans_zeros()

### Community 90 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 91 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 92 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 95 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 96 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 97 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 98 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 99 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 100 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 462 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + formatting.py` to `formatting.py + pepinieresrouxel.py`, `plantandstories.py + gaujard.py`, `aquastore.py`, `promessedefleurs.py + bakker.py`, `aromatiques.py`, `heijnen.py + planfor.py`, `botanic.py`, `pepinierejardinforet.py`, `http.py + plantandstories.py`, `alsagarden.py`, `clorofila.py`, `leaderplant.py + plantesshopping.py`, `aatreeshop.py`, `georgesdelbard.py`, `pepiniereauguste.py`, `arborescence.py`, `lapepinieredufruitier.py`, `lagreentouch.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `rosesandreeve.py`, `verdiagarden.py`, `gammvert.py`, `jabouin.py`, `jardindupicvert.py + http.py`, `naudet.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardintropic.py`, `attitudejardin.py`, `gaujard.py`, `jardinerie.py`, `plantesshopping.py`, `santonine.py`, `aquastore.py`, `jardintropic.py`, `lejardindeau.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `lejardindepascal.py`, `mapepiniere.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py`, `vegetaleo.py`, `aucoindufruit.py`, `chateldesvivaces.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `SKILL.md`, `rayondeserre.py`, `aucoindufruit.py`, `leaderplant.py`, `lejardindepascal.py`, `plantesavenue.py`, `gammvert.py`, `planfor.py`?**
  _High betweenness centrality (0.190) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 60 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + pepinieresrouxel.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08983050847457627 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`, `etape.yml + actualiser.sh`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._
- **Are the 59 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Should `plantandstories.py + gaujard.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._