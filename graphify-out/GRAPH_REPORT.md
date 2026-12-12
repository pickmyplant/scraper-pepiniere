# Graph Report - scraper-pepiniere  (2026-12-12)

## Corpus Check
- 77 files · ~77,003 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1172 nodes · 3430 edges · 78 communities (62 shown, 16 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 254 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9bb90a2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- actualiser.yml
- etape.yml
- actualiser_mac.yml
- notions.py
- botanic.py
- clorofila.py
- DEMARRAGE.md + lot.sh
- jardintropic.py
- lagreentouch.py
- lots.py + export.py
- corriger_offres.py
- gammvert.py
- gaujard.py
- heijnen.py
- lesfruitiersdemile.py
- arborescence.py
- lamaisondubananier.py
- lejardindepascal.py
- naudet.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- bdd.py
- test_autre_espece.py + bdd.py
- attitudejardin.py
- fermedesaintemarthe.py
- georgesdelbard.py
- leaderplant.py
- planfor.py
- plantandstories.py
- jardindupicvert.py
- plantesshopping.py
- santonine.py
- matching.py
- aquastore.py
- jardinerie.py
- lejardindeau.py
- decrire_varietes.py
- arboriverse.py + jabouin.py
- croux.py
- foudebassin.py
- jabouin.py
- http.py + jabouin.py
- jardinnelumbo.py
- mapepiniere.py
- meillandrichardier.py
- promofleur.py
- vegetaleo.py
- matching.py + DEMARRAGE.md
- etape.yml
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- bakker.py
- hippuris.py
- rayondeserre.py
- willemse.py
- DEMARRAGE.md + matching.py
- etape.yml + actualiser.sh
- plantesavenue.py
- extraire_lot.py
- corriger_offres.py
- actualiser.yml
- README.md
- matching.py
- DEMARRAGE.md
- actualiser.yml
- etape.yml
- formatting.py
- matching.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 187 edges
2. `ClientPoli` - 146 edges
3. `prix_fr()` - 97 edges
4. `contenant()` - 81 edges
5. `InterditParRobots` - 77 edges
6. `repartis()` - 71 edges
7. `taille_contenant()` - 70 edges
8. `hauteur()` - 45 edges
9. `forme()` - 44 edges
10. `lot()` - 28 edges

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

## Communities (78 total, 16 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.06
Nodes (28): _format(), _format(), _port(), _skus(), _port(), _format(), _port(), _port() (+20 more)

### Community 1 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 2 - "etape.yml"
Cohesion: 0.06
Nodes (39): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, jobs, lister, publier (+31 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 5 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 6 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 7 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.13
Nodes (14): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés) (+6 more)

### Community 8 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 9 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 10 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 11 - "corriger_offres.py"
Cohesion: 0.27
Nodes (3): Analyse, cle(), norm()

### Community 12 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 13 - "gaujard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 14 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 15 - "lesfruitiersdemile.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _montant(), _texte()

### Community 16 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 17 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 18 - "lejardindepascal.py"
Cohesion: 0.19
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 19 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 20 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 21 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 22 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 23 - "bdd.py"
Cohesion: 0.23
Nodes (7): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante

### Community 24 - "test_autre_espece.py + bdd.py"
Cohesion: 0.20
Nodes (4): Variete, AutreEspece, HorsPlante, plante()

### Community 25 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 26 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 27 - "georgesdelbard.py"
Cohesion: 0.21
Nodes (4): Adaptateur, lire_fiche(), _port(), _texte()

### Community 28 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 29 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 30 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 31 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 32 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 33 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 34 - "matching.py"
Cohesion: 0.23
Nodes (8): candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), latin_sur_fiche(), noms_latins(), norm()

### Community 35 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 36 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 37 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 38 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 39 - "arboriverse.py + jabouin.py"
Cohesion: 0.35
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 41 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 42 - "jabouin.py"
Cohesion: 0.36
Nodes (5): _cle(), _grille(), _num(), _texte(), _variete()

### Community 44 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 48 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 49 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 50 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 51 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 52 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 53 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 56 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 60 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 63 - "DEMARRAGE.md + matching.py"
Cohesion: 0.33
Nodes (6): autre_espece(), especes_bdd(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 64 - "etape.yml + actualiser.sh"
Cohesion: 0.25
Nodes (6): env, BRANCHE, name, echec_non_lance(), actualiser.sh script, publier_releves.sh script

### Community 65 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 66 - "extraire_lot.py"
Cohesion: 0.39
Nodes (3): ecrire_especes(), main(), num()

### Community 68 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 69 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 70 - "matching.py"
Cohesion: 0.33
Nodes (4): hors_plante(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 71 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 72 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 73 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **1 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 362 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser.yml`, `etape.yml + actualiser.sh`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.241) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 46 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06464228203358638 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md` to `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.237) - this node is a cross-community bridge._
- **Are the 46 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 46 INFERRED edges - model-reasoned connections that need verification._
- **Should `actualiser.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.051207729468599035 - nodes in this community are weakly interconnected._