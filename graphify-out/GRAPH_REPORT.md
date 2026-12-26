# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 170 files · ~172,253 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2644 nodes · 7166 edges · 170 communities (115 shown, 55 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `865586e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- plantesshopping.py
- lagreentouch.py + attitudejardin.py
- formatting.py + plantesavenue.py
- test_chutes.py + chutes.py
- matching.py + DEMARRAGE.md
- recherches.py
- test_planfor.py + test_pepinieredelajarine.py
- run.py + doublons_prix.py
- etape.yml
- actualiser_mac.yml
- test_doublons_prix_b.py
- test_recherches.py + planfor.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_naudet.py + lots.py
- formatting.py + pentyfruits.py
- test_jardintropic.py
- corriger_offres.py
- test_couleurs.py
- jardintropic.py
- import_releve.js
- bdd.py + test_synonymes.py
- lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- lapepinieredufruitier.py
- test_plantandstories.py
- botanic.py
- lejardindepascal.py + doublons-prix-a.md
- promessedefleurs.py
- test_arborescence.py
- clorofila.py
- naudet.py
- test_refus_temporaire.py + test_etapes.py
- test_doublons_prix.py
- test_lagreentouch.py
- plantandstories.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- alsagarden.py
- arborescence.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- pepinieredelarz.py + lesjardinssereins.py
- test_rangements.py
- formatting.py + test_tronc_age.py
- asimine.py
- baisses.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_doublons_prix_a.py + test_doublons_prix.py
- test_tronc_age.py
- test_willemse_bakker.py
- lejardindesgazelles.py + pepinieredelajarine.py
- plantearomatique.py
- verdiagarden.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- gammvert.py
- jabouin.py
- lafermedemargaux.py
- leaderplant.py
- serreodelices.py
- extraire_lot.py + DEMARRAGE.md
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardinecologique.py
- lamaisondubananier.py
- lejardindesgazelles.py
- plantesshopping.py
- rosesandreeve.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- zfarm.py
- DEMARRAGE.md + verdict_essai.py
- decrire_varietes.py
- actualiser.yml
- actualiser.yml
- etape.yml + actualiser.sh
- construire-map.py
- test_rangements.py
- aquastore.py
- attitudejardin.py
- aucoindufruit.py
- croux.py
- heijnen.py
- heijnen.py
- jardinerie.py
- lejardindeau.py
- promofleur.py
- COORDINATION.md
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- mapepiniere.py
- planfor.py
- ripaud.py
- senteursduquercy.py
- truffaut.py + http.py
- test_type_quantite.py + formatting.py
- http.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- chateldesvivaces.py
- hippuris.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- bakker.py
- georgesdelbard.py
- jardintropic.py
- pentyfruits.py
- pepinieres_huchet.py
- rayondeserre.py
- willemse.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- meillandrichardier.py
- plantesavenue.py
- corriger_offres.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- arboriverse.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_porte_greffe.py
- doublons-prix-dp-b.md
- actualiser.yml
- actualiser.yml
- asimine.py
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_lagreentouch.py
- test_porte_greffe.py
- test_import_releve.py
- leaderplant.py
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
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (170 total, 55 thin omitted)

### Community 0 - "plantesshopping.py"
Cohesion: 0.08
Nodes (18): _var(), _texte(), _texte(), _prix(), _variete(), _texte(), _donnees(), _prix() (+10 more)

### Community 1 - "lagreentouch.py + attitudejardin.py"
Cohesion: 0.05
Nodes (36): _litres(), _texte(), _contenant(), _hauteur(), _sans_supplement(), _texte(), hauteur_taille(), _texte() (+28 more)

### Community 2 - "formatting.py + plantesavenue.py"
Cohesion: 0.08
Nodes (20): _format(), groupe_de_varietes(), _port(), contenant_pv(), forme_pv(), contenant_mr(), _texte(), _contenant() (+12 more)

### Community 3 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 4 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (31): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+23 more)

### Community 5 - "recherches.py"
Cohesion: 0.09
Nodes (3): _lignes(), lire(), main()

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.10
Nodes (14): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+6 more)

### Community 7 - "run.py + doublons_prix.py"
Cohesion: 0.07
Nodes (18): acceptee_depuis(), precedents(), _cle(), garder_moins_chere(), _nombre(), raison(), Actualisation automatique (prix, stocks), sans Claude, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs (+10 more)

### Community 8 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 9 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 10 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 11 - "test_recherches.py + planfor.py"
Cohesion: 0.09
Nodes (8): Adaptateur, _variete_utile(), _fichiers(), Varietes, Base, Choix, Planfor, plante()

### Community 12 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 13 - "test_naudet.py + lots.py"
Cohesion: 0.10
Nodes (9): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Naudet (+1 more)

### Community 14 - "formatting.py + pentyfruits.py"
Cohesion: 0.08
Nodes (13): _format(), _texte(), _format(), _contenant(), _contenant(), _contenant(), _texte(), _format() (+5 more)

### Community 15 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 16 - "corriger_offres.py"
Cohesion: 0.15
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 17 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 18 - "jardintropic.py"
Cohesion: 0.10
Nodes (9): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _repare(), _taille_adresse() (+1 more)

### Community 19 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 20 - "bdd.py + test_synonymes.py"
Cohesion: 0.12
Nodes (10): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+2 more)

### Community 21 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _moins_chere_par_decor(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 22 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 23 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 24 - "lapepinieredufruitier.py"
Cohesion: 0.12
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 25 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 26 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 27 - "lejardindepascal.py + doublons-prix-a.md"
Cohesion: 0.11
Nodes (11): Adaptateur, forme_jdp(), hauteur_forme(), _sans_zeros(), _texte(), Causes, En bref, Les deux colonnes : où en est-on (+3 more)

### Community 28 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 29 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 30 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 31 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 32 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 33 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 34 - "test_lagreentouch.py"
Cohesion: 0.16
Nodes (6): adaptateur(), analyse(), CachePot, Lots, Page, produit()

### Community 35 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 36 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 37 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 38 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 39 - "arborescence.py"
Cohesion: 0.13
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, page_entiere(), taille_arbo()

### Community 40 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 41 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 42 - "pepinieredelarz.py + lesjardinssereins.py"
Cohesion: 0.17
Nodes (7): Adaptateur, Adaptateur, _prix(), frais_port(), _frais_port(), Offre, Export

### Community 44 - "formatting.py + test_tronc_age.py"
Cohesion: 0.18
Nodes (8): age_de(), circonference_de(), _segments(), Circonférence et âge, retirer_doublons_arrivee(), cles(), Colonnes, Lecture

### Community 45 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 49 - "test_doublons_prix_a.py + test_doublons_prix.py"
Cohesion: 0.20
Nodes (6): Aatreeshop, deux_prix(), page(), Pascal, pascal(), VraiesPages

### Community 50 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 51 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 52 - "lejardindesgazelles.py + pepinieredelajarine.py"
Cohesion: 0.14
Nodes (6): _fmt_contenant(), _hauteur(), _texte(), _texte(), _format(), _texte()

### Community 54 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 55 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 57 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 58 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 59 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 60 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 61 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 62 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (7): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), ecrire_especes(), main(), num()

### Community 63 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 64 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 65 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 66 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 68 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 69 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 70 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 72 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 73 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 74 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 75 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 76 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 77 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 82 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 83 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 84 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 85 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 86 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 87 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 88 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 89 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 92 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 94 - "aucoindufruit.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _charge_next(), _objet()

### Community 96 - "heijnen.py"
Cohesion: 0.24
Nodes (6): _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _prop()

### Community 97 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 98 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 99 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 101 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 102 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 103 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 109 - "planfor.py"
Cohesion: 0.20
Nodes (5): _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 113 - "test_type_quantite.py + formatting.py"
Cohesion: 0.24
Nodes (3): quantite_de(), Quantite, TypeProduit

### Community 115 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 116 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 118 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 121 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 122 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 123 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 124 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 126 - "georgesdelbard.py"
Cohesion: 0.32
Nodes (4): lire_fiche(), _port(), _skus(), _texte()

### Community 127 - "jardintropic.py"
Cohesion: 0.32
Nodes (3): _format(), _format_option(), _format_titre()

### Community 132 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 133 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 134 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 143 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 144 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 145 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 146 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 147 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 148 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 149 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 152 - "doublons-prix-dp-b.md"
Cohesion: 0.40
Nodes (4): Choix faits, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 153 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 154 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 156 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 841 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **55 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pepinieredelarz.py + lesjardinssereins.py` to `plantesshopping.py`, `lagreentouch.py + attitudejardin.py`, `formatting.py + plantesavenue.py`, `test_chutes.py + chutes.py`, `recherches.py`, `run.py + doublons_prix.py`, `test_recherches.py + planfor.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `formatting.py + pentyfruits.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lapepinieredufruitier.py`, `botanic.py`, `lejardindepascal.py + doublons-prix-a.md`, `promessedefleurs.py`, `clorofila.py`, `naudet.py`, `plantandstories.py`, `alsagarden.py`, `arborescence.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `asimine.py`, `test_tronc_age.py`, `lejardindesgazelles.py + pepinieredelajarine.py`, `plantearomatique.py`, `verdiagarden.py`, `gammvert.py`, `jabouin.py`, `lafermedemargaux.py`, `leaderplant.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lamaisondubananier.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `rosesandreeve.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `zfarm.py`, `aquastore.py`, `attitudejardin.py`, `aucoindufruit.py`, `croux.py`, `heijnen.py`, `heijnen.py`, `jardinerie.py`, `lejardindeau.py`, `promofleur.py`, `aromatiques.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `planfor.py`, `ripaud.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `test_type_quantite.py + formatting.py`, `chateldesvivaces.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `SKILL.md`, `bakker.py`, `georgesdelbard.py`, `jardintropic.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `willemse.py`, `meillandrichardier.py`, `plantesavenue.py`, `arboriverse.py`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `plantesshopping.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07737260402057036 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`, `run.py + doublons_prix.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lagreentouch.py + attitudejardin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.048130322102924845 - nodes in this community are weakly interconnected._