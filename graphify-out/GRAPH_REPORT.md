# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 71 files · ~69,420 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1077 nodes · 3102 edges · 54 communities (43 shown, 11 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 227 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1df46b0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- arborescence.py + heijnen.py
- matching.py + DEMARRAGE.md
- aquastore.py + croux.py
- etape.yml + actualiser.yml
- actualiser.yml
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- corriger_offres.py
- lagreentouch.py
- clorofila.py
- jardintropic.py
- extraire_lot.py
- lots.py + export.py
- test_autre_espece.py + bdd.py
- gammvert.py
- run.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- jardindupicvert.py
- lamaisondubananier.py
- leaderplant.py
- vegetaleo.py
- remplacement.py + resume.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- naudet.py
- bdd.py
- foudebassin.py
- jardinnelumbo.py
- promofleur.py
- truffaut.py + http.py
- PASSATION.md
- chateldesvivaces.py
- hippuris.py + formatting.py
- rouepepinieres.py
- senteursduquercy.py
- bakker.py
- rayondeserre.py
- willemse.py
- plantesavenue.py
- README.md
- meillandrichardier.py
- promessedefleurs.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 163 edges
2. `ClientPoli` - 128 edges
3. `prix_fr()` - 84 edges
4. `contenant()` - 73 edges
5. `InterditParRobots` - 69 edges
6. `repartis()` - 65 edges
7. `taille_contenant()` - 64 edges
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
- `Adaptateur` --uses--> `Offre`  [INFERRED]
  adapters/aquastore.py → core/formatting.py

## Import Cycles
- None detected.

## Communities (54 total, 11 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (19): _format(), _format(), _port(), _texte(), _texte(), _contenant(), _fiches_validees(), _port() (+11 more)

### Community 1 - "arborescence.py + heijnen.py"
Cohesion: 0.05
Nodes (28): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), Adaptateur, _contenant() (+20 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (37): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+29 more)

### Community 3 - "aquastore.py + croux.py"
Cohesion: 0.06
Nodes (13): Adaptateur, _num(), _texte(), _var(), Adaptateur, _texte(), Adaptateur, _texte() (+5 more)

### Community 4 - "etape.yml + actualiser.yml"
Cohesion: 0.05
Nodes (42): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, pepinieres, name, on, schedule, workflow_dispatch (+34 more)

### Community 5 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 6 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 9 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 10 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 11 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 12 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 13 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 14 - "extraire_lot.py"
Cohesion: 0.18
Nodes (9): frais_port(), _frais_port(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), lire(), ecrire_especes(), main() (+1 more)

### Community 15 - "lots.py + export.py"
Cohesion: 0.18
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 16 - "test_autre_espece.py + bdd.py"
Cohesion: 0.18
Nodes (5): Plante, Variete, AutreEspece, HorsPlante, plante()

### Community 17 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 18 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 19 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 20 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 21 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 22 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 23 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 24 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 25 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 26 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 27 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 28 - "leaderplant.py"
Cohesion: 0.23
Nodes (4): Adaptateur, ligne(), _port(), _texte()

### Community 29 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 30 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 31 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 32 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 33 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 35 - "bdd.py"
Cohesion: 0.26
Nodes (6): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste()

### Community 36 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 37 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 40 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 41 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 42 - "hippuris.py + formatting.py"
Cohesion: 0.38
Nodes (4): Adaptateur, nom_corrige(), _texte(), Offre

### Community 43 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 48 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 49 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 341 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.yml` to `actualiser_mac.yml`?**
  _High betweenness centrality (0.258) - this node is a cross-community bridge._
- **Are the 40 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 40 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08393895348837209 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + actualiser.yml` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.245) - this node is a cross-community bridge._
- **Are the 40 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 40 INFERRED edges - model-reasoned connections that need verification._
- **Should `arborescence.py + heijnen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05048076923076923 - nodes in this community are weakly interconnected._