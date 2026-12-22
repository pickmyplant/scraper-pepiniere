# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 111 files · ~115,423 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1719 nodes · 5130 edges · 110 communities (93 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 393 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `57024c0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- bdd.py + test_autre_espece.py
- notions.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- test_jardintropic.py
- botanic.py
- corriger_offres.py
- alsagarden.py
- aatreeshop.py
- asimine.py
- lagreentouch.py
- lapepinieredufruitier.py
- arboriverse.py + pepinieredelarz.py
- clorofila.py
- pepinieresrouxel.py
- zfarm.py
- lots.py + export.py
- gammvert.py
- heijnen.py
- promessedefleurs.py + http.py
- plantearomatique.py
- extraire_lot.py
- etape.yml
- run.py
- arborescence.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- naudet.py
- plantesshopping.py
- rosesandreeve.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- leaderplant.py
- planfor.py
- plantandstories.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- lafermedemargaux.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- test_type_quantite.py + formatting.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- aromatiques.py
- gaujard.py
- gaujard.py + lesjardinssereins.py
- lejardindeau.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- croux.py
- foudebassin.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- PASSATION.md
- chateldesvivaces.py
- lejardindepascal.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- DEMARRAGE.md + lot.sh
- DEMARRAGE.md
- bakker.py
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- willemse.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- etape.yml + actualiser.sh
- README.md
- test_latin_approche.py
- DEMARRAGE.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- DEMARRAGE.md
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

## Communities (110 total, 17 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (24): _format(), _format(), _port(), _port(), option_grisee(), _texte(), _groupe(), _format() (+16 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (24): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+16 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 5 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 6 - "bdd.py + test_autre_espece.py"
Cohesion: 0.11
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (7): Adaptateur, facturation(), _format(), _hauteur(), _prix(), _texte(), test_facturation()

### Community 9 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 10 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 11 - "test_jardintropic.py"
Cohesion: 0.15
Nodes (7): Fiche, fiche(), Kits, option(), plante(), Tailles, titre()

### Community 12 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 13 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 14 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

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

### Community 19 - "arboriverse.py + pepinieredelarz.py"
Cohesion: 0.18
Nodes (7): Adaptateur, _texte(), Adaptateur, Adaptateur, _prix(), _texte(), Offre

### Community 20 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 21 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 22 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 23 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 24 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 25 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 26 - "promessedefleurs.py + http.py"
Cohesion: 0.17
Nodes (3): Adaptateur, ClientPoli, pause_refus()

### Community 27 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 28 - "extraire_lot.py"
Cohesion: 0.23
Nodes (6): lire(), ecrire_especes(), main(), num(), lire(), main()

### Community 29 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 30 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 31 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 32 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 33 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 34 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 35 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 36 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 37 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 38 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 39 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 40 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 41 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 42 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 43 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _port(), _texte()

### Community 44 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 45 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 46 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 48 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 49 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 50 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 51 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 52 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 53 - "test_type_quantite.py + formatting.py"
Cohesion: 0.19
Nodes (5): frais_port(), _frais_port(), quantite_de(), Export, Quantite

### Community 54 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 55 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 56 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 59 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.21
Nodes (7): lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire(), _texte()

### Community 60 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 62 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 63 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 65 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 66 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 67 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 68 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 70 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 71 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 72 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 73 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 74 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 76 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 77 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 80 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 81 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 83 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 89 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 90 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 91 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 92 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 93 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 94 - "etape.yml + actualiser.sh"
Cohesion: 0.32
Nodes (6): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 95 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 97 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 98 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 99 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 100 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 101 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 102 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 103 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 105 - "DEMARRAGE.md"
Cohesion: 0.50
Nodes (4): État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026)

### Community 106 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 107 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 511 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + pepinieredelarz.py` to `formatting.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `gammvert.py`, `heijnen.py`, `promessedefleurs.py + http.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `plantesshopping.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `leaderplant.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `test_type_quantite.py + formatting.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `bakker.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `SKILL.md`, `plantesavenue.py`?**
  _High betweenness centrality (0.209) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06282722513089005 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `promessedefleurs.py + http.py` to `formatting.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `aatreeshop.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `arboriverse.py + pepinieredelarz.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `gammvert.py`, `heijnen.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `plantesshopping.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `leaderplant.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `bakker.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `SKILL.md`, `plantesavenue.py`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._