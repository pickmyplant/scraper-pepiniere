# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 112 files · ~118,811 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1775 nodes · 5250 edges · 104 communities (87 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 396 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8feafc0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- promessedefleurs.py + bakker.py
- etape.yml
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- lagreentouch.py
- lejardindesgazelles.py + jardinerie.py
- heijnen.py + planfor.py
- matching.py
- test_lagreentouch.py + __init__.py
- notions.py
- test_refus_temporaire.py + http.py
- jardintropic.py
- pepinierejardinforet.py
- corriger_offres.py
- botanic.py
- alsagarden.py
- aatreeshop.py
- asimine.py
- jardintropic.py + gaujard.py
- SKILL.md + DEMARRAGE.md
- lots.py + export.py
- test_jardintropic.py
- arboriverse.py + lesjardinssereins.py
- clorofila.py
- hippuris.py + http.py
- pepinieresrouxel.py
- zfarm.py
- DEMARRAGE.md + extraire_lot.py
- bdd.py + test_autre_espece.py
- DEMARRAGE.md + etape.yml
- gammvert.py
- lapepinieredufruitier.py
- leaderplant.py
- actualiser.yml + bilan_run.py
- etape.yml
- arborescence.py
- aucoindufruit.py
- jardinecologique.py
- plantearomatique.py
- plantesshopping.py
- verdiagarden.py
- baisses.py
- test_plantesavenue.py + bdd.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- plantandstories.py
- plantesavenue.py
- rosesandreeve.py
- serreodelices.py
- aromaticulture.py
- georgesdelbard.py
- jardindupicvert.py
- lafermedemargaux.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- actualiser.yml
- aquastore.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- naudet.py
- decrire_varietes.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- mapepiniere.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- remplacement.py + resume.py
- PASSATION.md
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- DEMARRAGE.md + lot.sh
- meillandrichardier.py
- pentyfruits.py
- pepinieredelajarine.py
- rayondeserre.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- test_autre_espece.py
- test_jardintropic.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 142 edges
4. `contenant()` - 128 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 65 edges
9. `forme()` - 62 edges
10. `lot()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py

## Import Cycles
- None detected.

## Communities (104 total, 17 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.06
Nodes (33): _format(), _format(), _format(), _port(), _port(), _skus(), _texte(), _format() (+25 more)

### Community 1 - "promessedefleurs.py + bakker.py"
Cohesion: 0.07
Nodes (11): Adaptateur, _texte(), Adaptateur, _fiches_validees(), Adaptateur, _texte(), quantite_de(), type_produit_de() (+3 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 5 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 6 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 7 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 8 - "matching.py"
Cohesion: 0.10
Nodes (17): autre_espece(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), especes_bdd(), est_candidat(), est_melange() (+9 more)

### Community 9 - "test_lagreentouch.py + __init__.py"
Cohesion: 0.12
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 10 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 11 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 12 - "jardintropic.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _taille_adresse(), _txt()

### Community 13 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 14 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 15 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 16 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 17 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 18 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 19 - "jardintropic.py + gaujard.py"
Cohesion: 0.13
Nodes (11): lire_fiche(), _prix(), _texte(), _format(), _format_option(), _format_titre(), _hauteur(), _sans_zeros() (+3 more)

### Community 20 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.12
Nodes (17): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+9 more)

### Community 21 - "lots.py + export.py"
Cohesion: 0.16
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 22 - "test_jardintropic.py"
Cohesion: 0.15
Nodes (5): Kits, Lots, option(), Tailles, titre()

### Community 23 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.18
Nodes (7): Adaptateur, _texte(), Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 24 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 25 - "hippuris.py + http.py"
Cohesion: 0.18
Nodes (5): Adaptateur, nom_corrige(), _texte(), ClientPoli, pause_refus()

### Community 26 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 27 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 28 - "DEMARRAGE.md + extraire_lot.py"
Cohesion: 0.18
Nodes (11): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme) (+3 more)

### Community 29 - "bdd.py + test_autre_espece.py"
Cohesion: 0.18
Nodes (8): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Variete, HorsPlante

### Community 30 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 31 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 33 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 34 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (12): env, BRANCHE, name, on, schedule, permissions, actions, contents (+4 more)

### Community 35 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 36 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 37 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 38 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 40 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 41 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 42 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 43 - "test_plantesavenue.py + bdd.py"
Cohesion: 0.24
Nodes (11): Plante, lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges() (+3 more)

### Community 44 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 45 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 46 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 47 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 48 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 49 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 50 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 52 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 53 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 54 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 55 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 56 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 58 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 59 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 61 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 62 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 65 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 67 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 68 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 71 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 72 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 73 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 74 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 76 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 78 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 79 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 84 - "pentyfruits.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _en_tete(), _texte()

### Community 87 - "matching.py + DEMARRAGE.md"
Cohesion: 0.28
Nodes (6): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 88 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 90 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 91 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 92 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 93 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 94 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 95 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 96 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 97 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 98 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 99 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 100 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 101 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 102 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 532 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py + run.py`, `promessedefleurs.py + bakker.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `lejardindesgazelles.py + jardinerie.py`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `SKILL.md + DEMARRAGE.md`, `lots.py + export.py`, `clorofila.py`, `hippuris.py + http.py`, `pepinieresrouxel.py`, `zfarm.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `plantearomatique.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `plantandstories.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `meillandrichardier.py`, `pentyfruits.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.187) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05534449603677126 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `hippuris.py + http.py` to `formatting.py + run.py`, `promessedefleurs.py + bakker.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `lejardindesgazelles.py + jardinerie.py`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `SKILL.md + DEMARRAGE.md`, `arboriverse.py + lesjardinssereins.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `plantearomatique.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `plantandstories.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `meillandrichardier.py`, `pentyfruits.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `promessedefleurs.py + bakker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06976744186046512 - nodes in this community are weakly interconnected._