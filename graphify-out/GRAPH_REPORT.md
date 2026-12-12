# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 69 files · ~67,629 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1052 nodes · 3007 edges · 66 communities (39 shown, 27 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 218 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7c90e53`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml + actualiser.yml
- actualiser.yml
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- corriger_offres.py + lots.py
- notions.py
- lejardindepascal.py + naudet.py
- run.py + export.py
- botanic.py
- clorofila.py
- arborescence.py
- lagreentouch.py
- DEMARRAGE.md + lot.sh
- gammvert.py
- heijnen.py
- leaderplant.py
- bdd.py
- lamaisondubananier.py
- verdiagarden.py
- baisses.py
- plantesshopping.py
- rosesandreeve.py
- test_autre_espece.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- aquastore.py
- jardindupicvert.py
- jardinerie.py
- vegetaleo.py
- decrire_varietes.py
- http.py + arboriverse.py
- promofleur.py
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- jardinnelumbo.py
- jardintropic.py
- mapepiniere.py
- naudet.py
- rouepepinieres.py
- senteursduquercy.py
- bakker.py
- truffaut.py + http.py
- willemse.py
- extraire_lot.py
- foudebassin.py
- plantesavenue.py
- rayondeserre.py
- README.md
- lejardindepascal.py
- meillandrichardier.py
- promessedefleurs.py
- arboriverse.py + formatting.py
- formatting.py
- foudebassin.py
- jardintropic.py
- lejardindepascal.py
- meillandrichardier.py
- naudet.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 155 edges
2. `ClientPoli` - 122 edges
3. `prix_fr()` - 82 edges
4. `contenant()` - 71 edges
5. `InterditParRobots` - 67 edges
6. `repartis()` - 63 edges
7. `taille_contenant()` - 62 edges
8. `hauteur()` - 43 edges
9. `forme()` - 42 edges
10. `lot()` - 26 edges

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

## Communities (66 total, 27 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (18): _format(), _format(), _port(), _format(), _nettoie_latin(), _fiches_validees(), _port(), _format() (+10 more)

### Community 1 - "etape.yml + actualiser.yml"
Cohesion: 0.05
Nodes (42): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, pepinieres, name, on, schedule, workflow_dispatch (+34 more)

### Community 2 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 3 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 4 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 5 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 6 - "corriger_offres.py + lots.py"
Cohesion: 0.11
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Analyse, cle() (+3 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "lejardindepascal.py + naudet.py"
Cohesion: 0.14
Nodes (20): _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _txt(), _texte() (+12 more)

### Community 9 - "run.py + export.py"
Cohesion: 0.12
Nodes (10): ecrire_tsv(), Bloque, Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal() (+2 more)

### Community 10 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 11 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 12 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 13 - "lagreentouch.py"
Cohesion: 0.15
Nodes (7): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur()

### Community 14 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.15
Nodes (13): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés) (+5 more)

### Community 15 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 16 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 17 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 18 - "bdd.py"
Cohesion: 0.22
Nodes (8): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete

### Community 19 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 20 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 21 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 22 - "plantesshopping.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _port(), _prix()

### Community 23 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 24 - "test_autre_espece.py"
Cohesion: 0.21
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 25 - "attitudejardin.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _contenant(), _hauteur(), _prix()

### Community 26 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 28 - "plantandstories.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb()

### Community 29 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 31 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 32 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 33 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 36 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 37 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 38 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 44 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 49 - "extraire_lot.py"
Cohesion: 0.36
Nodes (3): ecrire_especes(), main(), num()

### Community 51 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 53 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 337 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.yml` to `actualiser_mac.yml`?**
  _High betweenness centrality (0.272) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 38 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08177191764978024 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + actualiser.yml` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 38 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml + actualiser.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.04625346901017576 - nodes in this community are weakly interconnected._