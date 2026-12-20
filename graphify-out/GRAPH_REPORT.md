# Graph Report - scraper-pepiniere  (2026-12-20)

## Corpus Check
- 103 files · ~109,023 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1603 nodes · 4797 edges · 99 communities (87 shown, 12 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 374 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `49a22b3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- lejardindeau.py + jardinnelumbo.py
- bdd.py + test_autre_espece.py
- bakker.py + willemse.py
- notions.py
- pepinierejardinforet.py
- corriger_offres.py
- botanic.py
- aatreeshop.py
- jardintropic.py
- run.py + http.py
- alsagarden.py
- clorofila.py
- http.py + pepinieredelarz.py
- lagreentouch.py
- pepiniereauguste.py
- zfarm.py
- arborescence.py
- truffaut.py + promessedefleurs.py
- lots.py + export.py
- asimine.py
- gammvert.py
- georgesdelbard.py
- heijnen.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- decrire_varietes.py + DEMARRAGE.md
- actualiser.yml + bilan_run.py
- etape.yml
- aucoindufruit.py
- jardinecologique.py
- lamaisondubananier.py
- naudet.py
- pepinieresrouxel.py
- plantesshopping.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- serreodelices.py
- aromaticulture.py
- gaujard.py + asimine.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- aromatiques.py
- gaujard.py
- jardinerie.py
- lejardindepascal.py
- actualiser.yml
- test_refus_temporaire.py
- arboriverse.py + formatting.py
- croux.py
- foudebassin.py
- hippuris.py
- lafermedemargaux.py
- mapepiniere.py
- promofleur.py
- ripaud.py
- extraire_lot.py + DEMARRAGE.md
- COORDINATION.md
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- etape.yml + actualiser.sh
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- SKILL.md
- plantesavenue.py
- COORDINATION.md
- test_type_quantite.py + formatting.py
- actualiser.yml
- README.md
- DEMARRAGE.md
- DEMARRAGE.md + lot.sh
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 266 edges
2. `ClientPoli` - 204 edges
3. `prix_fr()` - 135 edges
4. `contenant()` - 118 edges
5. `InterditParRobots` - 113 edges
6. `repartis()` - 89 edges
7. `taille_contenant()` - 88 edges
8. `forme()` - 60 edges
9. `hauteur()` - 59 edges
10. `lot()` - 40 edges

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

## Communities (99 total, 12 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (25): _format(), _format(), _port(), _format(), _hauteur(), _texte(), _format(), _format() (+17 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (24): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+16 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "lejardindeau.py + jardinnelumbo.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _prix(), _texte(), Adaptateur, _lire_format(), _produit_ld(), _texte(), Adaptateur (+3 more)

### Community 5 - "bdd.py + test_autre_espece.py"
Cohesion: 0.10
Nodes (13): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+5 more)

### Community 6 - "bakker.py + willemse.py"
Cohesion: 0.09
Nodes (8): Adaptateur, _format(), _texte(), Adaptateur, _texte(), type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 9 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 10 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 11 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 12 - "jardintropic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _format(), _format_titre(), _nettoie_latin(), _repare(), _txt()

### Community 13 - "run.py + http.py"
Cohesion: 0.14
Nodes (8): Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 14 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 15 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 16 - "http.py + pepinieredelarz.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _prix(), _texte(), ClientPoli, pause_refus(), Robots

### Community 17 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 18 - "pepiniereauguste.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _prix(), _texte()

### Community 19 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 20 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 21 - "truffaut.py + promessedefleurs.py"
Cohesion: 0.19
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 22 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 23 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 24 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 25 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 26 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 27 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 28 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 29 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 30 - "decrire_varietes.py + DEMARRAGE.md"
Cohesion: 0.21
Nodes (9): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme), extraire(), lire_site(), main(), metres(), simple() (+1 more)

### Community 31 - "actualiser.yml + bilan_run.py"
Cohesion: 0.14
Nodes (10): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, ecrire() (+2 more)

### Community 32 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 33 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 34 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 35 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 36 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 37 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 38 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 39 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 40 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 41 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 42 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 43 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 44 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 45 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 46 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 47 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 49 - "gaujard.py + asimine.py"
Cohesion: 0.18
Nodes (7): _hauteur(), lire_fiche(), _prix(), _texte(), lot_jardintropic(), _sans_zeros(), _hauteur()

### Community 50 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 51 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 52 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 53 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 54 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 55 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 56 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 59 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 60 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 61 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 62 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 63 - "arboriverse.py + formatting.py"
Cohesion: 0.33
Nodes (4): Adaptateur, _texte(), Offre, Export

### Community 65 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 66 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 67 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 70 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 71 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.29
Nodes (6): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), ecrire_especes(), main(), num()

### Community 72 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 73 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 74 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 76 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 77 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 79 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 83 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 84 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 87 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 88 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 89 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 90 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 91 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 92 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 93 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 94 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 95 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 96 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 97 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 486 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + formatting.py` to `formatting.py`, `lejardindeau.py + jardinnelumbo.py`, `bakker.py + willemse.py`, `pepinierejardinforet.py`, `botanic.py`, `aatreeshop.py`, `jardintropic.py`, `alsagarden.py`, `clorofila.py`, `http.py + pepinieredelarz.py`, `lagreentouch.py`, `pepiniereauguste.py`, `zfarm.py`, `arborescence.py`, `truffaut.py + promessedefleurs.py`, `asimine.py`, `gammvert.py`, `georgesdelbard.py`, `heijnen.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `aucoindufruit.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindepascal.py`, `croux.py`, `foudebassin.py`, `hippuris.py`, `lafermedemargaux.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`, `test_type_quantite.py + formatting.py`?**
  _High betweenness centrality (0.226) - this node is a cross-community bridge._
- **Are the 67 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 67 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06222099751997796 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + pepinieredelarz.py` to `formatting.py`, `lejardindeau.py + jardinnelumbo.py`, `bakker.py + willemse.py`, `pepinierejardinforet.py`, `botanic.py`, `aatreeshop.py`, `jardintropic.py`, `alsagarden.py`, `clorofila.py`, `lagreentouch.py`, `pepiniereauguste.py`, `zfarm.py`, `arborescence.py`, `truffaut.py + promessedefleurs.py`, `asimine.py`, `gammvert.py`, `georgesdelbard.py`, `heijnen.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `decrire_varietes.py + DEMARRAGE.md`, `aucoindufruit.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindepascal.py`, `arboriverse.py + formatting.py`, `croux.py`, `foudebassin.py`, `hippuris.py`, `lafermedemargaux.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._