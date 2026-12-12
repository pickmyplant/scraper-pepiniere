# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 67 files · ~65,506 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1026 nodes · 2915 edges · 66 communities (51 shown, 15 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 211 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `006a726`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- etape.yml + DEMARRAGE.md
- notions.py
- botanic.py
- bdd.py + extraire_lot.py
- run.py + export.py
- decrire_varietes.py + lejardindepascal.py
- lots.py
- clorofila.py
- corriger_offres.py
- jardintropic.py
- lagreentouch.py
- test_autre_espece.py + bdd.py
- gammvert.py
- heijnen.py
- leaderplant.py
- arborescence.py
- lamaisondubananier.py
- verdiagarden.py
- baisses.py
- aquastore.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- jardindupicvert.py
- vegetaleo.py
- jardinerie.py
- lejardindepascal.py
- naudet.py
- http.py + arboriverse.py
- mapepiniere.py
- plantesshopping.py
- promofleur.py
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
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
- arboriverse.py + formatting.py
- meillandrichardier.py
- promessedefleurs.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- formatting.py
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 147 edges
2. `ClientPoli` - 116 edges
3. `prix_fr()` - 78 edges
4. `contenant()` - 69 edges
5. `InterditParRobots` - 65 edges
6. `repartis()` - 61 edges
7. `taille_contenant()` - 60 edges
8. `hauteur()` - 43 edges
9. `forme()` - 42 edges
10. `lot()` - 24 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `Vente par lot (colonne Q « Lot » d'Offres)` --references--> `regrouper_lots()`  [EXTRACTED]
  DEMARRAGE.md → core/lots.py
- `Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues)` --references--> `variete_du_titre()`  [INFERRED]
  DEMARRAGE.md → core/matching.py
- `Autre espèce rapprochée par la variété : refusée si c'est l'espèce d'une autre fiche de la BDD` --references--> `ecrire_especes()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py
- `Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer` --references--> `main()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py

## Import Cycles
- None detected.

## Communities (66 total, 15 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.09
Nodes (18): _format(), _format(), _port(), _texte(), _port(), _fiches_validees(), _port(), _format() (+10 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (41): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+33 more)

### Community 2 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "etape.yml + DEMARRAGE.md"
Cohesion: 0.07
Nodes (28): Actualisation automatique (prix, stocks), sans Claude, required, required, type, env, BRANCHE, required, type (+20 more)

### Community 5 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 7 - "bdd.py + extraire_lot.py"
Cohesion: 0.16
Nodes (10): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), lire(), ecrire_especes() (+2 more)

### Community 8 - "run.py + export.py"
Cohesion: 0.13
Nodes (9): ecrire_tsv(), Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main() (+1 more)

### Community 9 - "decrire_varietes.py + lejardindepascal.py"
Cohesion: 0.16
Nodes (10): _sans_zeros(), _groupe(), _format_naudet(), _latin(), extraire(), lire_site(), main(), metres() (+2 more)

### Community 10 - "lots.py"
Cohesion: 0.16
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 11 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 12 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 13 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 14 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 15 - "test_autre_espece.py + bdd.py"
Cohesion: 0.18
Nodes (5): Plante, Variete, AutreEspece, HorsPlante, plante()

### Community 16 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 17 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 18 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 19 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 20 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 21 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 22 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 23 - "aquastore.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 24 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 25 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 26 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 27 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 28 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 29 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 30 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 31 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 32 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 36 - "plantesshopping.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 38 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 39 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 40 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 42 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 48 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 49 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): CHOIX, steps, env, id, run, uses, with, ref

### Community 50 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 51 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 52 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 53 - "arboriverse.py + formatting.py"
Cohesion: 0.57
Nodes (3): Adaptateur, _texte(), Offre

### Community 56 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 57 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 58 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 59 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 60 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 61 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 63 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 332 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + DEMARRAGE.md` to `actualiser.yml`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.297) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 36 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0872258064516129 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + DEMARRAGE.md` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.280) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05853174603174603 - nodes in this community are weakly interconnected._