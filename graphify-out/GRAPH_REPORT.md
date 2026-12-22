# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 125 files · ~131,324 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2054 nodes · 5856 edges · 121 communities (100 shown, 21 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 410 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fd217e5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- lejardindesgazelles.py + http.py
- promessedefleurs.py + bakker.py
- matching.py + DEMARRAGE.md
- etape.yml
- planfor.py + heijnen.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- plantandstories.py + gaujard.py
- lagreentouch.py
- test_jardintropic.py
- jardintropic.py
- bdd.py + extraire_lot.py
- notions.py
- import_releve.js
- test_lagreentouch.py
- test_planfor.py + bdd.py
- test_plantandstories.py
- pepinierejardinforet.py
- aatreeshop.py
- botanic.py
- corriger_offres.py
- test_est_ecarte.py + test_import_releve.py
- alsagarden.py
- clorofila.py
- naudet.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- test_promessedefleurs.py
- lots.py + export.py
- test_pepinieredelajarine.py
- arboriverse.py + lesjardinssereins.py
- asimine.py
- attitudejardin.py
- aucoindufruit.py + http.py
- gammvert.py
- leaderplant.py
- plantearomatique.py
- zfarm.py
- etape.yml
- georgesdelbard.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- pepinieresrouxel.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- test_attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- serreodelices.py
- run.py
- test_filet_melanges.py + run.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- remplacement.py + resume.py
- test_autre_espece.py
- aquastore.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- test_porte_greffe.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- PASSATION.md
- test_clorofila.py
- test_lapepinieredufruitier.py
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py
- DEMARRAGE.md + lot.sh
- etape.yml + actualiser.sh
- test_naudet.py
- hippuris.py
- meillandrichardier.py
- rayondeserre.py
- SKILL.md
- arborescence.py
- plantandstories.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- arborescence.py
- pepinieredelarz.py
- DEMARRAGE.md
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
1. `Offre` - 282 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 65 edges
9. `forme()` - 62 edges
10. `Plante` - 58 edges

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

## Communities (121 total, 21 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (30): _format(), _format(), _format(), _hauteur(), _format(), _port(), _port(), _format_option() (+22 more)

### Community 1 - "lejardindesgazelles.py + http.py"
Cohesion: 0.06
Nodes (22): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte(), Bloque, jeton_robot(), pause_refus() (+14 more)

### Community 2 - "promessedefleurs.py + bakker.py"
Cohesion: 0.06
Nodes (16): Adaptateur, _texte(), Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes() (+8 more)

### Community 3 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (28): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+20 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "planfor.py + heijnen.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+6 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 8 - "plantandstories.py + gaujard.py"
Cohesion: 0.10
Nodes (17): lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire(), _texte(), _pot() (+9 more)

### Community 9 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 10 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 11 - "jardintropic.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _est_bulbe(), _format(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare() (+2 more)

### Community 12 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (15): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+7 more)

### Community 13 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 14 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 15 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 16 - "test_planfor.py + bdd.py"
Cohesion: 0.18
Nodes (8): Plante, Variete, Especes, Formats, Groupes, lignes(), releve(), Varietes

### Community 17 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 18 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 19 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 20 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 21 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 23 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 24 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 25 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 26 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 27 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 28 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 29 - "lots.py + export.py"
Cohesion: 0.17
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 30 - "test_pepinieredelajarine.py"
Cohesion: 0.19
Nodes (5): BonnePlante, Formats, ligne(), releve(), Varietes

### Community 31 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _texte(), Adaptateur, Offre, Export

### Community 32 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 33 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 34 - "aucoindufruit.py + http.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 35 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 36 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 37 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 38 - "zfarm.py"
Cohesion: 0.17
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 39 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 40 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 41 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 42 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 43 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 44 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 45 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 46 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 47 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 48 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 49 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 50 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 51 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 52 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 53 - "run.py"
Cohesion: 0.20
Nodes (6): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 54 - "test_filet_melanges.py + run.py"
Cohesion: 0.26
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 55 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 57 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 58 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 59 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 60 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 61 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 62 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 63 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 64 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 66 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 67 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 68 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 70 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 71 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 72 - "test_porte_greffe.py"
Cohesion: 0.24
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 74 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 75 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 77 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 79 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 80 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 81 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 82 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 83 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 84 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 86 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 89 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 92 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 93 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 95 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 98 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 101 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 102 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 103 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 104 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 105 - "arborescence.py"
Cohesion: 0.29
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 106 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 107 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 108 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 109 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 111 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 112 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 113 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 114 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 115 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 116 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 644 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py`, `lejardindesgazelles.py + http.py`, `promessedefleurs.py + bakker.py`, `planfor.py + heijnen.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `plantandstories.py + gaujard.py`, `lagreentouch.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `botanic.py`, `alsagarden.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `asimine.py`, `attitudejardin.py`, `aucoindufruit.py + http.py`, `gammvert.py`, `leaderplant.py`, `plantearomatique.py`, `zfarm.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `jabouin.py`, `serreodelices.py`, `test_filet_melanges.py + run.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `meillandrichardier.py`, `rayondeserre.py`, `SKILL.md`, `arborescence.py`, `plantandstories.py`, `plantesavenue.py`, `arborescence.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.193) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05950348729454226 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `lejardindesgazelles.py + http.py`, `promessedefleurs.py + bakker.py`, `planfor.py + heijnen.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `plantandstories.py + gaujard.py`, `lagreentouch.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `botanic.py`, `alsagarden.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `arboriverse.py + lesjardinssereins.py`, `asimine.py`, `attitudejardin.py`, `aucoindufruit.py + http.py`, `gammvert.py`, `leaderplant.py`, `plantearomatique.py`, `zfarm.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `jabouin.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `meillandrichardier.py`, `rayondeserre.py`, `SKILL.md`, `arborescence.py`, `plantandstories.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lejardindesgazelles.py + http.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0593990216631726 - nodes in this community are weakly interconnected._