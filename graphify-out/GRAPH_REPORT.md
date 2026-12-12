# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 79 files · ~79,604 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1208 nodes · 3559 edges · 76 communities (62 shown, 14 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 265 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b612db8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- bdd.py + test_autre_espece.py
- jabouin.py + arborescence.py
- clorofila.py
- corriger_offres.py
- http.py + promessedefleurs.py
- jardintropic.py
- lagreentouch.py
- lots.py + export.py
- gammvert.py
- gaujard.py
- georgesdelbard.py
- heijnen.py
- lapepinieredufruitier.py
- leaderplant.py
- lamaisondubananier.py
- lejardindepascal.py
- naudet.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- extraire_lot.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- aucoindufruit.py
- chateldesvivaces.py
- jardindupicvert.py
- lafermedemargaux.py
- santonine.py
- vegetaleo.py
- aquastore.py
- jardinerie.py
- lejardindeau.py
- decrire_varietes.py
- bakker.py
- croux.py
- foudebassin.py
- hippuris.py
- jardinnelumbo.py
- mapepiniere.py
- promofleur.py
- truffaut.py + http.py
- etape.yml
- remplacement.py + resume.py
- PASSATION.md
- pepinieredesfruitiers.py
- rouepepinieres.py
- senteursduquercy.py
- meillandrichardier.py
- rayondeserre.py
- willemse.py
- etape.yml + actualiser.sh
- test_autre_espece.py
- plantesavenue.py
- actualiser.yml
- README.md
- arborescence.py
- arboriverse.py + formatting.py
- DEMARRAGE.md
- actualiser.yml
- arborescence.py
- DEMARRAGE.md
- etape.yml
- lapepinieredufruitier.py
- formatting.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 195 edges
2. `ClientPoli` - 152 edges
3. `prix_fr()` - 101 edges
4. `contenant()` - 85 edges
5. `InterditParRobots` - 81 edges
6. `repartis()` - 75 edges
7. `taille_contenant()` - 74 edges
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
- `Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer` --references--> `main()`  [EXTRACTED]
  DEMARRAGE.md → outils/extraire_lot.py

## Import Cycles
- None detected.

## Communities (76 total, 14 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.07
Nodes (24): _format(), _attribut(), _texte(), _format(), _fiches_validees(), _format(), contenant(), forme() (+16 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+29 more)

### Community 2 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 3 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "notions.py"
Cohesion: 0.10
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 7 - "bdd.py + test_autre_espece.py"
Cohesion: 0.15
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 8 - "jabouin.py + arborescence.py"
Cohesion: 0.19
Nodes (8): _deplier(), hauteur_taille(), Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 9 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 10 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 11 - "http.py + promessedefleurs.py"
Cohesion: 0.15
Nodes (3): Adaptateur, ClientPoli, Robots

### Community 12 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 13 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 14 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 15 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 16 - "gaujard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 17 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 18 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 19 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 20 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 21 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 22 - "lejardindepascal.py"
Cohesion: 0.19
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 23 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 24 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 25 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 26 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 27 - "extraire_lot.py"
Cohesion: 0.23
Nodes (4): lire(), ecrire_especes(), main(), num()

### Community 28 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 29 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 30 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 31 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 32 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 33 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 34 - "chateldesvivaces.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 35 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 36 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 37 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 38 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 39 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 40 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 41 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 42 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 43 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _format(), _texte()

### Community 45 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 46 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 47 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 50 - "truffaut.py + http.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _port(), _texte()

### Community 51 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 52 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 53 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 55 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 60 - "etape.yml + actualiser.sh"
Cohesion: 0.25
Nodes (6): env, BRANCHE, name, echec_non_lance(), actualiser.sh script, publier_releves.sh script

### Community 62 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 63 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 64 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 65 - "arborescence.py"
Cohesion: 0.29
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 66 - "arboriverse.py + formatting.py"
Cohesion: 0.57
Nodes (3): Adaptateur, _texte(), Offre

### Community 67 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 68 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 70 - "DEMARRAGE.md"
Cohesion: 0.50
Nodes (4): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur)

### Community 71 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 372 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser.yml`, `actualiser_mac.yml`, `etape.yml + actualiser.sh`?**
  _High betweenness centrality (0.229) - this node is a cross-community bridge._
- **Are the 48 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 48 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07088502894954508 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.219) - this node is a cross-community bridge._
- **Are the 48 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 48 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05263157894736842 - nodes in this community are weakly interconnected._