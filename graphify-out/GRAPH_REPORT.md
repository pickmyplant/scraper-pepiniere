# Graph Report - scraper-pepiniere  (2026-12-13)

## Corpus Check
- 81 files · ~82,171 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1240 nodes · 3665 edges · 73 communities (55 shown, 18 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 275 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `677fdbe`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + DEMARRAGE.md
- etape.yml + actualiser.yml
- actualiser.yml
- etape.yml
- actualiser_mac.yml
- bdd.py + test_autre_espece.py
- notions.py
- corriger_offres.py
- botanic.py
- jabouin.py + gaujard.py
- lapepinieredufruitier.py
- clorofila.py
- heijnen.py
- jardintropic.py
- lagreentouch.py
- extraire_lot.py
- lots.py + export.py
- gammvert.py
- georgesdelbard.py
- http.py + jabouin.py
- run.py
- lamaisondubananier.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- planfor.py
- plantesshopping.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- aquastore.py
- aucoindufruit.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- plantandstories.py
- decrire_varietes.py
- croux.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- meillandrichardier.py
- truffaut.py + http.py
- PASSATION.md
- chateldesvivaces.py
- naudet.py
- pepinieredesfruitiers.py
- promessedefleurs.py
- promofleur.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md
- bakker.py
- foudebassin.py
- hippuris.py
- rayondeserre.py
- willemse.py
- arborescence.py
- plantesavenue.py
- README.md
- arborescence.py
- arboriverse.py
- remplacement.py
- jabouin.py + formatting.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 203 edges
2. `ClientPoli` - 158 edges
3. `prix_fr()` - 105 edges
4. `contenant()` - 89 edges
5. `InterditParRobots` - 85 edges
6. `repartis()` - 75 edges
7. `taille_contenant()` - 74 edges
8. `hauteur()` - 47 edges
9. `forme()` - 46 edges
10. `lot()` - 30 edges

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

## Communities (73 total, 18 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (19): _format(), hauteur_taille(), _format(), _port(), _port(), _txt(), _format(), _contenant() (+11 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.05
Nodes (34): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+26 more)

### Community 2 - "etape.yml + actualiser.yml"
Cohesion: 0.05
Nodes (42): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, pepinieres, name, on, schedule, workflow_dispatch (+34 more)

### Community 3 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 4 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 5 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 6 - "bdd.py + test_autre_espece.py"
Cohesion: 0.11
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 9 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 10 - "jabouin.py + gaujard.py"
Cohesion: 0.15
Nodes (11): _format(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte() (+3 more)

### Community 11 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 12 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 13 - "heijnen.py"
Cohesion: 0.19
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 14 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 15 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 16 - "extraire_lot.py"
Cohesion: 0.18
Nodes (7): frais_port(), _frais_port(), ecrire_especes(), main(), num(), lire(), main()

### Community 17 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 18 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 19 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 20 - "http.py + jabouin.py"
Cohesion: 0.16
Nodes (3): Bloque, ClientPoli, Robots

### Community 21 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 22 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 23 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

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

### Community 28 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 29 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 30 - "plantesshopping.py"
Cohesion: 0.20
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 31 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 33 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 34 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 35 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 36 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 37 - "aucoindufruit.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 39 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 40 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 41 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 42 - "plantandstories.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _format_titre(), _hauteur(), _nb(), _texte()

### Community 43 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 45 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 48 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 49 - "truffaut.py + http.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _port(), _texte()

### Community 50 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 51 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 56 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 58 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 61 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 65 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 66 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 67 - "arborescence.py"
Cohesion: 0.29
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 69 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

## Knowledge Gaps
- **2 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 380 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.yml` to `actualiser_mac.yml`?**
  _High betweenness centrality (0.220) - this node is a cross-community bridge._
- **Are the 50 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 50 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07490540075679394 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `etape.yml + actualiser.yml` to `matching.py + DEMARRAGE.md`?**
  _High betweenness centrality (0.218) - this node is a cross-community bridge._
- **Are the 50 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 50 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05241090146750524 - nodes in this community are weakly interconnected._