# Graph Report - scraper-pepiniere  (2026-12-13)

## Corpus Check
- 80 files · ~80,907 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1224 nodes · 3609 edges · 68 communities (55 shown, 13 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 269 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `efcf97c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + DEMARRAGE.md
- etape.yml + actualiser.yml
- actualiser.yml
- etape.yml
- plantesshopping.py + jardinerie.py
- actualiser_mac.yml
- notions.py
- extraire_lot.py
- botanic.py
- bdd.py + test_autre_espece.py
- clorofila.py
- corriger_offres.py
- jardintropic.py
- lagreentouch.py
- lots.py + export.py
- gammvert.py
- gaujard.py
- georgesdelbard.py
- heijnen.py
- lapepinieredufruitier.py
- run.py
- arborescence.py
- arboriverse.py + formatting.py
- aucoindufruit.py
- jabouin.py + lapepinieredufruitier.py
- lamaisondubananier.py
- lejardindepascal.py
- naudet.py
- rosesandreeve.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- planfor.py
- plantandstories.py
- serreodelices.py
- jardindupicvert.py
- lafermedemargaux.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- aquastore.py
- lejardindeau.py
- decrire_varietes.py
- croux.py
- foudebassin.py
- promessedefleurs.py + jabouin.py
- jardinnelumbo.py
- mapepiniere.py
- truffaut.py + http.py
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- promofleur.py
- rouepepinieres.py
- senteursduquercy.py
- bakker.py
- hippuris.py
- meillandrichardier.py
- rayondeserre.py
- willemse.py
- test_autre_espece.py
- plantesavenue.py
- README.md
- remplacement.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 199 edges
2. `ClientPoli` - 155 edges
3. `prix_fr()` - 103 edges
4. `contenant()` - 87 edges
5. `InterditParRobots` - 83 edges
6. `repartis()` - 75 edges
7. `taille_contenant()` - 74 edges
8. `forme()` - 46 edges
9. `hauteur()` - 45 edges
10. `lot()` - 30 edges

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

## Communities (68 total, 13 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (18): _format(), _format(), _port(), _port(), _texte(), _format(), _fiches_validees(), _format() (+10 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+29 more)

### Community 2 - "etape.yml + actualiser.yml"
Cohesion: 0.05
Nodes (42): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, pepinieres, name, on, schedule, workflow_dispatch (+34 more)

### Community 3 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 4 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 5 - "plantesshopping.py + jardinerie.py"
Cohesion: 0.07
Nodes (11): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _latin(), _port(), _prix() (+3 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "extraire_lot.py"
Cohesion: 0.14
Nodes (10): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire(), ecrire_especes(), main(), num() (+2 more)

### Community 9 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 10 - "bdd.py + test_autre_espece.py"
Cohesion: 0.15
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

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

### Community 15 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 16 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 17 - "gaujard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 18 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 19 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 20 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 21 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 22 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 23 - "arboriverse.py + formatting.py"
Cohesion: 0.22
Nodes (6): Adaptateur, _texte(), Adaptateur, frais_port(), _frais_port(), Offre

### Community 24 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 25 - "jabouin.py + lapepinieredufruitier.py"
Cohesion: 0.24
Nodes (7): _cle(), _grille(), _num(), _texte(), _variete(), _format(), _hauteur()

### Community 26 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 27 - "lejardindepascal.py"
Cohesion: 0.19
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 28 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 29 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 30 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 31 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 32 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 33 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 34 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 35 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 36 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 37 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 38 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 39 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 40 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 41 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 42 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 43 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 44 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 46 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 48 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 50 - "truffaut.py + http.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _port(), _texte()

### Community 51 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 52 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 55 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 58 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 63 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 64 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 65 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 376 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.yml` to `actualiser_mac.yml`?**
  _High betweenness centrality (0.245) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 49 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07817884999093053 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + actualiser.yml` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.240) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 49 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05263157894736842 - nodes in this community are weakly interconnected._