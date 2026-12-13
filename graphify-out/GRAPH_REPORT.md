# Graph Report - scraper-pepiniere  (2026-12-13)

## Corpus Check
- 82 files · ~83,879 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1260 nodes · 3733 edges · 80 communities (62 shown, 18 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 280 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a0fd65e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- actualiser.yml
- matching.py + DEMARRAGE.md
- etape.yml
- notions.py
- corriger_offres.py
- botanic.py
- jardinerie.py + http.py
- bdd.py + test_autre_espece.py
- DEMARRAGE.md + lot.sh
- aatreeshop.py
- lagreentouch.py
- lapepinieredufruitier.py
- clorofila.py
- jardintropic.py
- run.py + export.py
- arborescence.py
- jabouin.py + gaujard.py
- decrire_varietes.py + DEMARRAGE.md
- heijnen.py
- leaderplant.py
- serreodelices.py
- aucoindufruit.py
- gammvert.py
- naudet.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- lots.py + export.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- actualiser_mac.yml
- aromaticulture.py
- promessedefleurs.py + croux.py
- georgesdelbard.py
- jardindupicvert.py
- lafermedemargaux.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- aquastore.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- arboriverse.py + jabouin.py
- jardinnelumbo.py
- mapepiniere.py
- promofleur.py
- truffaut.py + http.py
- extraire_lot.py + DEMARRAGE.md
- etape.yml + actualiser.sh
- etape.yml
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- hippuris.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- actualiser_mac.yml
- bakker.py
- foudebassin.py
- meillandrichardier.py
- rayondeserre.py
- senteursduquercy.py
- willemse.py
- actualiser_mac.yml
- test_autre_espece.py
- plantesavenue.py
- actualiser.yml
- README.md
- actualiser.yml
- actualiser_mac.yml
- etape.yml
- formatting.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 207 edges
2. `ClientPoli` - 161 edges
3. `prix_fr()` - 107 edges
4. `contenant()` - 89 edges
5. `InterditParRobots` - 87 edges
6. `repartis()` - 75 edges
7. `taille_contenant()` - 74 edges
8. `forme()` - 48 edges
9. `hauteur()` - 47 edges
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

## Communities (80 total, 18 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (22): _format(), _format(), _port(), _port(), _skus(), _texte(), _sans_zeros(), _texte() (+14 more)

### Community 1 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.10
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 3 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 4 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 5 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 6 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 7 - "jardinerie.py + http.py"
Cohesion: 0.12
Nodes (6): Adaptateur, _latin(), _prix(), _texte(), Bloque, Robots

### Community 8 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 9 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.11
Nodes (16): Actualisation automatique (prix, stocks), sans Claude, Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, Règles essentielles, État, Onglet Livraison : frais de port par pépinière (PMP.port), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur) (+8 more)

### Community 10 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 11 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 12 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 13 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 14 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 15 - "run.py + export.py"
Cohesion: 0.16
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 16 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 17 - "jabouin.py + gaujard.py"
Cohesion: 0.21
Nodes (9): _format(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte() (+1 more)

### Community 18 - "decrire_varietes.py + DEMARRAGE.md"
Cohesion: 0.20
Nodes (10): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme), extraire(), lire_site(), main(), metres() (+2 more)

### Community 19 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 20 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 21 - "serreodelices.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 22 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 23 - "gammvert.py"
Cohesion: 0.21
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 24 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 25 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 26 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 27 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 28 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 29 - "lots.py + export.py"
Cohesion: 0.22
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 30 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 31 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 32 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 33 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 34 - "actualiser_mac.yml"
Cohesion: 0.14
Nodes (14): default, description, type, essai, pepinieres, reprendre, on, workflow_dispatch (+6 more)

### Community 37 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 38 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 39 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 40 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 41 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 42 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 43 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 45 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 46 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 47 - "arboriverse.py + jabouin.py"
Cohesion: 0.35
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 48 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 52 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.29
Nodes (6): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), ecrire_especes(), main(), num()

### Community 53 - "etape.yml + actualiser.sh"
Cohesion: 0.22
Nodes (8): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), actualiser.sh script, publier_releves.sh script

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

### Community 59 - "hippuris.py"
Cohesion: 0.38
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 61 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 62 - "actualiser_mac.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, jobs, releve_mac, name, permissions, contents, runs-on (+1 more)

### Community 69 - "actualiser_mac.yml"
Cohesion: 0.22
Nodes (9): steps, if, run, uses, with, if-no-files-found, name, path (+1 more)

### Community 71 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 72 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 73 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 74 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 75 - "actualiser_mac.yml"
Cohesion: 0.40
Nodes (5): BDD_EXPORT_URL, CHOIX, ESSAI, REPRENDRE, env

### Community 76 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **2 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 384 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `DEMARRAGE.md + lot.sh`, `actualiser.yml`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.216) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 51 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0744571801323269 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md + lot.sh` to `etape.yml + actualiser.sh`?**
  _High betweenness centrality (0.208) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `actualiser.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.051207729468599035 - nodes in this community are weakly interconnected._