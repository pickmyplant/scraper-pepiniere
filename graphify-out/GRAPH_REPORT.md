# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 161 files · ~161,811 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2552 nodes · 6947 edges · 160 communities (111 shown, 49 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 433 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `72301be`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lagreentouch.py
- formatting.py + plantesavenue.py
- matching.py + decrire_varietes.py
- aatreeshop.py + arborescence.py
- test_chutes.py + chutes.py
- bdd.py + corriger_offres.py
- lots.py
- test_planfor.py + test_pepinieredelajarine.py
- planfor.py + test_recherches.py
- run.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- test_doublons_prix_b.py
- pentyfruits.py + plantandstories.py
- truffaut.py + formatting.py
- pepiniereauguste.py + test_pepiniereauguste.py
- corriger_offres.py
- test_jardintropic.py
- test_couleurs.py
- georgesdelbard.py + lejardindeau.py
- jardintropic.py
- import_releve.js
- lagreentouch.py
- pepinierejardinforet.py
- test_plantandstories.py
- promessedefleurs.py
- pentyfruits.py + rayondeserre.py
- test_refus_temporaire.py + test_etapes.py
- test_arborescence.py
- aucoindufruit.py + truffaut.py
- clorofila.py
- plantandstories.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- alsagarden.py
- botanic.py
- pepinieredelajarine.py
- doublons-prix-dp-b.md + formatting.py
- test_type_quantite.py + formatting.py
- test_promessedefleurs.py
- test_rangements.py
- heijnen.py
- naudet.py
- asimine.py
- gammvert.py
- DEMARRAGE.md + etape.yml
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- aatreeshop.py
- pepinieresrouxel.py
- plantearomatique.py
- baisses.py
- http.py + test_robots.py
- arborescence.py
- lafermedemargaux.py
- leaderplant.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- attitudejardin.py
- fermedesaintemarthe.py
- jardinecologique.py
- lamaisondubananier.py
- lejardindesgazelles.py
- plantesshopping.py
- rosesandreeve.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_rangements.py
- aquastore.py
- bakker.py
- croux.py
- jabouin.py
- jardinerie.py
- lejardindepascal.py
- promofleur.py
- willemse.py
- COORDINATION.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- mapepiniere.py
- ripaud.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- http.py
- actualiser.yml
- test_latin_approche.py
- test_naudet.py
- chateldesvivaces.py
- hippuris.py
- lejardindepascal.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- zfarm.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- pepinieres_huchet.py
- plantesavenue.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_noms_entiers.py
- lejardindeau.py
- meillandrichardier.py
- actualiser.yml
- test_autre_genre.py
- test_noms_mal_ranges.py
- arboriverse.py
- asimine.py
- lapepinieredufruitier.py
- lejardindesgazelles.py
- pepiniereauguste.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- bilan_run.py
- remplacement.py
- verifier_couleurs.py
- test_porte_greffe.py
- lesjardinssereins.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_lagreentouch.py
- test_porte_greffe.py
- test_import_releve.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 84 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (160 total, 49 thin omitted)

### Community 0 - "lagreentouch.py"
Cohesion: 0.07
Nodes (24): _var(), _texte(), _texte(), _texte(), _texte(), _texte(), _variete(), _hauteur() (+16 more)

### Community 1 - "formatting.py + plantesavenue.py"
Cohesion: 0.08
Nodes (19): _port(), forme_pv(), _port(), _texte(), _degressifs(), _lot_naudet(), _format(), _pot() (+11 more)

### Community 2 - "matching.py + decrire_varietes.py"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+29 more)

### Community 3 - "aatreeshop.py + arborescence.py"
Cohesion: 0.06
Nodes (30): contenant(), declinaisons(), hauteur_de(), lot_de(), _prix(), _texte(), contenant_arbo(), _litres() (+22 more)

### Community 4 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 5 - "bdd.py + corriger_offres.py"
Cohesion: 0.07
Nodes (17): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), _lignes(), Faire un lot (5 étapes) (+9 more)

### Community 6 - "lots.py"
Cohesion: 0.09
Nodes (7): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), verdict()

### Community 7 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.10
Nodes (14): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+6 more)

### Community 8 - "planfor.py + test_recherches.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), Varietes, Base (+3 more)

### Community 9 - "run.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (17): acceptee_depuis(), precedents(), ecrire_tsv(), Actualisation automatique (prix, stocks), sans Claude, Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres) (+9 more)

### Community 10 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 11 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 13 - "pentyfruits.py + plantandstories.py"
Cohesion: 0.06
Nodes (16): _format(), _texte(), _format(), _format(), contenant_pv(), _contenant(), _contenant(), contenant_mr() (+8 more)

### Community 14 - "truffaut.py + formatting.py"
Cohesion: 0.09
Nodes (9): _texte(), _prix(), _texte(), _prix(), _port(), _texte(), _texte(), _fr() (+1 more)

### Community 15 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 16 - "corriger_offres.py"
Cohesion: 0.14
Nodes (6): Analyse, cle(), corriger_releve(), norm(), retirer_doublons_arrivee(), k()

### Community 17 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 18 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 19 - "georgesdelbard.py + lejardindeau.py"
Cohesion: 0.09
Nodes (12): _attribut(), _contenant(), lire_fiche(), _port(), _skus(), _texte(), _lire_format(), _produit_ld() (+4 more)

### Community 20 - "jardintropic.py"
Cohesion: 0.10
Nodes (9): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _repare(), _taille_adresse() (+1 more)

### Community 21 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 22 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _moins_chere_par_decor(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 23 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 24 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 25 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 26 - "pentyfruits.py + rayondeserre.py"
Cohesion: 0.16
Nodes (5): Adaptateur, Adaptateur, _en_tete(), Adaptateur, Offre

### Community 27 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.16
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 28 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 29 - "aucoindufruit.py + truffaut.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _charge_next(), _objet(), Adaptateur

### Community 30 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 31 - "plantandstories.py"
Cohesion: 0.12
Nodes (9): Adaptateur, _autre_fiche(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb() (+1 more)

### Community 32 - "test_lagreentouch.py"
Cohesion: 0.16
Nodes (6): adaptateur(), analyse(), CachePot, Lots, Page, produit()

### Community 33 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 34 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 35 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 36 - "botanic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, fournisseur(), _hauteur(), _slug(), _texte()

### Community 37 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 38 - "doublons-prix-dp-b.md + formatting.py"
Cohesion: 0.13
Nodes (10): age_de(), circonference_de(), _segments(), Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026) (+2 more)

### Community 39 - "test_type_quantite.py + formatting.py"
Cohesion: 0.14
Nodes (9): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Export (+1 more)

### Community 40 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 42 - "heijnen.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _charpentes(), _fiche(), _n(), _prop(), _slug()

### Community 43 - "naudet.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _contenant_page(), _format_naudet(), _txt()

### Community 44 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 45 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 46 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Nouvelle pépinière, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+4 more)

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 49 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 50 - "test_willemse_bakker.py"
Cohesion: 0.22
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 51 - "aatreeshop.py"
Cohesion: 0.19
Nodes (5): Adaptateur, distinguer_greffes(), latin_de_page(), _n(), porte_greffe()

### Community 52 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 54 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 55 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 56 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 57 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 58 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 59 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 60 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 61 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 62 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 63 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 65 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 66 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 67 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 68 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 70 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 71 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 72 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 73 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 74 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 79 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 80 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 81 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 82 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 83 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 86 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 87 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 89 - "jabouin.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cle(), _grille(), _num(), _variete()

### Community 90 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 91 - "lejardindepascal.py"
Cohesion: 0.22
Nodes (5): forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros()

### Community 93 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 94 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 95 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 96 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 97 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 105 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 107 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 111 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 115 - "zfarm.py"
Cohesion: 0.33
Nodes (3): Adaptateur, hauteur_de(), _prix_api()

### Community 116 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 117 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 118 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 119 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 121 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 122 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 123 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 124 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 128 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 134 - "lejardindesgazelles.py"
Cohesion: 0.40
Nodes (3): _fmt_contenant(), _hauteur(), _texte()

### Community 137 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 138 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 139 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 140 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 141 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 142 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 143 - "bilan_run.py"
Cohesion: 0.40
Nodes (3): ecrire(), fusionner(), resumer()

### Community 144 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 148 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 149 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 150 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 813 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pentyfruits.py + rayondeserre.py` to `lagreentouch.py`, `formatting.py + plantesavenue.py`, `aatreeshop.py + arborescence.py`, `test_chutes.py + chutes.py`, `lots.py`, `planfor.py + test_recherches.py`, `run.py + DEMARRAGE.md`, `pentyfruits.py + plantandstories.py`, `truffaut.py + formatting.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `georgesdelbard.py + lejardindeau.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `promessedefleurs.py`, `aucoindufruit.py + truffaut.py`, `clorofila.py`, `plantandstories.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `botanic.py`, `pepinieredelajarine.py`, `test_type_quantite.py + formatting.py`, `heijnen.py`, `naudet.py`, `asimine.py`, `gammvert.py`, `test_tronc_age.py`, `aatreeshop.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `arborescence.py`, `lafermedemargaux.py`, `leaderplant.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lamaisondubananier.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `rosesandreeve.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `bakker.py`, `croux.py`, `jabouin.py`, `jardinerie.py`, `lejardindepascal.py`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `ripaud.py`, `senteursduquercy.py`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `zfarm.py`, `SKILL.md`, `pepinieres_huchet.py`, `plantesavenue.py`, `lejardindeau.py`, `meillandrichardier.py`, `arboriverse.py`, `asimine.py`, `lapepinieredufruitier.py`, `lejardindesgazelles.py`, `pepiniereauguste.py`, `pepinieredelarz.py`, `lesjardinssereins.py`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lagreentouch.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07081807081807082 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `run.py + DEMARRAGE.md`, `actualiser_mac.yml`, `actualiser.yml`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08157349896480331 - nodes in this community are weakly interconnected._