# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 115 files · ~120,294 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1820 nodes · 5336 edges · 112 communities (91 shown, 21 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cd99121`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- matching.py + DEMARRAGE.md
- etape.yml
- heijnen.py + planfor.py
- actualiser_mac.yml
- bakker.py + willemse.py
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- test_refus_temporaire.py + http.py
- corriger_offres.py
- verifier_couleurs.py
- botanic.py
- pepinierejardinforet.py
- test_couleurs.py
- pepiniereauguste.py + test_pepiniereauguste.py
- aatreeshop.py
- asimine.py
- lagreentouch.py
- lapepinieredufruitier.py
- alsagarden.py
- clorofila.py
- pepinieresrouxel.py
- bdd.py + test_autre_espece.py
- gaujard.py + pepiniereauguste.py
- plantesshopping.py + truffaut.py
- zfarm.py
- extraire_lot.py
- couleurs.py
- lots.py + export.py
- DEMARRAGE.md + etape.yml
- arboriverse.py + lesjardinssereins.py
- gammvert.py
- leaderplant.py
- etape.yml
- notions.py
- test_couleurs.py
- test_jardintropic.py
- arborescence.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- pepinieredelarz.py + http.py
- plantearomatique.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- plantandstories.py
- rosesandreeve.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- actualiser.yml
- aquastore.py
- aromatiques.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- naudet.py
- DEMARRAGE.md + verdict_essai.py
- decrire_varietes.py
- construire-map.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- croux.py
- pepinieres_huchet.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- SKILL.md
- actualiser.yml
- test_autre_espece.py
- test_jardintropic.py
- pepinieredesfruitiers.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- test_rangements.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- bilan_run.py
- verifier_couleurs.py
- DEMARRAGE.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 141 edges
4. `contenant()` - 128 edges
5. `InterditParRobots` - 120 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 64 edges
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

## Communities (112 total, 21 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.05
Nodes (32): _format(), _format(), _port(), _port(), _texte(), _groupe(), _format(), _format() (+24 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "heijnen.py + planfor.py"
Cohesion: 0.07
Nodes (17): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+9 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "bakker.py + willemse.py"
Cohesion: 0.09
Nodes (9): Adaptateur, _texte(), Adaptateur, _texte(), quantite_de(), type_produit_de(), Quantite, TypeProduit (+1 more)

### Community 6 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 7 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 8 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 9 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 10 - "verifier_couleurs.py"
Cohesion: 0.14
Nodes (14): candidats(), client(), espece_de(), fiche_rhs(), index_rhs(), lire(), main(), nom_court() (+6 more)

### Community 11 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 12 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 13 - "test_couleurs.py"
Cohesion: 0.15
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 15 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 16 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 17 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 18 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 19 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 20 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 21 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 22 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 23 - "gaujard.py + pepiniereauguste.py"
Cohesion: 0.14
Nodes (10): lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte(), _format_naudet(), _format() (+2 more)

### Community 24 - "plantesshopping.py + truffaut.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _prix(), _texte(), Adaptateur

### Community 25 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 26 - "extraire_lot.py"
Cohesion: 0.18
Nodes (6): frais_port(), _frais_port(), lire(), ecrire_especes(), main(), num()

### Community 27 - "couleurs.py"
Cohesion: 0.19
Nodes (8): _cle(), couleur_de(), latin(), Liste, mot_couleur(), motif_accord(), norm(), _radical()

### Community 28 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 29 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 30 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _texte(), Adaptateur, Offre, Export

### Community 31 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 32 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 33 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 34 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 36 - "test_jardintropic.py"
Cohesion: 0.18
Nodes (4): Kits, option(), Tailles, titre()

### Community 37 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 38 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 39 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 40 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 41 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 42 - "pepinieredelarz.py + http.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _prix(), _texte(), ClientPoli, pause_refus()

### Community 44 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 45 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 46 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 47 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 48 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 49 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 50 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 51 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 53 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 54 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 55 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 56 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 57 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 58 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 60 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 61 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 64 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Nouvelle pépinière, État, Couleurs notées comme variétés : décision vérifiée plante par plante (RHS, puis Kew), Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 65 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 67 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 68 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 69 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 70 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 72 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 73 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 74 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 75 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 76 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 78 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 80 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 83 - "actualiser.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, name, on, schedule, permissions, actions, contents (+1 more)

### Community 84 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 89 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 90 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 92 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 94 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 95 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 96 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 97 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 99 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 100 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 101 - "bilan_run.py"
Cohesion: 0.40
Nodes (3): ecrire(), fusionner(), resumer()

### Community 103 - "DEMARRAGE.md"
Cohesion: 0.50
Nodes (4): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur)

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 107 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 108 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 109 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 552 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py + run.py`, `heijnen.py + planfor.py`, `bakker.py + willemse.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `botanic.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `aatreeshop.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `plantesshopping.py + truffaut.py`, `zfarm.py`, `gammvert.py`, `leaderplant.py`, `test_couleurs.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `pepinieredelarz.py + http.py`, `plantearomatique.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `pepinieredesfruitiers.py`, `plantesavenue.py`?**
  _High betweenness centrality (0.189) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05392113028704283 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pepinieredelarz.py + http.py` to `formatting.py + run.py`, `heijnen.py + planfor.py`, `bakker.py + willemse.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `verifier_couleurs.py`, `botanic.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `aatreeshop.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `plantesshopping.py + truffaut.py`, `zfarm.py`, `arboriverse.py + lesjardinssereins.py`, `gammvert.py`, `leaderplant.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantearomatique.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `decrire_varietes.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `pepinieredesfruitiers.py`, `plantesavenue.py`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.07399577167019028 - nodes in this community are weakly interconnected._