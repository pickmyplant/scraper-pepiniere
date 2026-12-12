# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 70 files · ~68,297 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1063 nodes · 3047 edges · 70 communities (55 shown, 15 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 223 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0e56fef`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- gammvert.py + jardinnelumbo.py
- etape.yml + baisses.py
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- bdd.py + test_autre_espece.py
- clorofila.py
- DEMARRAGE.md + lot.sh
- corriger_offres.py
- jardintropic.py
- lots.py + export.py
- heijnen.py
- leaderplant.py
- arborescence.py
- lamaisondubananier.py
- naudet.py
- plantesshopping.py
- verdiagarden.py
- extraire_lot.py
- aquastore.py + formatting.py
- attitudejardin.py
- fermedesaintemarthe.py
- lagreentouch.py + lejardindepascal.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- jardindupicvert.py
- vegetaleo.py
- matching.py
- jardinerie.py
- lejardindepascal.py
- decrire_varietes.py
- croux.py
- foudebassin.py
- lagreentouch.py
- mapepiniere.py
- promofleur.py
- truffaut.py + http.py
- matching.py + DEMARRAGE.md
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- bakker.py
- hippuris.py
- meillandrichardier.py
- rayondeserre.py
- willemse.py
- DEMARRAGE.md + matching.py
- test_autre_espece.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- README.md
- matching.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- formatting.py
- matching.py
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 159 edges
2. `ClientPoli` - 125 edges
3. `prix_fr()` - 82 edges
4. `contenant()` - 71 edges
5. `InterditParRobots` - 69 edges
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
- `Offres mal identifiées (variété notée par une couleur ou une forme)` --references--> `variete_fiches()`  [EXTRACTED]
  DEMARRAGE.md → core/matching.py
- `Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues)` --references--> `variete_du_titre()`  [INFERRED]
  DEMARRAGE.md → core/matching.py
- `Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres` --references--> `latin_sur_fiche()`  [EXTRACTED]
  DEMARRAGE.md → core/matching.py

## Import Cycles
- None detected.

## Communities (70 total, 15 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.08
Nodes (22): _format(), _format(), _port(), _port(), _format(), contenant(), forme(), _fr() (+14 more)

### Community 1 - "gammvert.py + jardinnelumbo.py"
Cohesion: 0.06
Nodes (17): Adaptateur, _texte(), Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte() (+9 more)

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
Cohesion: 0.10
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 7 - "bdd.py + test_autre_espece.py"
Cohesion: 0.15
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 8 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 9 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.13
Nodes (14): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés) (+6 more)

### Community 10 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 11 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 12 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 13 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 14 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 15 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 16 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 17 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 18 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 19 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 20 - "extraire_lot.py"
Cohesion: 0.23
Nodes (4): lire(), ecrire_especes(), main(), num()

### Community 21 - "aquastore.py + formatting.py"
Cohesion: 0.27
Nodes (5): Adaptateur, _num(), _texte(), _var(), Offre

### Community 22 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 23 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 24 - "lagreentouch.py + lejardindepascal.py"
Cohesion: 0.20
Nodes (7): _contenant(), _format_titre(), _hauteur(), _nb(), _texte(), _sans_zeros(), _groupe()

### Community 25 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 26 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 27 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 28 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 29 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 30 - "matching.py"
Cohesion: 0.23
Nodes (8): candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), latin_sur_fiche(), noms_latins(), norm()

### Community 31 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 32 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 33 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 35 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 36 - "lagreentouch.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _port(), _producteur()

### Community 40 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 41 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 42 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 43 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 45 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 48 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 52 - "DEMARRAGE.md + matching.py"
Cohesion: 0.33
Nodes (6): autre_espece(), especes_bdd(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 54 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): CHOIX, steps, env, id, run, uses, with, ref

### Community 55 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 56 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 57 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 58 - "matching.py"
Cohesion: 0.33
Nodes (4): hors_plante(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 59 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 60 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 61 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 62 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 63 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 64 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 67 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 338 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + baisses.py` to `actualiser.yml`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.262) - this node is a cross-community bridge._
- **Are the 39 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 39 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07919389978213508 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + baisses.py` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.256) - this node is a cross-community bridge._
- **Are the 39 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 39 INFERRED edges - model-reasoned connections that need verification._
- **Should `gammvert.py + jardinnelumbo.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05656565656565657 - nodes in this community are weakly interconnected._