# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 126 files · ~132,811 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2076 nodes · 5913 edges · 132 communities (101 shown, 31 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 415 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1504ccd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + plantesavenue.py
- promessedefleurs.py + bakker.py
- plantearomatique.py
- lots.py + export.py
- matching.py + DEMARRAGE.md
- test_planfor.py + test_pepinieredelajarine.py
- aatreeshop.py + zfarm.py
- etape.yml
- http.py
- arborescence.py + gaujard.py
- jardintropic.py
- lagreentouch.py
- pepiniereauguste.py + test_pepiniereauguste.py
- bdd.py + extraire_lot.py
- notions.py
- import_releve.js
- test_refus_temporaire.py + http.py
- test_lagreentouch.py
- pepinierejardinforet.py
- plantandstories.py
- test_plantandstories.py
- arboriverse.py + pentyfruits.py
- botanic.py
- corriger_offres.py
- alsagarden.py
- clorofila.py
- formatting.py + bakker.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- SKILL.md + DEMARRAGE.md
- truffaut.py + lamaisondubananier.py
- pepinieresrouxel.py
- planfor.py
- COORDINATION.md
- naudet.py + leaderplant.py
- plantesshopping.py + meillandrichardier.py
- test_promessedefleurs.py
- lafermedemargaux.py
- lejardindesgazelles.py
- naudet.py
- DEMARRAGE.md + etape.yml
- http.py + arborescence.py
- asimine.py
- attitudejardin.py
- heijnen.py
- etape.yml
- test_willemse_bakker.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- plantearomatique.py
- baisses.py
- fermedesaintemarthe.py
- gammvert.py
- jabouin.py
- rosesandreeve.py
- serreodelices.py
- actualiser_mac.yml
- actualiser_mac.yml
- run.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jardinerie.py
- leaderplant.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- actualiser.yml
- test_filet_melanges.py + run.py
- test_jardintropic.py
- croux.py
- hippuris.py
- jardinnelumbo.py
- mapepiniere.py
- promofleur.py
- ripaud.py
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- actualiser_mac.yml
- test_naudet.py
- foudebassin.py
- rayondeserre.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- plantesavenue.py
- actualiser.yml
- README.md
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
- gammvert.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- asimine.py
- lapepinieredufruitier.py
- http.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
- test_porte_greffe.py
- test_jardintropic.py
- aromatiques.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 282 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 65 edges
9. `forme()` - 62 edges
10. `Plante` - 60 edges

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

## Communities (132 total, 31 thin omitted)

### Community 0 - "formatting.py + plantesavenue.py"
Cohesion: 0.09
Nodes (17): _format(), _port(), _texte(), _format(), _hauteur(), _format(), _format(), _contenant() (+9 more)

### Community 1 - "promessedefleurs.py + bakker.py"
Cohesion: 0.05
Nodes (17): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes() (+9 more)

### Community 3 - "lots.py + export.py"
Cohesion: 0.08
Nodes (10): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur) (+2 more)

### Community 4 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (28): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+20 more)

### Community 5 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 6 - "aatreeshop.py + zfarm.py"
Cohesion: 0.08
Nodes (19): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+11 more)

### Community 7 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 9 - "arborescence.py + gaujard.py"
Cohesion: 0.07
Nodes (19): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _hauteur(), _format(), lire_fiche() (+11 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 11 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 12 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 13 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (15): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+7 more)

### Community 14 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 15 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 16 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 17 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 18 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 19 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 20 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 21 - "arboriverse.py + pentyfruits.py"
Cohesion: 0.15
Nodes (7): Adaptateur, _texte(), Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 22 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 23 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 24 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 25 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 26 - "formatting.py + bakker.py"
Cohesion: 0.12
Nodes (6): _format(), _format(), _fr(), _nombre(), noter_references(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 27 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 28 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 29 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.12
Nodes (17): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+9 more)

### Community 30 - "truffaut.py + lamaisondubananier.py"
Cohesion: 0.16
Nodes (5): _texte(), lire_collection(), Adaptateur, _port(), _texte()

### Community 31 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 32 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 33 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 34 - "naudet.py + leaderplant.py"
Cohesion: 0.14
Nodes (6): _port(), _port(), _degressifs(), _lot_naudet(), _port(), prix_fr()

### Community 35 - "plantesshopping.py + meillandrichardier.py"
Cohesion: 0.18
Nodes (4): Adaptateur, Adaptateur, _prix(), _texte()

### Community 36 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 37 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 38 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 39 - "naudet.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _contenant_page(), _format_naudet(), _txt()

### Community 40 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 41 - "http.py + arborescence.py"
Cohesion: 0.17
Nodes (3): Adaptateur, ClientPoli, pause_refus()

### Community 42 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 43 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 44 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 45 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 46 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 47 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 48 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 49 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 51 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 52 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 53 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 54 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 55 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 56 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 57 - "actualiser_mac.yml"
Cohesion: 0.14
Nodes (14): BDD_EXPORT_URL, CHOIX, ESSAI, REPRENDRE, steps, env, if, run (+6 more)

### Community 58 - "actualiser_mac.yml"
Cohesion: 0.14
Nodes (14): default, description, type, essai, pepinieres, reprendre, on, workflow_dispatch (+6 more)

### Community 59 - "run.py"
Cohesion: 0.20
Nodes (6): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 60 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 62 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 63 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 64 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 65 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 66 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 67 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 68 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 69 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 71 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 73 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 74 - "leaderplant.py"
Cohesion: 0.26
Nodes (3): Adaptateur, ligne(), _texte()

### Community 75 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 76 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 78 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 79 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 80 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 82 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 83 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 86 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 87 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 88 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 89 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 90 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 92 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 95 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 97 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 98 - "actualiser_mac.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, jobs, releve_mac, name, permissions, contents, runs-on (+1 more)

### Community 102 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 103 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 104 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 105 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 106 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 107 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 108 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 109 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 110 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 114 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 115 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 116 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 117 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 121 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 122 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 648 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + pentyfruits.py` to `formatting.py + plantesavenue.py`, `promessedefleurs.py + bakker.py`, `plantearomatique.py`, `lots.py + export.py`, `aatreeshop.py + zfarm.py`, `http.py`, `arborescence.py + gaujard.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `alsagarden.py`, `clorofila.py`, `formatting.py + bakker.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `SKILL.md + DEMARRAGE.md`, `truffaut.py + lamaisondubananier.py`, `pepinieresrouxel.py`, `planfor.py`, `naudet.py + leaderplant.py`, `plantesshopping.py + meillandrichardier.py`, `lafermedemargaux.py`, `lejardindesgazelles.py`, `naudet.py`, `http.py + arborescence.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `plantearomatique.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `leaderplant.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `croux.py`, `hippuris.py`, `jardinnelumbo.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `foudebassin.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`, `gammvert.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.180) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09267793138760881 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + arborescence.py` to `formatting.py + plantesavenue.py`, `promessedefleurs.py + bakker.py`, `plantearomatique.py`, `aatreeshop.py + zfarm.py`, `http.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `plantandstories.py`, `arboriverse.py + pentyfruits.py`, `botanic.py`, `alsagarden.py`, `clorofila.py`, `formatting.py + bakker.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `SKILL.md + DEMARRAGE.md`, `truffaut.py + lamaisondubananier.py`, `pepinieresrouxel.py`, `planfor.py`, `naudet.py + leaderplant.py`, `plantesshopping.py + meillandrichardier.py`, `lafermedemargaux.py`, `lejardindesgazelles.py`, `naudet.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `plantearomatique.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `leaderplant.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `croux.py`, `hippuris.py`, `jardinnelumbo.py`, `mapepiniere.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `foudebassin.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`, `gammvert.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `promessedefleurs.py + bakker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05 - nodes in this community are weakly interconnected._