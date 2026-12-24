# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 144 files · ~151,814 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2498 nodes · 6830 edges · 149 communities (104 shown, 45 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 432 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b79016c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- chutes.py + test_chutes.py
- formatting.py + lejardindepascal.py
- aquastore.py + aucoindufruit.py
- lagreentouch.py + gaujard.py
- verifier_couleurs.py + couleurs.py
- promessedefleurs.py + bakker.py
- lots.py
- test_planfor.py + test_pepinieredelajarine.py
- planfor.py + test_recherches.py
- test_tronc_age.py + baisses.py
- http.py + test_refus_temporaire.py
- etape.yml
- test_couleurs.py
- asimine.py + lapepinieredufruitier.py
- heijnen.py + vegetaleo.py
- actualiser_mac.yml
- bdd.py + extraire_lot.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_jardintropic.py
- matching.py
- import_releve.js
- test_lagreentouch.py
- jardintropic.py
- plantandstories.py
- vegetaleo.py + arboriverse.py
- pepinierejardinforet.py
- aatreeshop.py
- lagreentouch.py
- test_plantandstories.py
- botanic.py
- leaderplant.py + jabouin.py
- test_arborescence.py
- clorofila.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- alsagarden.py
- naudet.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- COORDINATION.md
- test_filet_melanges.py + test_porte_greffe_seul.py
- test_promessedefleurs.py
- test_rangements.py
- truffaut.py + meillandrichardier.py
- DEMARRAGE.md + etape.yml
- asimine.py
- matching.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_willemse_bakker.py
- lamaisondubananier.py
- plantearomatique.py
- rosesandreeve.py
- verdiagarden.py
- arborescence.py
- aucoindufruit.py
- gammvert.py
- lafermedemargaux.py
- plantesavenue.py + http.py
- serreodelices.py
- corriger_offres.py
- corriger_offres.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- fermedesaintemarthe.py
- gammvert.py + naudet.py
- heijnen.py
- jardinecologique.py
- lejardindesgazelles.py
- formatting.py + lesjardinssereins.py
- plantesshopping.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- planfor.py + truffaut.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- santonine.py
- zfarm.py
- decrire_varietes.py
- corriger_offres.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- aquastore.py
- jardinerie.py
- lejardindeau.py
- promofleur.py
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- attitudejardin.py
- croux.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- ripaud.py
- senteursduquercy.py
- matching.py + SKILL.md
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_naudet.py
- test_rangements.py
- chateldesvivaces.py
- hippuris.py
- lejardindepascal.py
- mapepiniere.py
- rouepepinieres.py
- DEMARRAGE.md + SKILL.md
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- attitudejardin.py
- georgesdelbard.py
- jardintropic.py
- pentyfruits.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rayondeserre.py
- SKILL.md
- COULEURS.md
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
- arborescence.py
- actualiser.yml
- actualiser.yml
- http.py
- actualiser.yml
- test_attitudejardin.py
- test_porte_greffe.py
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

## Communities (149 total, 45 thin omitted)

### Community 0 - "chutes.py + test_chutes.py"
Cohesion: 0.05
Nodes (21): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+13 more)

### Community 1 - "formatting.py + lejardindepascal.py"
Cohesion: 0.08
Nodes (19): _format(), _port(), _prix(), contenant_pv(), forme_pv(), _port(), forme_jdp(), hauteur_forme() (+11 more)

### Community 2 - "aquastore.py + aucoindufruit.py"
Cohesion: 0.09
Nodes (10): _var(), _texte(), _prix(), _texte(), _variete(), _texte(), _texte(), _nombre() (+2 more)

### Community 3 - "lagreentouch.py + gaujard.py"
Cohesion: 0.06
Nodes (31): _litres(), _texte(), lire_fiche(), _prix(), _texte(), _num(), _texte(), _variete() (+23 more)

### Community 4 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 5 - "promessedefleurs.py + bakker.py"
Cohesion: 0.05
Nodes (16): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes() (+8 more)

### Community 6 - "lots.py"
Cohesion: 0.09
Nodes (7): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), verdict()

### Community 7 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (15): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+7 more)

### Community 8 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (11): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), _lignes(), Varietes (+3 more)

### Community 9 - "test_tronc_age.py + baisses.py"
Cohesion: 0.10
Nodes (17): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+9 more)

### Community 10 - "http.py + test_refus_temporaire.py"
Cohesion: 0.08
Nodes (22): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), charger(), lister(), test_enchainement(), test_etape_sans_reste() (+14 more)

### Community 11 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 12 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 13 - "asimine.py + lapepinieredufruitier.py"
Cohesion: 0.08
Nodes (15): _format(), _texte(), _format(), _format(), _hauteur(), _contenant(), _format(), _hauteur() (+7 more)

### Community 14 - "heijnen.py + vegetaleo.py"
Cohesion: 0.08
Nodes (12): _texte(), _texte(), _contenant(), _hauteur(), _jsonld(), _texte(), option_grisee(), _groupe() (+4 more)

### Community 15 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 16 - "bdd.py + extraire_lot.py"
Cohesion: 0.10
Nodes (15): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+7 more)

### Community 17 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 18 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 19 - "matching.py"
Cohesion: 0.11
Nodes (15): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+7 more)

### Community 20 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 21 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 22 - "jardintropic.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _taille_adresse(), _txt()

### Community 23 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 24 - "vegetaleo.py + arboriverse.py"
Cohesion: 0.14
Nodes (6): Adaptateur, Adaptateur, Adaptateur, _latin(), Offre, Export

### Community 25 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 26 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 27 - "lagreentouch.py"
Cohesion: 0.11
Nodes (9): Adaptateur, _assortiment(), _decor(), _format_titre(), _nb(), _nb_fiche(), _port(), _producteur() (+1 more)

### Community 28 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 29 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 30 - "leaderplant.py + jabouin.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _cle(), _grille(), Adaptateur, ligne(), _hauteur(), _texte()

### Community 31 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 32 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 33 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 34 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 35 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 36 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 37 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 38 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 39 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 40 - "test_filet_melanges.py + test_porte_greffe_seul.py"
Cohesion: 0.18
Nodes (6): hors_plante(), melange_ecarte(), Filet, offre(), garde(), PorteGreffeSeul

### Community 41 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 44 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 45 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 52 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 53 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 54 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 55 - "aucoindufruit.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _objet()

### Community 56 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 57 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 58 - "plantesavenue.py + http.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _contenant(), _forme(), _prix(), _texte(), ClientPoli

### Community 59 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 61 - "corriger_offres.py"
Cohesion: 0.29
Nodes (3): cle(), norm(), k()

### Community 62 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 63 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 65 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 66 - "gammvert.py + naudet.py"
Cohesion: 0.15
Nodes (3): _contenant(), _texte(), _lot_naudet()

### Community 67 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 68 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 70 - "formatting.py + lesjardinssereins.py"
Cohesion: 0.18
Nodes (6): _lire(), _texte(), _fr(), frais_port(), _frais_port(), _nombre()

### Community 71 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 72 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 73 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 74 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 76 - "planfor.py + truffaut.py"
Cohesion: 0.17
Nodes (5): _contenant(), _texte(), _port(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 80 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 81 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 82 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 83 - "corriger_offres.py"
Cohesion: 0.18
Nodes (4): lignes_arrivee(), lire(), plantes_relevees(), retirer_doublons_arrivee()

### Community 84 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 85 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 87 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 88 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 89 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 91 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 92 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 101 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 102 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 103 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 107 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 111 - "DEMARRAGE.md + SKILL.md"
Cohesion: 0.31
Nodes (7): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve

### Community 112 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 113 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 114 - "attitudejardin.py"
Cohesion: 0.32
Nodes (4): _contenant(), _hauteur(), _sans_supplement(), _texte()

### Community 115 - "georgesdelbard.py"
Cohesion: 0.32
Nodes (4): lire_fiche(), _port(), _skus(), _texte()

### Community 116 - "jardintropic.py"
Cohesion: 0.32
Nodes (3): _format(), _format_option(), _format_titre()

### Community 121 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 122 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 123 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 129 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 130 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 131 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 132 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 133 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 134 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 135 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 139 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 140 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 142 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 798 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **45 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `vegetaleo.py + arboriverse.py` to `chutes.py + test_chutes.py`, `formatting.py + lejardindepascal.py`, `aquastore.py + aucoindufruit.py`, `lagreentouch.py + gaujard.py`, `promessedefleurs.py + bakker.py`, `lots.py`, `planfor.py + test_recherches.py`, `test_tronc_age.py + baisses.py`, `asimine.py + lapepinieredufruitier.py`, `heijnen.py + vegetaleo.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `plantandstories.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `leaderplant.py + jabouin.py`, `clorofila.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `test_filet_melanges.py + test_porte_greffe_seul.py`, `truffaut.py + meillandrichardier.py`, `asimine.py`, `lamaisondubananier.py`, `plantearomatique.py`, `rosesandreeve.py`, `verdiagarden.py`, `arborescence.py`, `aucoindufruit.py`, `gammvert.py`, `lafermedemargaux.py`, `plantesavenue.py + http.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `gammvert.py + naudet.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `formatting.py + lesjardinssereins.py`, `plantesshopping.py`, `planfor.py + truffaut.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `zfarm.py`, `aquastore.py`, `jardinerie.py`, `lejardindeau.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `ripaud.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `mapepiniere.py`, `rouepepinieres.py`, `attitudejardin.py`, `georgesdelbard.py`, `jardintropic.py`, `pentyfruits.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `pepinieredelarz.py`, `arborescence.py`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `chutes.py + test_chutes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04741000877963126 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `plantesavenue.py + http.py` to `pepinieredelarz.py`, `formatting.py + lejardindepascal.py`, `aquastore.py + aucoindufruit.py`, `lagreentouch.py + gaujard.py`, `verifier_couleurs.py + couleurs.py`, `promessedefleurs.py + bakker.py`, `planfor.py + test_recherches.py`, `http.py + test_refus_temporaire.py`, `asimine.py + lapepinieredufruitier.py`, `heijnen.py + vegetaleo.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `plantandstories.py`, `vegetaleo.py + arboriverse.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `leaderplant.py + jabouin.py`, `clorofila.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `truffaut.py + meillandrichardier.py`, `asimine.py`, `lamaisondubananier.py`, `plantearomatique.py`, `rosesandreeve.py`, `verdiagarden.py`, `arborescence.py`, `aucoindufruit.py`, `gammvert.py`, `lafermedemargaux.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `gammvert.py + naudet.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `formatting.py + lesjardinssereins.py`, `plantesshopping.py`, `planfor.py + truffaut.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `zfarm.py`, `decrire_varietes.py`, `aquastore.py`, `jardinerie.py`, `lejardindeau.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `ripaud.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `mapepiniere.py`, `rouepepinieres.py`, `attitudejardin.py`, `georgesdelbard.py`, `jardintropic.py`, `pentyfruits.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rayondeserre.py`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + lejardindepascal.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07885304659498207 - nodes in this community are weakly interconnected._