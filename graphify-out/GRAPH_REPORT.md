# Graph Report - scraper-pepiniere  (2026-12-10)

## Corpus Check
- 65 files · ~64,043 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 993 nodes · 2824 edges · 54 communities (39 shown, 15 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 204 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b0f9a40`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + DEMARRAGE.md
- plantandstories.py + verdiagarden.py
- actualiser.yml
- etape.yml + actualiser.yml
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- run.py + export.py
- lagreentouch.py
- clorofila.py
- corriger_offres.py
- jardintropic.py
- extraire_lot.py
- gammvert.py
- heijnen.py
- leaderplant.py
- lamaisondubananier.py
- naudet.py
- plantesshopping.py
- rosesandreeve.py
- baisses.py
- bdd.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- lots.py + reparer_lots.py
- jardindupicvert.py
- vegetaleo.py
- jardinerie.py
- lejardindepascal.py
- http.py + arboriverse.py
- croux.py
- mapepiniere.py
- promofleur.py
- PASSATION.md
- chateldesvivaces.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- bakker.py
- meillandrichardier.py
- rayondeserre.py
- willemse.py
- plantesavenue.py
- README.md
- arboriverse.py + formatting.py
- promessedefleurs.py
- arborescence.py
- remplacement.py
- formatting.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 143 edges
2. `ClientPoli` - 113 edges
3. `prix_fr()` - 76 edges
4. `contenant()` - 67 edges
5. `InterditParRobots` - 63 edges
6. `repartis()` - 61 edges
7. `taille_contenant()` - 60 edges
8. `hauteur()` - 43 edges
9. `forme()` - 42 edges
10. `lot()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `Vente par lot (colonne Q « Lot » d'Offres)` --references--> `regrouper_lots()`  [EXTRACTED]
  DEMARRAGE.md → core/lots.py
- `Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues)` --references--> `variete_du_titre()`  [INFERRED]
  DEMARRAGE.md → core/matching.py
- `Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer` --references--> `main()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py
- `Adaptateur` --uses--> `Offre`  [INFERRED]
  adapters/arborescence.py → core/formatting.py

## Import Cycles
- None detected.

## Communities (54 total, 15 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.10
Nodes (16): _format(), _format(), _port(), _fiches_validees(), _port(), _format(), contenant(), forme() (+8 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (44): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), est_candidat() (+36 more)

### Community 2 - "plantandstories.py + verdiagarden.py"
Cohesion: 0.06
Nodes (24): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _sans_zeros(), _groupe(), Adaptateur (+16 more)

### Community 3 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 4 - "etape.yml + actualiser.yml"
Cohesion: 0.05
Nodes (38): env, BRANCHE, pepinieres, name, on, schedule, workflow_dispatch, default (+30 more)

### Community 5 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 9 - "run.py + export.py"
Cohesion: 0.12
Nodes (9): ecrire_tsv(), Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main() (+1 more)

### Community 10 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 11 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 12 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 13 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 14 - "extraire_lot.py"
Cohesion: 0.20
Nodes (5): lire(), main(), num(), lire(), main()

### Community 15 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 16 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 17 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 18 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 19 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 20 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 21 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 22 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 23 - "bdd.py"
Cohesion: 0.21
Nodes (8): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete

### Community 24 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 25 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 26 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 27 - "lots.py + reparer_lots.py"
Cohesion: 0.24
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 28 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 29 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 30 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 31 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 36 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 37 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 38 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 45 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 47 - "arboriverse.py + formatting.py"
Cohesion: 0.57
Nodes (3): Adaptateur, _texte(), Offre

### Community 50 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 324 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.yml` to `matching.py + DEMARRAGE.md`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.285) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 35 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09532681260673809 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `matching.py + DEMARRAGE.md` to `etape.yml + actualiser.yml`?**
  _High betweenness centrality (0.271) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05501165501165501 - nodes in this community are weakly interconnected._