# Graph Report - scraper-pepiniere  (2026-12-13)

## Corpus Check
- 82 files · ~83,578 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1258 nodes · 3730 edges · 77 communities (60 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 281 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5862782`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- jardintropic.py + formatting.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- notions.py
- corriger_offres.py
- botanic.py
- jardinerie.py + rouepepinieres.py
- bdd.py + test_autre_espece.py
- lapepinieredufruitier.py
- clorofila.py
- heijnen.py
- lagreentouch.py
- arborescence.py
- lots.py + export.py
- DEMARRAGE.md + lot.sh
- gammvert.py
- plantearomatique.py
- serreodelices.py
- run.py
- http.py + arboriverse.py
- aucoindufruit.py
- georgesdelbard.py
- plantesshopping.py
- santonine.py
- verdiagarden.py
- baisses.py
- aquastore.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- aromaticulture.py
- promessedefleurs.py + croux.py
- georgesdelbard.py
- jardindupicvert.py
- lamaisondubananier.py
- vegetaleo.py
- gaujard.py
- leaderplant.py
- lejardindeau.py
- lejardindepascal.py
- naudet.py
- decrire_varietes.py
- arboriverse.py + formatting.py
- foudebassin.py
- gaujard.py + leaderplant.py
- hippuris.py
- jardinnelumbo.py
- mapepiniere.py
- promofleur.py
- extraire_lot.py + DEMARRAGE.md
- etape.yml
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- pepinieredesfruitiers.py
- senteursduquercy.py
- truffaut.py + http.py
- bakker.py
- meillandrichardier.py
- rayondeserre.py
- senteursduquercy.py
- willemse.py
- etape.yml + actualiser.sh
- test_autre_espece.py
- plantesavenue.py
- actualiser.yml
- README.md
- promessedefleurs.py
- DEMARRAGE.md
- actualiser.yml
- etape.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 207 edges
2. `ClientPoli` - 161 edges
3. `prix_fr()` - 107 edges
4. `contenant()` - 91 edges
5. `InterditParRobots` - 87 edges
6. `repartis()` - 75 edges
7. `taille_contenant()` - 74 edges
8. `hauteur()` - 49 edges
9. `forme()` - 46 edges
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

## Communities (77 total, 17 thin omitted)

### Community 0 - "jardintropic.py + formatting.py"
Cohesion: 0.06
Nodes (26): _format(), _format(), _port(), _port(), Adaptateur, _format(), lot_jardintropic(), _nettoie_latin() (+18 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.09
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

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
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 7 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 8 - "jardinerie.py + rouepepinieres.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _prix(), _texte()

### Community 9 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 10 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 11 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 12 - "heijnen.py"
Cohesion: 0.19
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 13 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 14 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 15 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 16 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.13
Nodes (12): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, Règles essentielles, État, Onglet Livraison : frais de port par pépinière (PMP.port), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros) (+4 more)

### Community 17 - "gammvert.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 23 - "gammvert.py"
Cohesion: 0.21
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 18 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 19 - "serreodelices.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 20 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 21 - "http.py + arboriverse.py"
Cohesion: 0.17
Nodes (3): Bloque, ClientPoli, Robots

### Community 22 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 23 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 24 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 25 - "santonine.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 26 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 27 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 28 - "aquastore.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 29 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 30 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 31 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 32 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 33 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 34 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 36 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 37 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 38 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 40 - "leaderplant.py"
Cohesion: 0.26
Nodes (3): Adaptateur, ligne(), _texte()

### Community 41 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 42 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 44 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 45 - "arboriverse.py + formatting.py"
Cohesion: 0.29
Nodes (5): Adaptateur, _texte(), frais_port(), _frais_port(), Offre

### Community 46 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 47 - "gaujard.py + leaderplant.py"
Cohesion: 0.22
Nodes (6): lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _format_naudet()

### Community 48 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 49 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 50 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 53 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.29
Nodes (6): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), ecrire_especes(), main(), num()

### Community 54 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 55 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 56 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 57 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 66 - "etape.yml + actualiser.sh"
Cohesion: 0.25
Nodes (6): env, BRANCHE, name, echec_non_lance(), actualiser.sh script, publier_releves.sh script

### Community 68 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 69 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 70 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 72 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 73 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 74 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **2 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 384 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser.yml`, `etape.yml + actualiser.sh`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.224) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 51 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jardintropic.py + formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06381864432141254 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.216) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.08888888888888889 - nodes in this community are weakly interconnected._