# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 113 files · ~116,522 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1751 nodes · 5164 edges · 110 communities (94 shown, 16 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 396 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7d22614`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- test_type_quantite.py + bakker.py
- etape.yml
- actualiser_mac.yml
- jardintropic.py
- test_refus_temporaire.py + http.py
- import_releve.js
- pepinierejardinforet.py
- matching.py + DEMARRAGE.md
- botanic.py
- pepinieres_huchet.py + http.py
- pepiniereauguste.py + test_pepiniereauguste.py
- matching.py + SKILL.md
- alsagarden.py
- aatreeshop.py
- asimine.py
- lapepinieredufruitier.py
- clorofila.py
- pepinieresrouxel.py
- COORDINATION.md
- bdd.py + test_autre_espece.py
- corriger_offres.py
- lagreentouch.py
- zfarm.py
- lejardindesgazelles.py
- truffaut.py + promessedefleurs.py
- lots.py + export.py
- DEMARRAGE.md + etape.yml
- gammvert.py
- gaujard.py + pepiniereauguste.py
- heijnen.py
- leaderplant.py
- plantearomatique.py
- etape.yml
- notions.py
- test_jardintropic.py
- arborescence.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- naudet.py
- rosesandreeve.py
- extraire_lot.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- arboriverse.py + lesjardinssereins.py
- aromatiques.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- construire-map.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- meillandrichardier.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- DEMARRAGE.md + lot.sh
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- senteursduquercy.py
- test_import_releve.py
- test_latin_approche.py
- hippuris.py
- mapepiniere.py
- pepinieredelajarine.py
- rayondeserre.py
- test_autre_espece.py
- test_jardintropic.py
- plantesavenue.py
- SKILL.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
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
2. `ClientPoli` - 213 edges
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

## Communities (110 total, 16 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.06
Nodes (28): _format(), _format(), _port(), _port(), _texte(), _format(), _format(), _fiches_validees() (+20 more)

### Community 1 - "test_type_quantite.py + bakker.py"
Cohesion: 0.07
Nodes (12): Adaptateur, _texte(), Adaptateur, _texte(), frais_port(), _frais_port(), quantite_de(), type_produit_de() (+4 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 5 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 6 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, code, essais, Feuille, fs, path (+1 more)

### Community 7 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 8 - "matching.py + DEMARRAGE.md"
Cohesion: 0.12
Nodes (15): autre_espece(), cultivar_cite(), _distance(), _espece_d_une_autre_fiche(), especes_bdd(), latin_approche(), noms_latins(), variete_du_titre() (+7 more)

### Community 9 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 10 - "pepinieres_huchet.py + http.py"
Cohesion: 0.12
Nodes (6): Adaptateur, _nombre(), _texte(), Bloque, ClientPoli, pause_refus()

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 12 - "matching.py + SKILL.md"
Cohesion: 0.13
Nodes (14): 3. Écrire l'adaptateur, _apres(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), hors_plante() (+6 more)

### Community 13 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 14 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 15 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 16 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 17 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 18 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 19 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 20 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 21 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 22 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 23 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 24 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 25 - "truffaut.py + promessedefleurs.py"
Cohesion: 0.19
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 26 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 27 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 28 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 29 - "gaujard.py + pepiniereauguste.py"
Cohesion: 0.16
Nodes (9): lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte(), _format(), _hauteur() (+1 more)

### Community 30 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 31 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 32 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 33 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 34 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 35 - "test_jardintropic.py"
Cohesion: 0.18
Nodes (4): Kits, option(), Tailles, titre()

### Community 36 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 37 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 38 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 39 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 40 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 41 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 42 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 43 - "extraire_lot.py"
Cohesion: 0.23
Nodes (4): lire(), ecrire_especes(), main(), num()

### Community 44 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 45 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 46 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 47 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 48 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 49 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 50 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 52 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 53 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 54 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 55 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 56 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 57 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 58 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 59 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 60 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.32
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 61 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 63 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 64 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 65 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 67 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 68 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 71 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 72 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 73 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 74 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 75 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 77 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 78 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 79 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 80 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 81 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 82 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 93 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 94 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 95 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 96 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 97 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 98 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 99 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 100 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 101 - "DEMARRAGE.md"
Cohesion: 0.50
Nodes (4): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur)

### Community 102 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 103 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 106 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 107 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 537 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py + run.py`, `test_type_quantite.py + bakker.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepinieres_huchet.py + http.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `matching.py + SKILL.md`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `lagreentouch.py`, `zfarm.py`, `lejardindesgazelles.py`, `truffaut.py + promessedefleurs.py`, `gammvert.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.204) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05795421616922631 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pepinieres_huchet.py + http.py` to `formatting.py + run.py`, `test_type_quantite.py + bakker.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `matching.py + SKILL.md`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `lagreentouch.py`, `zfarm.py`, `lejardindesgazelles.py`, `truffaut.py + promessedefleurs.py`, `gammvert.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `arboriverse.py + lesjardinssereins.py`, `aromatiques.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_type_quantite.py + bakker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07200929152148665 - nodes in this community are weakly interconnected._