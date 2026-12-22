# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 112 files · ~117,857 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1760 nodes · 5224 edges · 122 communities (93 shown, 29 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 393 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `84e489f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- http.py
- formatting.py + pepinieresrouxel.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- formatting.py
- lejardindesgazelles.py + jardinerie.py
- notions.py
- bdd.py + extraire_lot.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- corriger_offres.py
- plantandstories.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- alsagarden.py
- aatreeshop.py
- clorofila.py
- test_plantandstories.py
- gaujard.py + lesjardinssereins.py
- lagreentouch.py
- rayondeserre.py + lesjardinssereins.py
- zfarm.py
- pepinieres_huchet.py + test_huchet.py
- truffaut.py + promessedefleurs.py
- lots.py + export.py
- asimine.py
- attitudejardin.py
- gammvert.py
- georgesdelbard.py
- heijnen.py
- jardintropic.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- baisses.py + DEMARRAGE.md
- DEMARRAGE.md + etape.yml
- etape.yml
- run.py
- test_jardintropic.py
- arborescence.py
- arboriverse.py + http.py
- jardinecologique.py
- jardintropic.py
- lamaisondubananier.py
- pepinieresrouxel.py
- rosesandreeve.py
- verdiagarden.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- serreodelices.py
- aromaticulture.py
- aucoindufruit.py
- test_autre_espece.py + bdd.py
- jardindupicvert.py
- plantesshopping.py
- santonine.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- test_type_quantite.py + formatting.py
- actualiser.yml
- croux.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- senteursduquercy.py
- bakker.py
- hippuris.py
- meillandrichardier.py
- pepinieredelajarine.py
- willemse.py
- SKILL.md
- test_attitudejardin.py
- test_autre_espece.py
- test_jardintropic.py
- naudet.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- asimine.py
- truffaut.py + botanic.py
- pepiniereauguste.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_plantandstories.py
- test_zfarm.py
- bakker.py
- lapepinieredufruitier.py
- naudet.py
- willemse.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
- naudet.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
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
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `3. Écrire l'adaptateur` --references--> `latin_sur_fiche()`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/matching.py

## Import Cycles
- None detected.

## Communities (122 total, 29 thin omitted)

### Community 1 - "formatting.py + pepinieresrouxel.py"
Cohesion: 0.11
Nodes (15): _format(), _port(), _sans_zeros(), _texte(), _format(), _format(), _pot(), _fiches_validees() (+7 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 3 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "formatting.py"
Cohesion: 0.11
Nodes (4): _port(), _fr(), _nombre(), noter_references()

### Community 6 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "bdd.py + extraire_lot.py"
Cohesion: 0.13
Nodes (14): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+6 more)

### Community 9 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 10 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 11 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 12 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 13 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 15 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 16 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 17 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 18 - "test_plantandstories.py"
Cohesion: 0.19
Nodes (5): analyse(), AutreFiche, lignes(), Options, plante()

### Community 19 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.13
Nodes (10): _format(), hauteur_taille(), lire_fiche(), _prix(), _texte(), kit_jardintropic(), _hauteur(), _lire() (+2 more)

### Community 20 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 21 - "rayondeserre.py + lesjardinssereins.py"
Cohesion: 0.19
Nodes (5): Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 22 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 23 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.18
Nodes (6): Adaptateur, _nombre(), note_format_sans_contenant(), _texte(), test_autre_format(), test_bonsai_plateau()

### Community 24 - "truffaut.py + promessedefleurs.py"
Cohesion: 0.19
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 25 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 26 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 27 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 28 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 29 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 30 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 31 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 33 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 34 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 35 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 36 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.17
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 37 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 38 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 39 - "test_jardintropic.py"
Cohesion: 0.18
Nodes (4): Kits, option(), Tailles, titre()

### Community 40 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 41 - "arboriverse.py + http.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _texte(), ClientPoli, pause_refus()

### Community 42 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 43 - "jardintropic.py"
Cohesion: 0.16
Nodes (7): _format(), _format_option(), _format_titre(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 44 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 45 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 46 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 47 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 48 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 49 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 50 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 51 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 53 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 54 - "test_autre_espece.py + bdd.py"
Cohesion: 0.21
Nodes (3): Plante, Variete, HorsPlante

### Community 55 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 56 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 57 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 58 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 59 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 60 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 61 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 63 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 64 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 66 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 67 - "test_type_quantite.py + formatting.py"
Cohesion: 0.23
Nodes (4): quantite_de(), type_produit_de(), Quantite, TypeProduit

### Community 68 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 70 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 71 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 72 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 74 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 76 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 77 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 78 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 79 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 80 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 81 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 83 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 92 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 93 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 95 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 97 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 99 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 100 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 101 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 105 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 107 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 108 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 109 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 116 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 117 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 528 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + lesjardinssereins.py` to `http.py`, `formatting.py + pepinieresrouxel.py`, `formatting.py`, `lejardindesgazelles.py + jardinerie.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `aatreeshop.py`, `clorofila.py`, `lagreentouch.py`, `zfarm.py`, `pepinieres_huchet.py + test_huchet.py`, `truffaut.py + promessedefleurs.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `georgesdelbard.py`, `heijnen.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `arboriverse.py + http.py`, `jardinecologique.py`, `jardintropic.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `aquastore.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_type_quantite.py + formatting.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `willemse.py`, `SKILL.md`, `naudet.py`, `plantesavenue.py`, `pepinieredelarz.py`, `asimine.py`, `truffaut.py + botanic.py`, `pepiniereauguste.py`, `bakker.py`, `lapepinieredufruitier.py`, `willemse.py`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `http.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0970464135021097 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `arboriverse.py + http.py` to `http.py`, `formatting.py + pepinieresrouxel.py`, `formatting.py`, `lejardindesgazelles.py + jardinerie.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `aatreeshop.py`, `clorofila.py`, `lagreentouch.py`, `rayondeserre.py + lesjardinssereins.py`, `zfarm.py`, `pepinieres_huchet.py + test_huchet.py`, `truffaut.py + promessedefleurs.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `georgesdelbard.py`, `heijnen.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `jardinecologique.py`, `jardintropic.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `aquastore.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `willemse.py`, `SKILL.md`, `naudet.py`, `plantesavenue.py`, `pepinieredelarz.py`, `asimine.py`, `truffaut.py + botanic.py`, `pepiniereauguste.py`, `bakker.py`, `lapepinieredufruitier.py`, `willemse.py`?**
  _High betweenness centrality (0.132) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + pepinieresrouxel.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10983606557377049 - nodes in this community are weakly interconnected._