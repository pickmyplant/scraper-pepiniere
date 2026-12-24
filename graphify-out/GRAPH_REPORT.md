# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 143 files · ~151,357 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2465 nodes · 6776 edges · 151 communities (103 shown, 48 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 432 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9334aa4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lesjardinssereins.py
- formatting.py + plantesavenue.py
- lots.py + corriger_offres.py
- matching.py + decrire_varietes.py
- jardintropic.py + jabouin.py
- test_chutes.py + chutes.py
- test_planfor.py + test_pepinieredelajarine.py
- promessedefleurs.py + zfarm.py
- planfor.py + test_recherches.py
- etape.yml
- test_couleurs.py
- bdd.py + extraire_lot.py
- actualiser_mac.yml
- aromatiques.py + arboriverse.py
- lejardindeau.py + botanic.py
- run.py + chutes.py
- pepiniereauguste.py + test_pepiniereauguste.py
- corriger_offres.py
- import_releve.js
- test_refus_temporaire.py + http.py
- lagreentouch.py
- naudet.py + pepinieres_huchet.py
- baisses.py + formatting.py
- naudet.py + attitudejardin.py
- test_plantandstories.py
- aromaticulture.py + attitudejardin.py
- pepinierejardinforet.py
- jardindupicvert.py + truffaut.py
- test_arborescence.py
- alsagarden.py
- clorofila.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- plantandstories.py
- test_formes_deux_prix.py
- botanic.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- DEMARRAGE.md + etape.yml
- test_promessedefleurs.py
- test_rangements.py
- aatreeshop.py
- asimine.py
- bakker.py + test_type_quantite.py
- gammvert.py
- jardintropic.py
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- lamaisondubananier.py
- plantearomatique.py
- arborescence.py
- lafermedemargaux.py
- leaderplant.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- fermedesaintemarthe.py
- heijnen.py
- jardinecologique.py
- lejardindesgazelles.py
- plantesshopping.py
- rosesandreeve.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- aucoindufruit.py
- gaujard.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- construire-map.py
- test_jardintropic.py
- aquastore.py
- jardinerie.py
- lejardindepascal.py
- promofleur.py
- willemse.py
- COORDINATION.md
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- croux.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- ripaud.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- test_naudet.py
- test_rangements.py
- chateldesvivaces.py
- hippuris.py
- lejardindepascal.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- DEMARRAGE.md + SKILL.md
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- aatreeshop.py
- georgesdelbard.py
- pentyfruits.py
- pepiniereauguste.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- lejardindeau.py
- plantesavenue.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- test_porte_greffe.py
- arborescence.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- http.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
- test_lagreentouch.py
- test_porte_greffe.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 82 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (151 total, 48 thin omitted)

### Community 0 - "lesjardinssereins.py"
Cohesion: 0.06
Nodes (32): _var(), _litres(), _texte(), _texte(), _texte(), _texte(), _texte(), _prix() (+24 more)

### Community 1 - "formatting.py + plantesavenue.py"
Cohesion: 0.07
Nodes (22): _format(), _format(), _port(), contenant_pv(), forme_pv(), contenant_mr(), _format(), _format() (+14 more)

### Community 2 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+3 more)

### Community 3 - "matching.py + decrire_varietes.py"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+29 more)

### Community 4 - "jardintropic.py + jabouin.py"
Cohesion: 0.05
Nodes (33): _format(), _prix(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num() (+25 more)

### Community 5 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (14): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+6 more)

### Community 7 - "promessedefleurs.py + zfarm.py"
Cohesion: 0.06
Nodes (17): Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc(), Adaptateur, bareme() (+9 more)

### Community 8 - "planfor.py + test_recherches.py"
Cohesion: 0.08
Nodes (10): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), Varietes, Base (+2 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 11 - "bdd.py + extraire_lot.py"
Cohesion: 0.09
Nodes (18): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), _lignes(), Faire un lot (5 étapes) (+10 more)

### Community 12 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 13 - "aromatiques.py + arboriverse.py"
Cohesion: 0.11
Nodes (9): Adaptateur, Adaptateur, _texte(), Adaptateur, Adaptateur, frais_port(), _frais_port(), Offre (+1 more)

### Community 14 - "lejardindeau.py + botanic.py"
Cohesion: 0.08
Nodes (14): _objet(), _texte(), _attribut(), _contenant(), _contenant(), _hauteur(), _jsonld(), _lire_format() (+6 more)

### Community 15 - "run.py + chutes.py"
Cohesion: 0.09
Nodes (10): acceptee_depuis(), precedents(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal() (+2 more)

### Community 16 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (9): Adaptateur, distinguer_greffes(), facturation(), _prix(), _texte(), _formes(), test_facturation(), test_porte_greffe_quand_il_distingue() (+1 more)

### Community 17 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 18 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 19 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 20 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _moins_chere_par_decor(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 21 - "naudet.py + pepinieres_huchet.py"
Cohesion: 0.12
Nodes (4): Adaptateur, Adaptateur, ClientPoli, pause_refus()

### Community 22 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 23 - "naudet.py + attitudejardin.py"
Cohesion: 0.13
Nodes (11): _contenant(), _hauteur(), _sans_supplement(), _texte(), _port(), _contenant_page(), _degressifs(), _format_naudet() (+3 more)

### Community 24 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 25 - "aromaticulture.py + attitudejardin.py"
Cohesion: 0.13
Nodes (4): Adaptateur, _texte(), Adaptateur, _prix()

### Community 26 - "pepinierejardinforet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 27 - "jardindupicvert.py + truffaut.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _slug(), Adaptateur

### Community 28 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 29 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 30 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 31 - "test_lagreentouch.py"
Cohesion: 0.16
Nodes (6): adaptateur(), analyse(), CachePot, Lots, Page, produit()

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 33 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 34 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 35 - "botanic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, fournisseur(), _hauteur(), _slug(), _texte()

### Community 36 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 37 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 38 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 39 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 41 - "aatreeshop.py"
Cohesion: 0.20
Nodes (9): contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), porte_greffe(), _prix() (+1 more)

### Community 42 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 43 - "bakker.py + test_type_quantite.py"
Cohesion: 0.18
Nodes (5): Adaptateur, groupe_de_varietes(), _texte(), quantite_de(), Quantite

### Community 44 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 45 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 46 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 47 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 48 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 52 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 54 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 55 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 56 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 57 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 58 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 59 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 60 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 61 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 62 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 64 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 65 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 66 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 67 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 68 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 69 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 71 - "aucoindufruit.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _charge_next(), hauteur_taille()

### Community 74 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 75 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 76 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 77 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 79 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 80 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 81 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 82 - "lejardindepascal.py"
Cohesion: 0.22
Nodes (5): forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros()

### Community 84 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 85 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 86 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 87 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 88 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 95 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 99 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 105 - "DEMARRAGE.md + SKILL.md"
Cohesion: 0.31
Nodes (7): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve

### Community 106 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 107 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 108 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 109 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 111 - "georgesdelbard.py"
Cohesion: 0.32
Nodes (4): lire_fiche(), _port(), _skus(), _texte()

### Community 113 - "pepiniereauguste.py"
Cohesion: 0.29
Nodes (3): _format(), _hauteur(), _nom_greffe()

### Community 115 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 116 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 117 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 118 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 128 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 129 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 130 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 135 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 136 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 137 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 138 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 140 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 141 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 781 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **48 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `aromatiques.py + arboriverse.py` to `lesjardinssereins.py`, `formatting.py + plantesavenue.py`, `lots.py + corriger_offres.py`, `jardintropic.py + jabouin.py`, `test_chutes.py + chutes.py`, `promessedefleurs.py + zfarm.py`, `planfor.py + test_recherches.py`, `lejardindeau.py + botanic.py`, `run.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `naudet.py + pepinieres_huchet.py`, `naudet.py + attitudejardin.py`, `aromaticulture.py + attitudejardin.py`, `pepinierejardinforet.py`, `jardindupicvert.py + truffaut.py`, `alsagarden.py`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `aatreeshop.py`, `asimine.py`, `bakker.py + test_type_quantite.py`, `gammvert.py`, `jardintropic.py`, `test_tronc_age.py`, `lamaisondubananier.py`, `plantearomatique.py`, `arborescence.py`, `lafermedemargaux.py`, `leaderplant.py`, `serreodelices.py`, `test_chutes.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `rosesandreeve.py`, `aucoindufruit.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `jardinerie.py`, `lejardindepascal.py`, `promofleur.py`, `willemse.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `ripaud.py`, `senteursduquercy.py`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `SKILL.md`, `aatreeshop.py`, `georgesdelbard.py`, `pentyfruits.py`, `pepiniereauguste.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelarz.py`, `arborescence.py`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lesjardinssereins.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05548387096774193 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `DEMARRAGE.md + SKILL.md`, `actualiser.yml + bilan_run.py`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07433489827856025 - nodes in this community are weakly interconnected._