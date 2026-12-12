# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 75 files · ~74,187 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1140 nodes · 3328 edges · 75 communities (59 shown, 16 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 246 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e842361`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- matching.py + DEMARRAGE.md
- etape.yml + baisses.py
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- lagreentouch.py
- jabouin.py + arborescence.py
- clorofila.py
- corriger_offres.py
- heijnen.py
- jardintropic.py
- lapepinieredufruitier.py
- lots.py + export.py
- gammvert.py
- leaderplant.py
- bdd.py
- lamaisondubananier.py
- naudet.py
- plantesshopping.py
- verdiagarden.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- test_autre_espece.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- remplacement.py + resume.py
- aquastore.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- http.py + arboriverse.py
- croux.py
- foudebassin.py
- hippuris.py
- jardinnelumbo.py
- mapepiniere.py
- meillandrichardier.py
- promofleur.py
- extraire_lot.py + DEMARRAGE.md
- decrire_varietes.py
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- bakker.py
- rayondeserre.py
- willemse.py
- plantesavenue.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- README.md
- arborescence.py
- arboriverse.py + formatting.py
- promessedefleurs.py
- actualiser.yml
- arborescence.py
- corriger_offres.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- formatting.py
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 179 edges
2. `ClientPoli` - 140 edges
3. `prix_fr()` - 92 edges
4. `contenant()` - 79 edges
5. `InterditParRobots` - 77 edges
6. `repartis()` - 69 edges
7. `taille_contenant()` - 68 edges
8. `forme()` - 46 edges
9. `hauteur()` - 45 edges
10. `lot()` - 28 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `Vente par lot (colonne Q « Lot » d'Offres)` --references--> `regrouper_lots()`  [EXTRACTED]
  DEMARRAGE.md → core/lots.py
- `Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues)` --references--> `variete_du_titre()`  [INFERRED]
  DEMARRAGE.md → core/matching.py
- `Autre espèce rapprochée par la variété : refusée si c'est l'espèce d'une autre fiche de la BDD` --references--> `ecrire_especes()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py
- `Adaptateur` --uses--> `Offre`  [INFERRED]
  adapters/aquastore.py → core/formatting.py

## Import Cycles
- None detected.

## Communities (75 total, 16 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.07
Nodes (26): _format(), _format(), _attribut(), _port(), _format(), _fiches_validees(), _port(), _format() (+18 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (37): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+29 more)

### Community 2 - "etape.yml + baisses.py"
Cohesion: 0.06
Nodes (37): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+29 more)

### Community 3 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 7 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 8 - "jabouin.py + arborescence.py"
Cohesion: 0.19
Nodes (8): _deplier(), Adaptateur, _cle(), _grille(), _num(), _texte(), _variete(), _sans_zeros()

### Community 9 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 10 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 11 - "heijnen.py"
Cohesion: 0.19
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 12 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 13 - "lapepinieredufruitier.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 14 - "lots.py + export.py"
Cohesion: 0.18
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 15 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 16 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 17 - "bdd.py"
Cohesion: 0.22
Nodes (8): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete

### Community 18 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 19 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 20 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 21 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 22 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 23 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 24 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 25 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 26 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 27 - "test_autre_espece.py"
Cohesion: 0.21
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 28 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 29 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 30 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 31 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 32 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 33 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 34 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 35 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 38 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 39 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 40 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 42 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 44 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.29
Nodes (6): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), ecrire_especes(), main(), num()

### Community 45 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 46 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 47 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 49 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 55 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 56 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): CHOIX, steps, env, id, run, uses, with, ref

### Community 57 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 58 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 59 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 60 - "arborescence.py"
Cohesion: 0.29
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 61 - "arboriverse.py + formatting.py"
Cohesion: 0.57
Nodes (3): Adaptateur, _texte(), Offre

### Community 63 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 66 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 67 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 68 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 69 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 70 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 72 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 355 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + baisses.py` to `actualiser_mac.yml`, `actualiser.yml`?**
  _High betweenness centrality (0.246) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 44 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06666085744161729 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + baisses.py` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.240) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 44 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.06312098188194039 - nodes in this community are weakly interconnected._