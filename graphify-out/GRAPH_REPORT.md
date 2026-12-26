# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 172 files · ~172,777 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2662 nodes · 7201 edges · 168 communities (125 shown, 43 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b898c5c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- pepinieredelarz.py
- formatting.py + jardindupicvert.py
- bdd.py + corriger_offres.py
- lots.py
- run.py + chutes.py
- test_planfor.py + test_pepinieredelajarine.py
- test_chutes.py + chutes.py
- planfor.py + test_recherches.py
- etape.yml
- actualiser_mac.yml
- matching.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_doublons_prix_b.py
- promessedefleurs.py + arboriverse.py
- jardintropic.py
- lagreentouch.py
- test_couleurs.py
- promessedefleurs.py + gaujard.py
- import_releve.js
- corriger_offres.py
- pepinierejardinforet.py
- aatreeshop.py
- plantandstories.py
- test_plantandstories.py
- naudet.py
- test_arborescence.py
- arborescence.py
- botanic.py
- clorofila.py
- test_refus_temporaire.py + test_etapes.py
- test_doublons_prix.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- doublons-prix-dp-b.md + formatting.py
- test_formes_deux_prix.py
- test_lagreentouch.py
- alsagarden.py
- COORDINATION.md
- test_promessedefleurs.py
- test_rangements.py
- lafermedemargaux.py
- lejardindesgazelles.py
- gammvert.py
- leaderplant.py
- plantearomatique.py
- plantesavenue.py
- baisses.py + DEMARRAGE.md
- formatting.py + DEMARRAGE.md
- matching.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- heijnen.py + botanic.py
- jardinecologique.py
- lamaisondubananier.py
- meillandrichardier.py
- plantesshopping.py
- verdiagarden.py
- http.py + test_robots.py
- DEMARRAGE.md + etape.yml
- test_offres_mal_classees.py
- attitudejardin.py
- aucoindufruit.py
- fermedesaintemarthe.py
- georgesdelbard.py
- pepinieresrouxel.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- zfarm.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- aromatiques.py
- truffaut.py + georgesdelbard.py
- gaujard.py
- jabouin.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- rosesandreeve.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_doublons_prix_a.py
- test_jardintropic.py
- test_rangements.py
- foudebassin.py
- heijnen.py
- jardinnelumbo.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- chateldesvivaces.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- http.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_naudet.py
- hippuris.py
- rayondeserre.py
- truffaut.py + http.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- bakker.py
- willemse.py
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- doublons-prix-a.md
- test_autre_genre.py
- test_lagreentouch.py
- test_noms_mal_ranges.py
- lapepinieredufruitier.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- test_porte_greffe.py
- actualiser.yml
- actualiser.yml
- recherches.py
- actualiser.yml
- test_attitudejardin.py
- test_aucoindufruit.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 289 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `Plante` - 97 edges
7. `taille_contenant()` - 92 edges
8. `repartis()` - 89 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Causes` --references--> `hauteur_forme()`  [INFERRED]
  docs/doublons-prix-a.md → adapters/lejardindepascal.py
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

## Communities (168 total, 43 thin omitted)

### Community 0 - "pepinieredelarz.py"
Cohesion: 0.08
Nodes (7): Adaptateur, _prix(), _texte(), _fr(), _nombre(), ClientPoli, InterditParRobots

### Community 1 - "formatting.py + jardindupicvert.py"
Cohesion: 0.07
Nodes (18): _format(), _port(), contenant_pv(), forme_pv(), hauteur_forme(), _sans_zeros(), _format(), _format() (+10 more)

### Community 2 - "bdd.py + corriger_offres.py"
Cohesion: 0.06
Nodes (24): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+16 more)

### Community 3 - "lots.py"
Cohesion: 0.08
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 4 - "run.py + chutes.py"
Cohesion: 0.06
Nodes (18): acceptee_depuis(), Chute, juger(), precedents(), _cle(), garder_moins_chere(), _nombre(), raison() (+10 more)

### Community 5 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (15): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+7 more)

### Community 6 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (15): compter(), ecartees_expres(), est_offre(), page(), voulue(), hors_plante(), melange_ecarte(), Regle (+7 more)

### Community 7 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (12): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile(), _fichiers() (+4 more)

### Community 8 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 9 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 10 - "matching.py"
Cohesion: 0.08
Nodes (20): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+12 more)

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 13 - "promessedefleurs.py + arboriverse.py"
Cohesion: 0.11
Nodes (10): Adaptateur, _format(), _texte(), Adaptateur, Adaptateur, offre(), contenant_pdf(), _fiches_validees() (+2 more)

### Community 14 - "jardintropic.py"
Cohesion: 0.08
Nodes (12): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+4 more)

### Community 15 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 16 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 17 - "promessedefleurs.py + gaujard.py"
Cohesion: 0.08
Nodes (15): hauteur_taille(), groupe_de_varietes(), lire_fiche(), _prix(), _texte(), _charpentes(), forme_jdp(), _lire() (+7 more)

### Community 18 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 19 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 20 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 21 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 22 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 23 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 24 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 25 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 26 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 27 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 28 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 29 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 30 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 31 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 33 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 34 - "doublons-prix-dp-b.md + formatting.py"
Cohesion: 0.13
Nodes (11): age_de(), circonference_de(), _segments(), Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026) (+3 more)

### Community 35 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 36 - "test_lagreentouch.py"
Cohesion: 0.15
Nodes (5): adaptateur(), CachePot, Lots, Page, produit()

### Community 37 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 38 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 39 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 41 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 42 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 43 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 44 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 45 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 46 - "plantesavenue.py"
Cohesion: 0.21
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 47 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 48 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.14
Nodes (9): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Export (+1 more)

### Community 49 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 50 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 51 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 52 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 53 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 54 - "heijnen.py + botanic.py"
Cohesion: 0.19
Nodes (7): _attribut(), _contenant(), _fiche(), _hauteur(), _jsonld(), _prop(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 55 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 56 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 57 - "meillandrichardier.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 58 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 59 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 60 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 61 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 63 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 64 - "aucoindufruit.py"
Cohesion: 0.20
Nodes (5): Adaptateur, _charge_next(), latin_corrige(), _objet(), _texte()

### Community 65 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 66 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 67 - "pepinieresrouxel.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 68 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 69 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 70 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 71 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 72 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 74 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 75 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 76 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 77 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 78 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 79 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 80 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 81 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 83 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 84 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 85 - "truffaut.py + georgesdelbard.py"
Cohesion: 0.24
Nodes (5): _sans_supplement(), _port(), _port(), _texte(), prix_fr()

### Community 87 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 88 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 89 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 90 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 92 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _produit(), _texte()

### Community 93 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 94 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 96 - "test_doublons_prix_a.py"
Cohesion: 0.29
Nodes (5): Aatreeshop, deux_prix(), page(), Pascal, pascal()

### Community 97 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 99 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 100 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 101 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 105 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 106 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 107 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 108 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 109 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 110 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 113 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 114 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 116 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 118 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 119 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 121 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 124 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 125 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 126 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 127 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 128 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 131 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 132 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 136 - "doublons-prix-a.md"
Cohesion: 0.29
Nodes (6): Causes, En bref, Les deux colonnes : où en est-on, Libellés identiques trouvés sur les 17 pages lues (à trancher), Tests, Un même produit à deux prix : lot dp-a (24/12/2026)

### Community 141 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 142 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 143 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 144 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 145 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 146 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 147 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 151 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 152 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 154 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 848 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `promessedefleurs.py + arboriverse.py` to `pepinieredelarz.py`, `formatting.py + jardindupicvert.py`, `bakker.py`, `willemse.py`, `run.py + chutes.py`, `lots.py`, `test_chutes.py + chutes.py`, `planfor.py + test_recherches.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lapepinieredufruitier.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `naudet.py`, `arborescence.py`, `botanic.py`, `clorofila.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `lafermedemargaux.py`, `lejardindesgazelles.py`, `gammvert.py`, `leaderplant.py`, `plantearomatique.py`, `plantesavenue.py`, `formatting.py + DEMARRAGE.md`, `test_tronc_age.py`, `heijnen.py + botanic.py`, `jardinecologique.py`, `lamaisondubananier.py`, `meillandrichardier.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `aucoindufruit.py`, `fermedesaintemarthe.py`, `georgesdelbard.py`, `pepinieresrouxel.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `truffaut.py + georgesdelbard.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `foudebassin.py`, `heijnen.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `rayondeserre.py`, `truffaut.py + http.py`, `SKILL.md`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `pepinieredelarz.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07873227689741451 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `DEMARRAGE.md + verdict_essai.py`, `actualiser.yml + bilan_run.py`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + jardindupicvert.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07120253164556962 - nodes in this community are weakly interconnected._