# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 68 files · ~67,095 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1039 nodes · 2967 edges · 64 communities (51 shown, 13 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 213 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6792549`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- leaderplant.py + foudebassin.py
- baisses.py + run.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- notions.py
- corriger_offres.py
- DEMARRAGE.md + lot.sh
- botanic.py
- clorofila.py
- heijnen.py
- jardintropic.py
- lagreentouch.py
- lots.py + export.py
- arborescence.py + lejardindepascal.py
- gammvert.py
- bdd.py
- etape.yml
- plantesshopping.py
- verdiagarden.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- test_autre_espece.py
- jardindupicvert.py
- lamaisondubananier.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- naudet.py
- decrire_varietes.py
- http.py + arboriverse.py
- croux.py
- meillandrichardier.py
- promofleur.py
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- rouepepinieres.py
- truffaut.py + http.py
- bakker.py
- mapepiniere.py
- willemse.py
- plantesavenue.py
- extraire_lot.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- README.md
- promessedefleurs.py
- actualiser.yml
- arborescence.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- formatting.py
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 151 edges
2. `ClientPoli` - 119 edges
3. `prix_fr()` - 80 edges
4. `contenant()` - 69 edges
5. `repartis()` - 65 edges
6. `taille_contenant()` - 64 edges
7. `InterditParRobots` - 63 edges
8. `hauteur()` - 43 edges
9. `forme()` - 42 edges
10. `lot()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `Vente par lot (colonne Q « Lot » d'Offres)` --references--> `regrouper_lots()`  [EXTRACTED]
  DEMARRAGE.md → core/lots.py
- `Autre espèce rapprochée par la variété : refusée si c'est l'espèce d'une autre fiche de la BDD` --references--> `especes_bdd()`  [EXTRACTED]
  DEMARRAGE.md → core/matching.py
- `Autre espèce rapprochée par la variété : refusée si c'est l'espèce d'une autre fiche de la BDD` --references--> `autre_espece()`  [EXTRACTED]
  DEMARRAGE.md → core/matching.py
- `Offres mal identifiées (variété notée par une couleur ou une forme)` --references--> `variete_fiches()`  [EXTRACTED]
  DEMARRAGE.md → core/matching.py

## Import Cycles
- None detected.

## Communities (64 total, 13 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (21): _format(), _format(), _contenant(), _port(), _texte(), _port(), _texte(), _fiches_validees() (+13 more)

### Community 1 - "leaderplant.py + foudebassin.py"
Cohesion: 0.05
Nodes (17): Adaptateur, _texte(), Adaptateur, _format(), _texte(), Adaptateur, ligne(), _hauteur() (+9 more)

### Community 2 - "baisses.py + run.py"
Cohesion: 0.06
Nodes (29): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+21 more)

### Community 3 - "matching.py + DEMARRAGE.md"
Cohesion: 0.10
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 4 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 5 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 6 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 7 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 8 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.13
Nodes (17): Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+9 more)

### Community 9 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _attribut(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 10 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 11 - "heijnen.py"
Cohesion: 0.19
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 12 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 13 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 14 - "lots.py + export.py"
Cohesion: 0.18
Nodes (8): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur)

### Community 15 - "arborescence.py + lejardindepascal.py"
Cohesion: 0.19
Nodes (7): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _sans_zeros(), _format_naudet()

### Community 16 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 17 - "bdd.py"
Cohesion: 0.22
Nodes (8): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete

### Community 18 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 19 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 20 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 21 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 22 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 23 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 24 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 25 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 26 - "test_autre_espece.py"
Cohesion: 0.21
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 27 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 28 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 29 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 30 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 31 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 33 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 36 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 38 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 39 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 40 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 41 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 47 - "extraire_lot.py"
Cohesion: 0.39
Nodes (3): ecrire_especes(), main(), num()

### Community 48 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): CHOIX, steps, env, id, run, uses, with, ref

### Community 49 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 50 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 51 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 53 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 55 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 56 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 57 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 58 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 59 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 61 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 336 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `baisses.py + run.py` to `actualiser_mac.yml`, `actualiser.yml`?**
  _High betweenness centrality (0.286) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 37 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08169350029815146 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `baisses.py + run.py` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.269) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Should `leaderplant.py + foudebassin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05446853516657853 - nodes in this community are weakly interconnected._