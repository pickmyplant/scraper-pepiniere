# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 73 files · ~71,427 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1109 nodes · 3214 edges · 64 communities (53 shown, 11 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 238 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d695650`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- jardinnelumbo.py + senteursduquercy.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- lagreentouch.py
- clorofila.py
- run.py
- extraire_lot.py
- corriger_offres.py
- jardintropic.py
- DEMARRAGE.md + lot.sh
- test_autre_espece.py + bdd.py
- arborescence.py + foudebassin.py
- gammvert.py
- heijnen.py
- leaderplant.py
- lots.py + export.py
- aucoindufruit.py
- plantesshopping.py
- santonine.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- http.py + hippuris.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- jardindupicvert.py
- lamaisondubananier.py
- vegetaleo.py
- aquastore.py
- jardinerie.py
- lejardindeau.py
- naudet.py
- bdd.py
- promofleur.py
- etape.yml
- decrire_varietes.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- lejardindepascal.py
- rouepepinieres.py
- truffaut.py + http.py
- mapepiniere.py
- meillandrichardier.py
- willemse.py
- etape.yml + actualiser.sh
- plantesavenue.py
- actualiser.yml
- README.md
- promessedefleurs.py
- DEMARRAGE.md
- actualiser.yml
- arborescence.py
- remplacement.py
- etape.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 171 edges
2. `ClientPoli` - 134 edges
3. `prix_fr()` - 88 edges
4. `contenant()` - 77 edges
5. `InterditParRobots` - 73 edges
6. `repartis()` - 67 edges
7. `taille_contenant()` - 66 edges
8. `hauteur()` - 43 edges
9. `forme()` - 42 edges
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
- `Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer` --references--> `main()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py

## Import Cycles
- None detected.

## Communities (64 total, 11 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (21): _format(), _format(), _port(), _texte(), _sans_zeros(), _texte(), _texte(), _format_naudet() (+13 more)

### Community 1 - "jardinnelumbo.py + senteursduquercy.py"
Cohesion: 0.05
Nodes (19): Adaptateur, _texte(), Adaptateur, _texte(), Adaptateur, _texte(), Adaptateur, nom_corrige() (+11 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.09
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 3 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 4 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 5 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 6 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 7 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 8 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 9 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 10 - "run.py"
Cohesion: 0.15
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 11 - "extraire_lot.py"
Cohesion: 0.19
Nodes (6): lire(), ecrire_especes(), main(), num(), lire(), main()

### Community 12 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 13 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 14 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.14
Nodes (14): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés) (+6 more)

### Community 15 - "test_autre_espece.py + bdd.py"
Cohesion: 0.18
Nodes (5): Plante, Variete, AutreEspece, HorsPlante, plante()

### Community 16 - "arborescence.py + foudebassin.py"
Cohesion: 0.19
Nodes (7): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _format(), option_grisee()

### Community 17 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 18 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 19 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 20 - "lots.py + export.py"
Cohesion: 0.21
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 21 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 22 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 23 - "santonine.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 24 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 25 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 26 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 27 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 28 - "http.py + hippuris.py"
Cohesion: 0.19
Nodes (3): Bloque, ClientPoli, Robots

### Community 29 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 30 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 31 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 32 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 33 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 34 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 35 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 36 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 37 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 39 - "bdd.py"
Cohesion: 0.26
Nodes (6): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste()

### Community 41 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 42 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 43 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 44 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 47 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 52 - "etape.yml + actualiser.sh"
Cohesion: 0.25
Nodes (6): env, BRANCHE, name, echec_non_lance(), actualiser.sh script, publier_releves.sh script

### Community 53 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 54 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 55 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 57 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 58 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 60 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 61 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 347 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser.yml`, `etape.yml + actualiser.sh`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 42 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0772599311854864 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.251) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `jardinnelumbo.py + senteursduquercy.py` be split into smaller, more focused modules?**
  _Cohesion score 0.050921861281826165 - nodes in this community are weakly interconnected._