# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 111 files · ~116,332 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1738 nodes · 5189 edges · 107 communities (88 shown, 19 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 393 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `57024c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + jardintropic.py
- formatting.py
- lejardindesgazelles.py + plantesshopping.py
- matching.py + SKILL.md
- etape.yml
- gaujard.py + arboriverse.py
- run.py + botanic.py
- actualiser_mac.yml
- jabouin.py + promessedefleurs.py
- heijnen.py + planfor.py
- test_type_quantite.py + formatting.py
- bdd.py + test_autre_espece.py
- notions.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- pepiniereauguste.py + test_pepiniereauguste.py
- corriger_offres.py
- pentyfruits.py + pepinieredelarz.py
- extraire_lot.py + remplacement.py
- alsagarden.py
- botanic.py
- aatreeshop.py
- lagreentouch.py
- test_jardintropic.py
- clorofila.py
- gammvert.py
- aucoindufruit.py + truffaut.py
- zfarm.py
- test_promessedefleurs.py
- promessedefleurs.py
- lots.py + export.py
- asimine.py
- jardintropic.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- etape.yml
- jardinecologique.py
- naudet.py
- verdiagarden.py
- baisses.py
- DEMARRAGE.md + etape.yml
- arborescence.py
- lamaisondubananier.py
- pepinieresrouxel.py
- serreodelices.py
- aromaticulture.py
- attitudejardin.py
- fermedesaintemarthe.py
- gaujard.py
- jardindupicvert.py
- plantandstories.py
- santonine.py
- actualiser.yml
- aquastore.py
- aromatiques.py
- georgesdelbard.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- rosesandreeve.py
- vegetaleo.py
- decrire_varietes.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- jardinnelumbo.py
- jardintropic.py
- lafermedemargaux.py
- lejardindeau.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- PASSATION.md
- chateldesvivaces.py
- croux.py
- foudebassin.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- DEMARRAGE.md
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- pepinieres_huchet.py
- DEMARRAGE.md + verdict_essai.py
- test_jardintropic.py
- bakker.py
- pepinieredelajarine.py
- pepinieredesfruitiers.py
- plantesavenue.py
- rayondeserre.py
- willemse.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepiniereauguste.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- aucoindufruit.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- asimine.py
- lapepinieredufruitier.py
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 280 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 142 edges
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
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (107 total, 19 thin omitted)

### Community 0 - "formatting.py + jardintropic.py"
Cohesion: 0.08
Nodes (20): _format(), _format(), _port(), _port(), _format(), _format_option(), _format_titre(), _texte() (+12 more)

### Community 1 - "formatting.py"
Cohesion: 0.09
Nodes (6): _texte(), _texte(), _fr(), _nombre(), ClientPoli, InterditParRobots

### Community 2 - "lejardindesgazelles.py + plantesshopping.py"
Cohesion: 0.05
Nodes (16): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+8 more)

### Community 3 - "matching.py + SKILL.md"
Cohesion: 0.06
Nodes (32): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+24 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "gaujard.py + arboriverse.py"
Cohesion: 0.09
Nodes (14): _texte(), _texte(), _texte(), _texte(), _latin_genre_approche(), _texte(), _texte(), _texte() (+6 more)

### Community 6 - "run.py + botanic.py"
Cohesion: 0.08
Nodes (12): _attribut(), _skus(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages), ecrire(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte() (+4 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "jabouin.py + promessedefleurs.py"
Cohesion: 0.07
Nodes (18): _hauteur(), hauteur_taille(), Adaptateur, _cle(), _grille(), _num(), _texte(), _variete() (+10 more)

### Community 9 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 10 - "test_type_quantite.py + formatting.py"
Cohesion: 0.09
Nodes (12): frais_port(), _frais_port(), quantite_de(), type_produit_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026) (+4 more)

### Community 11 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 12 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 13 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 16 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 17 - "pentyfruits.py + pepinieredelarz.py"
Cohesion: 0.15
Nodes (6): Adaptateur, Adaptateur, Adaptateur, Adaptateur, _prix(), Offre

### Community 18 - "extraire_lot.py + remplacement.py"
Cohesion: 0.16
Nodes (9): lire(), ecrire_especes(), main(), num(), main(), plages(), valeurs(), lire() (+1 more)

### Community 19 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 20 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 21 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 22 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 23 - "test_jardintropic.py"
Cohesion: 0.15
Nodes (5): Kits, Lots, option(), Tailles, titre()

### Community 24 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 25 - "gammvert.py"
Cohesion: 0.18
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 26 - "aucoindufruit.py + truffaut.py"
Cohesion: 0.19
Nodes (3): Adaptateur, _charge_next(), Adaptateur

### Community 27 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 28 - "test_promessedefleurs.py"
Cohesion: 0.27
Nodes (5): Collections, Formats, page(), plante(), releve()

### Community 29 - "promessedefleurs.py"
Cohesion: 0.16
Nodes (5): Adaptateur, offre(), autres_genres(), contenant_pdf(), _fiches_validees()

### Community 30 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 31 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 32 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 33 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 34 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 35 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 36 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 37 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 38 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 39 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 40 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 41 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 42 - "arborescence.py"
Cohesion: 0.19
Nodes (5): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo()

### Community 43 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 44 - "pepinieresrouxel.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 45 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 47 - "attitudejardin.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _contenant(), _hauteur(), _prix()

### Community 48 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 49 - "gaujard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _prix(), _texte()

### Community 50 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 51 - "plantandstories.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb()

### Community 52 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 53 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 54 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 55 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 56 - "georgesdelbard.py"
Cohesion: 0.21
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 57 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 59 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _produit(), _texte()

### Community 60 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 61 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 62 - "actualiser.yml + bilan_run.py"
Cohesion: 0.18
Nodes (8): env, BRANCHE, name, permissions, actions, contents, fusionner(), resumer()

### Community 63 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 64 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 65 - "jardintropic.py"
Cohesion: 0.20
Nodes (5): kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 66 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 67 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 69 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 70 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 71 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 72 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 75 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 77 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 78 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 79 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 83 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 84 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 88 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 91 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 92 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 93 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 95 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 96 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 98 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 99 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 100 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 101 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 104 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 105 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 517 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pentyfruits.py + pepinieredelarz.py` to `formatting.py + jardintropic.py`, `formatting.py`, `lejardindesgazelles.py + plantesshopping.py`, `matching.py + SKILL.md`, `gaujard.py + arboriverse.py`, `run.py + botanic.py`, `jabouin.py + promessedefleurs.py`, `heijnen.py + planfor.py`, `test_type_quantite.py + formatting.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `botanic.py`, `aatreeshop.py`, `lagreentouch.py`, `clorofila.py`, `gammvert.py`, `aucoindufruit.py + truffaut.py`, `zfarm.py`, `promessedefleurs.py`, `asimine.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `jardinecologique.py`, `naudet.py`, `verdiagarden.py`, `arborescence.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `serreodelices.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gaujard.py`, `jardindupicvert.py`, `plantandstories.py`, `santonine.py`, `aquastore.py`, `aromatiques.py`, `georgesdelbard.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `vegetaleo.py`, `jardinnelumbo.py`, `jardintropic.py`, `lafermedemargaux.py`, `lejardindeau.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `foudebassin.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieres_huchet.py`, `bakker.py`, `pepinieredelajarine.py`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `rayondeserre.py`, `willemse.py`, `pepiniereauguste.py`, `aucoindufruit.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.186) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + jardintropic.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08386075949367089 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `formatting.py + jardintropic.py`, `lejardindesgazelles.py + plantesshopping.py`, `matching.py + SKILL.md`, `gaujard.py + arboriverse.py`, `run.py + botanic.py`, `jabouin.py + promessedefleurs.py`, `heijnen.py + planfor.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pentyfruits.py + pepinieredelarz.py`, `alsagarden.py`, `botanic.py`, `aatreeshop.py`, `lagreentouch.py`, `clorofila.py`, `gammvert.py`, `aucoindufruit.py + truffaut.py`, `zfarm.py`, `promessedefleurs.py`, `asimine.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `jardinecologique.py`, `naudet.py`, `verdiagarden.py`, `arborescence.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `serreodelices.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gaujard.py`, `jardindupicvert.py`, `plantandstories.py`, `santonine.py`, `aquastore.py`, `aromatiques.py`, `georgesdelbard.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `vegetaleo.py`, `decrire_varietes.py`, `jardinnelumbo.py`, `jardintropic.py`, `lafermedemargaux.py`, `lejardindeau.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `foudebassin.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieres_huchet.py`, `bakker.py`, `pepinieredelajarine.py`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `rayondeserre.py`, `willemse.py`, `pepiniereauguste.py`, `aucoindufruit.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09315157416423239 - nodes in this community are weakly interconnected._