# Graph Report - scraper-pepiniere  (2026-12-15)

## Corpus Check
- 87 files · ~91,361 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1359 nodes · 4076 edges · 84 communities (68 shown, 16 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 306 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `54f052d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- actualiser.yml
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- bdd.py + test_autre_espece.py
- notions.py
- DEMARRAGE.md + lot.sh
- extraire_lot.py
- botanic.py
- pepinierejardinforet.py
- aatreeshop.py
- alsagarden.py
- clorofila.py
- jabouin.py + gaujard.py
- pepinieresrouxel.py
- run.py + http.py
- corriger_offres.py
- jardintropic.py
- lagreentouch.py
- lots.py + export.py
- gammvert.py
- georgesdelbard.py
- heijnen.py
- lapepinieredufruitier.py
- plantearomatique.py
- arborescence.py
- aucoindufruit.py
- lamaisondubananier.py
- lejardindepascal.py
- naudet.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- etape.yml
- attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- planfor.py
- serreodelices.py
- aromaticulture.py
- chateldesvivaces.py
- jardindupicvert.py
- santonine.py
- aquastore.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- plantandstories.py
- decrire_varietes.py
- arboriverse.py + jabouin.py
- croux.py
- foudebassin.py
- http.py + jabouin.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- etape.yml + actualiser.sh
- etape.yml
- PASSATION.md
- pepinieredesfruitiers.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- bakker.py
- hippuris.py
- meillandrichardier.py
- rayondeserre.py
- willemse.py
- etape.yml
- etape.yml
- plantesavenue.py
- actualiser.yml
- README.md
- actualiser.yml
- etape.yml
- remplacement.py
- etape.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 227 edges
2. `ClientPoli` - 176 edges
3. `prix_fr()` - 117 edges
4. `contenant()` - 99 edges
5. `InterditParRobots` - 97 edges
6. `repartis()` - 81 edges
7. `taille_contenant()` - 80 edges
8. `hauteur()` - 53 edges
9. `forme()` - 52 edges
10. `lot()` - 36 edges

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

## Communities (84 total, 16 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (18): _format(), _format(), _port(), _texte(), _contenant(), _port(), _port(), _format() (+10 more)

### Community 1 - "actualiser.yml"
Cohesion: 0.05
Nodes (46): CHOIX, needs, secrets, uses, with, if, needs, secrets (+38 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "bdd.py + test_autre_espece.py"
Cohesion: 0.11
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 5 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.10
Nodes (19): Actualisation automatique (prix, stocks), sans Claude, Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Nouvelle pépinière, Règles essentielles, État, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+11 more)

### Community 7 - "extraire_lot.py"
Cohesion: 0.14
Nodes (8): frais_port(), _frais_port(), lire(), ecrire_especes(), main(), num(), lire(), main()

### Community 8 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 9 - "pepinierejardinforet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _graphie(), _latin(), _prix(), _sep(), _texte()

### Community 10 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 11 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 12 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 13 - "jabouin.py + gaujard.py"
Cohesion: 0.15
Nodes (11): lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte(), _variete() (+3 more)

### Community 14 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 15 - "run.py + http.py"
Cohesion: 0.15
Nodes (8): Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 16 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 17 - "jardintropic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), lot_jardintropic(), _nettoie_latin(), _txt()

### Community 18 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 19 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 20 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 21 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 22 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 23 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 24 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 25 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 26 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 27 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 28 - "lejardindepascal.py"
Cohesion: 0.19
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 29 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 30 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 31 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 32 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 33 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 34 - "etape.yml"
Cohesion: 0.15
Nodes (15): steps, steps, steps, id, if, run, uses, with (+7 more)

### Community 35 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 36 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 37 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 38 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 39 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 41 - "chateldesvivaces.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 42 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 43 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 44 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 46 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 47 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 48 - "plantandstories.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _format_titre(), _hauteur(), _nb(), _texte()

### Community 49 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 50 - "arboriverse.py + jabouin.py"
Cohesion: 0.35
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 52 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 54 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 55 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 58 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 59 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 60 - "etape.yml + actualiser.sh"
Cohesion: 0.22
Nodes (8): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), actualiser.sh script, publier_releves.sh script

### Community 61 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 62 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 65 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 69 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 73 - "etape.yml"
Cohesion: 0.22
Nodes (9): jobs, lister, publier, outputs, runs-on, matrice, if, needs (+1 more)

### Community 74 - "etape.yml"
Cohesion: 0.22
Nodes (9): releve, include, if, needs, runs-on, strategy, timeout-minutes, fail-fast (+1 more)

### Community 75 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 76 - "actualiser.yml"
Cohesion: 0.25
Nodes (8): pepinieres, on, schedule, workflow_dispatch, default, description, cron, inputs

### Community 77 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 78 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 79 - "etape.yml"
Cohesion: 0.33
Nodes (6): BDD_EXPORT_URL, DATE_RELEVE, GH_TOKEN, MATRICE, TEMPS_MAX_S, env

### Community 80 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 81 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

## Knowledge Gaps
- **2 isolated node(s):** `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 409 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser.yml`, `actualiser_mac.yml`, `DEMARRAGE.md + lot.sh`?**
  _High betweenness centrality (0.216) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 56 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Onglet Livraison : frais de port par pépinière (PMP.port)`, `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0748447204968944 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique (prix, stocks), sans Claude` connect `DEMARRAGE.md + lot.sh` to `etape.yml + actualiser.sh`?**
  _High betweenness centrality (0.214) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Should `actualiser.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.051207729468599035 - nodes in this community are weakly interconnected._