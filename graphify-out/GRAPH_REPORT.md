# Graph Report - scraper-pepiniere  (2026-12-15)

## Corpus Check
- 93 files · ~98,021 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1448 nodes · 4260 edges · 102 communities (73 shown, 29 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 332 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `44fc8f6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + pepinieredesfruitiers.py
- run.py
- georgesdelbard.py + gaujard.py
- aquastore.py
- etape.yml
- plantesshopping.py + jardinerie.py
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- notions.py
- pepinierejardinforet.py
- botanic.py
- alsagarden.py
- bdd.py + test_autre_espece.py
- aatreeshop.py
- lagreentouch.py
- clorofila.py
- corriger_offres.py
- jardintropic.py
- DEMARRAGE.md + extraire_lot.py
- lots.py + export.py
- gammvert.py
- lapepinieredufruitier.py
- leaderplant.py
- lejardindepascal.py
- naudet.py + formatting.py
- etape.yml
- http.py + aromaticulture.py
- pepinieresrouxel.py
- plantearomatique.py
- verdiagarden.py
- baisses.py
- jabouin.py + formatting.py
- planfor.py
- serreodelices.py
- actualiser.yml + bilan_run.py
- arborescence.py
- fermedesaintemarthe.py
- heijnen.py
- jardindupicvert.py
- lamaisondubananier.py
- actualiser.yml
- aromaticulture.py
- aromatiques.py
- attitudejardin.py
- gaujard.py
- rosesandreeve.py
- santonine.py
- vegetaleo.py
- DEMARRAGE.md + verdict_essai.py
- decrire_varietes.py
- actualiser.yml
- aquastore.py
- georgesdelbard.py
- plantandstories.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- senteursduquercy.py
- etape.yml + actualiser.sh
- aucoindufruit.py
- hippuris.py
- mapepiniere.py
- rouepepinieres.py
- SKILL.md
- test_autre_espece.py
- bakker.py
- naudet.py
- pepinieredesfruitiers.py
- rayondeserre.py
- truffaut.py + http.py
- willemse.py
- COORDINATION.md
- actualiser.yml
- README.md
- aucoindufruit.py
- lejardindeau.py
- lejardindeau.py
- meillandrichardier.py
- plantesavenue.py
- DEMARRAGE.md
- arboriverse.py
- lapepinieredufruitier.py
- promessedefleurs.py
- DEMARRAGE.md + lot.sh
- corriger_offres.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- formatting.py
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 232 edges
2. `ClientPoli` - 180 edges
3. `prix_fr()` - 119 edges
4. `contenant()` - 101 edges
5. `InterditParRobots` - 99 edges
6. `repartis()` - 81 edges
7. `taille_contenant()` - 80 edges
8. `hauteur()` - 55 edges
9. `forme()` - 52 edges
10. `lot()` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `3. Écrire l'adaptateur` --references--> `latin_sur_fiche()`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/matching.py
- `Vente par lot (colonne Q « Lot » d'Offres)` --references--> `regrouper_lots()`  [EXTRACTED]
  DEMARRAGE.md → core/lots.py

## Import Cycles
- None detected.

## Communities (102 total, 29 thin omitted)

### Community 0 - "formatting.py + pepinieredesfruitiers.py"
Cohesion: 0.10
Nodes (17): _format(), _format(), _port(), _format(), _texte(), _pot(), _fiches_validees(), _rosa() (+9 more)

### Community 1 - "run.py"
Cohesion: 0.08
Nodes (14): _texte(), _texte(), _prix(), _donnees(), _prix(), _texte(), ecrire(), _adaptateurs() (+6 more)

### Community 2 - "georgesdelbard.py + gaujard.py"
Cohesion: 0.07
Nodes (23): _litres(), _texte(), _texte(), _hauteur(), _texte(), lire_fiche(), _prix(), _texte() (+15 more)

### Community 3 - "aquastore.py"
Cohesion: 0.10
Nodes (8): _var(), _variete(), _texte(), _texte(), _var(), _texte(), InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "plantesshopping.py + jardinerie.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _latin(), _texte(), Adaptateur, _latin(), _port(), Bloque, client() (+6 more)

### Community 6 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 9 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 10 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 11 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 12 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 13 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 14 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 15 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 16 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 17 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 18 - "DEMARRAGE.md + extraire_lot.py"
Cohesion: 0.18
Nodes (11): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme) (+3 more)

### Community 19 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 20 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 21 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 22 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 23 - "lejardindepascal.py"
Cohesion: 0.18
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 24 - "naudet.py + formatting.py"
Cohesion: 0.12
Nodes (5): _format_naudet(), _txt(), _prix(), _fr(), _nombre()

### Community 25 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 26 - "http.py + aromaticulture.py"
Cohesion: 0.16
Nodes (3): ClientPoli, pause_refus(), Robots

### Community 27 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 29 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 30 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 31 - "jabouin.py + formatting.py"
Cohesion: 0.27
Nodes (7): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete(), Offre

### Community 32 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 33 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 34 - "actualiser.yml + bilan_run.py"
Cohesion: 0.16
Nodes (9): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, fusionner() (+1 more)

### Community 35 - "arborescence.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_arbo(), _deplier(), taille_arbo()

### Community 36 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 37 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 38 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 39 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 40 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 42 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 43 - "attitudejardin.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _contenant(), _prix()

### Community 45 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _produit(), _texte()

### Community 46 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 47 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 48 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.23
Nodes (8): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 49 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 50 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 51 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 53 - "plantandstories.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _contenant(), _format_titre()

### Community 55 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 56 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 57 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 58 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 59 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 63 - "lafermedemargaux.py"
Cohesion: 0.36
Nodes (3): Adaptateur, _porte_greffe(), _texte()

### Community 65 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 67 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 70 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 78 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 79 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 80 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 81 - "aucoindufruit.py"
Cohesion: 0.29
Nodes (3): hauteur_taille(), _objet(), _texte()

### Community 82 - "lejardindeau.py"
Cohesion: 0.43
Nodes (3): _lire_format(), _produit_ld(), _texte()

### Community 86 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 90 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 92 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 93 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 94 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 95 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 96 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 98 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 99 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 449 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `jabouin.py + formatting.py` to `formatting.py + pepinieredesfruitiers.py`, `run.py`, `georgesdelbard.py + gaujard.py`, `aquastore.py`, `plantesshopping.py + jardinerie.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `aatreeshop.py`, `lagreentouch.py`, `clorofila.py`, `jardintropic.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `lejardindepascal.py`, `naudet.py + formatting.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `verdiagarden.py`, `planfor.py`, `serreodelices.py`, `arborescence.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `aromaticulture.py`, `aromatiques.py`, `attitudejardin.py`, `gaujard.py`, `rosesandreeve.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `georgesdelbard.py`, `plantandstories.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `senteursduquercy.py`, `aucoindufruit.py`, `hippuris.py`, `mapepiniere.py`, `rouepepinieres.py`, `SKILL.md`, `bakker.py`, `naudet.py`, `pepinieredesfruitiers.py`, `rayondeserre.py`, `truffaut.py + http.py`, `willemse.py`, `aucoindufruit.py`, `lejardindeau.py`, `lejardindeau.py`, `meillandrichardier.py`, `plantesavenue.py`, `arboriverse.py`, `lapepinieredufruitier.py`, `promessedefleurs.py`, `formatting.py`?**
  _High betweenness centrality (0.177) - this node is a cross-community bridge._
- **Are the 58 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 58 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + pepinieredesfruitiers.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0996488147497805 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `DEMARRAGE.md + verdict_essai.py`, `etape.yml + actualiser.sh`, `actualiser.yml + bilan_run.py`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.139) - this node is a cross-community bridge._
- **Are the 58 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 58 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.083710407239819 - nodes in this community are weakly interconnected._