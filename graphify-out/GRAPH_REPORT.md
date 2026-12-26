# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 177 files · ~177,139 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2748 nodes · 7377 edges · 165 communities (118 shown, 47 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 444 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3f43bdc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- formatting.py + jardindupicvert.py
- lots.py + corriger_offres.py
- test_tronc_age.py + baisses.py
- test_planfor.py + test_pepinieredelajarine.py
- chutes.py + test_chutes.py
- planfor.py + test_recherches.py
- bdd.py + test_synonymes.py
- jabouin.py + arborescence.py
- etape.yml
- run.py + doublons_prix.py
- actualiser_mac.yml
- test_doublons_prix_b.py
- pepiniereauguste.py + test_pepiniereauguste.py
- jardintropic.py
- rosesandreeve.py + test_controle_200.py
- lagreentouch.py
- matching.py
- test_jardintropic.py
- test_couleurs.py
- test_filet_melanges.py + test_porte_greffe_seul.py
- corriger_offres.py
- import_releve.js
- pentyfruits.py + pepinieredelarz.py
- aatreeshop.py
- promessedefleurs.py + arboriverse.py
- botanic.py
- pepinierejardinforet.py
- plantandstories.py
- test_plantandstories.py
- naudet.py
- test_arborescence.py
- test_controle_200.py
- clorofila.py
- heijnen.py
- jardinecologique.py
- test_refus_temporaire.py + test_etapes.py
- test_doublons_prix.py
- aromaticulture.py + prestashop.py
- meillandrichardier.py + georgesdelbard.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- test_formes_deux_prix.py
- test_lagreentouch.py
- test_promessedefleurs.py
- alsagarden.py
- pepinieresrouxel.py
- COORDINATION.md
- SKILL.md + matching.py
- decrire_varietes.py + resume.py
- DEMARRAGE.md + etape.yml
- test_rangements.py
- aucoindufruit.py
- lafermedemargaux.py
- lejardindesgazelles.py
- asimine.py
- attitudejardin.py
- gammvert.py
- plantearomatique.py
- zfarm.py
- matching.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_willemse_bakker.py
- chateldesvivaces.py + test_controle_200.py
- georgesdelbard.py
- lamaisondubananier.py
- vegetaleo.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- arborescence.py
- fermedesaintemarthe.py
- leaderplant.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- jardindupicvert.py
- doublons-prix-a.md + lejardindepascal.py
- plantesshopping.py
- santonine.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- plantesavenue.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_doublons_prix_a.py
- test_rangements.py
- foudebassin.py
- jardinnelumbo.py
- promofleur.py
- ripaud.py
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- http.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_naudet.py
- hippuris.py
- mapepiniere.py
- rayondeserre.py
- truffaut.py + http.py
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_autre_espece.py
- test_lapepinieredufruitier.py
- bakker.py
- willemse.py
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_controle_200.py
- test_nom_autre_fiche.py
- test_porte_greffe.py
- actualiser.yml
- actualiser.yml
- jardintropic.py + test_controle_200.py
- actualiser.yml
- test_attitudejardin.py
- test_aucoindufruit.py
- test_couleurs.py
- test_couleurs.py
- test_lagreentouch.py
- test_porte_greffe.py
- test_type_quantite.py
- aromatiques.py
- leaderplant.py
- plantesshopping.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 289 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `Plante` - 99 edges
7. `taille_contenant()` - 92 edges
8. `repartis()` - 89 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Causes` --references--> `hauteur_forme()`  [INFERRED]
  docs/doublons-prix-a.md → adapters/lejardindepascal.py
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (165 total, 47 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (6): _texte(), _texte(), _fr(), _nombre(), InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 1 - "formatting.py + jardindupicvert.py"
Cohesion: 0.08
Nodes (23): _format(), _format(), _port(), contenant_pv(), forme_pv(), _format(), _format(), _format() (+15 more)

### Community 2 - "lots.py + corriger_offres.py"
Cohesion: 0.06
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+3 more)

### Community 3 - "test_tronc_age.py + baisses.py"
Cohesion: 0.06
Nodes (26): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+18 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.08
Nodes (15): Plante, Variete, HorsPlante, CitronPasLime, BonnePlante, Formats, ligne(), releve() (+7 more)

### Community 5 - "chutes.py + test_chutes.py"
Cohesion: 0.06
Nodes (13): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+5 more)

### Community 6 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (13): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile(), _fichiers() (+5 more)

### Community 7 - "bdd.py + test_synonymes.py"
Cohesion: 0.08
Nodes (18): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+10 more)

### Community 8 - "jabouin.py + arborescence.py"
Cohesion: 0.06
Nodes (23): contenant_arbo(), _litres(), taille_arbo(), _texte(), _hauteur(), groupe_de_varietes(), lire_fiche(), _prix() (+15 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "run.py + doublons_prix.py"
Cohesion: 0.07
Nodes (15): _cle(), garder_moins_chere(), _nombre(), raison(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte() (+7 more)

### Community 11 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 13 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 14 - "jardintropic.py"
Cohesion: 0.08
Nodes (12): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+4 more)

### Community 15 - "rosesandreeve.py + test_controle_200.py"
Cohesion: 0.09
Nodes (11): Adaptateur, est_tige(), _formats(), _nom_vendu(), noms_entiers(), _produit(), _rosa(), rosiers_bdd() (+3 more)

### Community 16 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 17 - "matching.py"
Cohesion: 0.09
Nodes (17): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+9 more)

### Community 18 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 19 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 20 - "test_filet_melanges.py + test_porte_greffe_seul.py"
Cohesion: 0.11
Nodes (9): type_produit_de(), hors_plante(), melange_ecarte(), Filet, offre(), garde(), PorteGreffeSeul, TypeProduit (+1 more)

### Community 21 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), cles()

### Community 22 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 23 - "pentyfruits.py + pepinieredelarz.py"
Cohesion: 0.11
Nodes (8): _format(), Adaptateur, _contenant(), _texte(), Adaptateur, _prix(), _texte(), ClientPoli

### Community 24 - "aatreeshop.py"
Cohesion: 0.14
Nodes (12): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+4 more)

### Community 25 - "promessedefleurs.py + arboriverse.py"
Cohesion: 0.13
Nodes (6): Adaptateur, _texte(), Adaptateur, Adaptateur, offre(), Offre

### Community 26 - "botanic.py"
Cohesion: 0.11
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 27 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 28 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 29 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 30 - "naudet.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 31 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 32 - "test_controle_200.py"
Cohesion: 0.13
Nodes (6): Client, lire(), MauvaisesPlantes, plante(), RetraitSurPlace, VarieteDuTitre

### Community 33 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 34 - "heijnen.py"
Cohesion: 0.13
Nodes (9): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+1 more)

### Community 35 - "jardinecologique.py"
Cohesion: 0.15
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 36 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 37 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 38 - "aromaticulture.py + prestashop.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _texte(), vente_fermee(), VenteFermee

### Community 39 - "meillandrichardier.py + georgesdelbard.py"
Cohesion: 0.13
Nodes (6): _port(), Adaptateur, contenant_mr(), _groupe(), _texte(), lire_collection()

### Community 40 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 41 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 42 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 43 - "test_lagreentouch.py"
Cohesion: 0.15
Nodes (5): adaptateur(), CachePot, Lots, Page, produit()

### Community 44 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 45 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 46 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 47 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 48 - "SKILL.md + matching.py"
Cohesion: 0.12
Nodes (14): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+6 more)

### Community 49 - "decrire_varietes.py + resume.py"
Cohesion: 0.16
Nodes (9): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), extraire(), lire_site(), main(), metres(), simple(), texte(), lire() (+1 more)

### Community 50 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 52 - "aucoindufruit.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _charge_next(), hauteur_taille(), latin_corrige(), _objet(), _texte()

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 54 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 55 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 56 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 57 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 58 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 59 - "zfarm.py"
Cohesion: 0.17
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 60 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 61 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 62 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 63 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 64 - "chateldesvivaces.py + test_controle_200.py"
Cohesion: 0.18
Nodes (5): Adaptateur, grand_sujet(), message_stock(), _prix(), _texte()

### Community 65 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 66 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 67 - "vegetaleo.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 68 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 70 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 71 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 72 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 73 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 74 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 75 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 76 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 77 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 78 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 79 - "doublons-prix-a.md + lejardindepascal.py"
Cohesion: 0.15
Nodes (9): forme_jdp(), hauteur_forme(), _sans_zeros(), Causes, En bref, Les deux colonnes : où en est-on, Libellés identiques trouvés sur les 17 pages lues (à trancher), Tests (+1 more)

### Community 80 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 81 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 82 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 83 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 84 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 85 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 87 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 89 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 90 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 91 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 93 - "plantesavenue.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _hauteur(), _prix(), _texte()

### Community 94 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 95 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 96 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 98 - "test_doublons_prix_a.py"
Cohesion: 0.29
Nodes (5): Aatreeshop, deux_prix(), page(), Pascal, pascal()

### Community 100 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 101 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 104 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 105 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 109 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 110 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 113 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 114 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 116 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 120 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 121 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 123 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 127 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 128 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 134 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 135 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 136 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 137 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 138 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 139 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 140 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 145 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 146 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 148 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 885 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **47 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `promessedefleurs.py + arboriverse.py` to `formatting.py`, `formatting.py + jardindupicvert.py`, `lots.py + corriger_offres.py`, `test_tronc_age.py + baisses.py`, `chutes.py + test_chutes.py`, `planfor.py + test_recherches.py`, `jabouin.py + arborescence.py`, `run.py + doublons_prix.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `rosesandreeve.py + test_controle_200.py`, `lagreentouch.py`, `test_filet_melanges.py + test_porte_greffe_seul.py`, `pentyfruits.py + pepinieredelarz.py`, `aatreeshop.py`, `botanic.py`, `pepinierejardinforet.py`, `plantandstories.py`, `naudet.py`, `clorofila.py`, `heijnen.py`, `jardinecologique.py`, `aromaticulture.py + prestashop.py`, `meillandrichardier.py + georgesdelbard.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `pepinieresrouxel.py`, `SKILL.md + matching.py`, `aucoindufruit.py`, `lafermedemargaux.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `plantearomatique.py`, `zfarm.py`, `chateldesvivaces.py + test_controle_200.py`, `georgesdelbard.py`, `lamaisondubananier.py`, `vegetaleo.py`, `arborescence.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `serreodelices.py`, `test_chutes.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `plantesavenue.py`, `foudebassin.py`, `jardinnelumbo.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `rayondeserre.py`, `truffaut.py + http.py`, `bakker.py`, `gammvert.py + jardintropic.py`, `willemse.py`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07979033197437391 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + jardindupicvert.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07699089039083162 - nodes in this community are weakly interconnected._