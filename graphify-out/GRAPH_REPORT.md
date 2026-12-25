# Graph Report - scraper-pepiniere  (2026-12-25)

## Corpus Check
- 146 files · ~153,354 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2530 nodes · 6895 edges · 154 communities (105 shown, 49 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 432 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8f78c49`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + plantesavenue.py
- pepinieres_huchet.py
- lots.py + corriger_offres.py
- matching.py + decrire_varietes.py
- promessedefleurs.py + bakker.py
- test_planfor.py + test_pepinieredelajarine.py
- test_chutes.py + chutes.py
- jabouin.py + gaujard.py
- lagreentouch.py + lesjardinssereins.py
- etape.yml
- actualiser_mac.yml
- naudet.py + chateldesvivaces.py
- test_recherches.py + planfor.py
- run.py + chutes.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_couleurs.py
- corriger_offres.py
- import_releve.js
- bdd.py + test_synonymes.py
- test_lagreentouch.py
- jardintropic.py
- pepinierejardinforet.py
- aatreeshop.py
- lagreentouch.py
- extraire_lot.py + DEMARRAGE.md
- baisses.py + formatting.py
- test_plantandstories.py
- botanic.py
- attitudejardin.py + lejardindeau.py
- test_arborescence.py
- aucoindufruit.py + truffaut.py
- clorofila.py
- SKILL.md + DEMARRAGE.md
- test_refus_temporaire.py + test_etapes.py
- lapepinieredufruitier.py
- plantandstories.py
- test_formes_deux_prix.py
- alsagarden.py
- arborescence.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- test_tronc_age.py + baisses.py
- DEMARRAGE.md + etape.yml
- test_promessedefleurs.py
- test_rangements.py
- arboriverse.py + jabouin.py
- asimine.py
- formatting.py + aucoindufruit.py
- gammvert.py
- leaderplant.py
- etape.yml
- notions.py
- test_willemse_bakker.py
- lamaisondubananier.py
- plantearomatique.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- georgesdelbard.py
- lafermedemargaux.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- fermedesaintemarthe.py
- heijnen.py
- jardinecologique.py
- lejardindesgazelles.py
- plantesshopping.py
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
- verdiagarden.py
- zfarm.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_jardintropic.py
- aquastore.py
- croux.py
- jardinerie.py
- planfor.py
- promofleur.py
- COORDINATION.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- attitudejardin.py
- foudebassin.py
- jardinnelumbo.py
- ripaud.py
- rosesandreeve.py
- senteursduquercy.py
- http.py
- actualiser.yml
- test_naudet.py
- test_rangements.py
- hippuris.py
- lejardindepascal.py
- lejardindepascal.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredesfruitiers.py
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- pentyfruits.py
- pepinieres_huchet.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- lejardindeau.py
- plantesavenue.py
- test_noms_mal_ranges.py
- lapepinieredufruitier.py
- lejardindesgazelles.py
- pepinieredelarz.py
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
- asimine.py
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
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
8. `Plante` - 84 edges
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

## Communities (154 total, 49 thin omitted)

### Community 0 - "formatting.py + plantesavenue.py"
Cohesion: 0.05
Nodes (33): _format(), _format(), _format(), _port(), _prix(), contenant_pv(), forme_pv(), _format() (+25 more)

### Community 1 - "pepinieres_huchet.py"
Cohesion: 0.08
Nodes (15): _var(), _prix(), _texte(), _variete(), _texte(), _texte(), _nombre(), _texte() (+7 more)

### Community 2 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+3 more)

### Community 3 - "matching.py + decrire_varietes.py"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+29 more)

### Community 4 - "promessedefleurs.py + bakker.py"
Cohesion: 0.05
Nodes (17): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes() (+9 more)

### Community 5 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.08
Nodes (16): Plante, Variete, AutreGenre, plante(), CitronPasLime, BonnePlante, Formats, ligne() (+8 more)

### Community 6 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 7 - "jabouin.py + gaujard.py"
Cohesion: 0.06
Nodes (25): _litres(), _texte(), _format(), lire_fiche(), _prix(), _texte(), _contenant(), _hauteur() (+17 more)

### Community 8 - "lagreentouch.py + lesjardinssereins.py"
Cohesion: 0.08
Nodes (17): _texte(), _texte(), _texte(), _texte(), _hauteur(), _lire_page(), _texte(), _lire() (+9 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 11 - "naudet.py + chateldesvivaces.py"
Cohesion: 0.08
Nodes (9): Adaptateur, _texte(), Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt(), Adaptateur (+1 more)

### Community 12 - "test_recherches.py + planfor.py"
Cohesion: 0.09
Nodes (8): Adaptateur, _variete_utile(), _fichiers(), Varietes, Base, Choix, Planfor, plante()

### Community 13 - "run.py + chutes.py"
Cohesion: 0.08
Nodes (10): acceptee_depuis(), precedents(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal() (+2 more)

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 15 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 16 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 17 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 18 - "bdd.py + test_synonymes.py"
Cohesion: 0.12
Nodes (10): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+2 more)

### Community 19 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 20 - "jardintropic.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _taille_adresse(), _txt()

### Community 21 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 22 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 23 - "lagreentouch.py"
Cohesion: 0.11
Nodes (9): Adaptateur, _assortiment(), _decor(), _format_titre(), _nb(), _nb_fiche(), _port(), _producteur() (+1 more)

### Community 24 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.13
Nodes (11): _lignes(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire(), ecrire_especes(), main() (+3 more)

### Community 25 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (12): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), verifier() (+4 more)

### Community 26 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 27 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 28 - "attitudejardin.py + lejardindeau.py"
Cohesion: 0.13
Nodes (11): _contenant(), _hauteur(), _sans_supplement(), _texte(), _port(), _texte(), _moins_chere_par_decor(), _lire_format() (+3 more)

### Community 29 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 30 - "aucoindufruit.py + truffaut.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _charge_next(), _objet(), Adaptateur

### Community 31 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 32 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.11
Nodes (17): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+9 more)

### Community 33 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 34 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 35 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 36 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 37 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 38 - "arborescence.py"
Cohesion: 0.13
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, page_entiere(), taille_arbo()

### Community 39 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 40 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 41 - "test_tronc_age.py + baisses.py"
Cohesion: 0.22
Nodes (5): suspectes(), Chaine, lignes(), offre(), ScriptImport

### Community 42 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 43 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 45 - "arboriverse.py + jabouin.py"
Cohesion: 0.22
Nodes (4): Adaptateur, Adaptateur, Adaptateur, Offre

### Community 46 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 47 - "formatting.py + aucoindufruit.py"
Cohesion: 0.13
Nodes (7): hauteur_taille(), _texte(), _prix(), _fr(), frais_port(), _frais_port(), _nombre()

### Community 48 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 49 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 50 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 51 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 52 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 53 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 55 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 57 - "georgesdelbard.py"
Cohesion: 0.20
Nodes (3): Adaptateur, lire_fiche(), _skus()

### Community 58 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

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

### Community 65 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 66 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 67 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 69 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 70 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 71 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 72 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 73 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 78 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 79 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 80 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 81 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 82 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 83 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 85 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 86 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 88 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 89 - "planfor.py"
Cohesion: 0.25
Nodes (5): _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 91 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 92 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 93 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 94 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 95 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 101 - "rosesandreeve.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _formats(), _texte()

### Community 104 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 107 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 108 - "lejardindepascal.py"
Cohesion: 0.22
Nodes (4): forme_jdp(), option_grisee(), _prix(), _sans_zeros()

### Community 113 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 114 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 115 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 119 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 120 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 121 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 128 - "lejardindesgazelles.py"
Cohesion: 0.40
Nodes (3): _fmt_contenant(), _hauteur(), _texte()

### Community 130 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 131 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 132 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 133 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 134 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 135 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 136 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 140 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 141 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 143 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 808 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + jabouin.py` to `formatting.py + plantesavenue.py`, `pepinieres_huchet.py`, `lots.py + corriger_offres.py`, `promessedefleurs.py + bakker.py`, `test_chutes.py + chutes.py`, `jabouin.py + gaujard.py`, `lagreentouch.py + lesjardinssereins.py`, `naudet.py + chateldesvivaces.py`, `test_recherches.py + planfor.py`, `run.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `baisses.py + formatting.py`, `botanic.py`, `attitudejardin.py + lejardindeau.py`, `aucoindufruit.py + truffaut.py`, `clorofila.py`, `SKILL.md + DEMARRAGE.md`, `lapepinieredufruitier.py`, `plantandstories.py`, `alsagarden.py`, `arborescence.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `test_tronc_age.py + baisses.py`, `asimine.py`, `formatting.py + aucoindufruit.py`, `gammvert.py`, `leaderplant.py`, `lamaisondubananier.py`, `plantearomatique.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `croux.py`, `jardinerie.py`, `planfor.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `foudebassin.py`, `jardinnelumbo.py`, `ripaud.py`, `rosesandreeve.py`, `senteursduquercy.py`, `hippuris.py`, `lejardindepascal.py`, `lejardindepascal.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `lapepinieredufruitier.py`, `lejardindesgazelles.py`, `pepinieredelarz.py`, `asimine.py`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05112347969490827 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pepinieres_huchet.py` to `formatting.py + plantesavenue.py`, `lejardindesgazelles.py`, `pepinieredelarz.py`, `matching.py + decrire_varietes.py`, `promessedefleurs.py + bakker.py`, `jabouin.py + gaujard.py`, `lagreentouch.py + lesjardinssereins.py`, `naudet.py + chateldesvivaces.py`, `test_recherches.py + planfor.py`, `asimine.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `attitudejardin.py + lejardindeau.py`, `aucoindufruit.py + truffaut.py`, `clorofila.py`, `SKILL.md + DEMARRAGE.md`, `lapepinieredufruitier.py`, `plantandstories.py`, `alsagarden.py`, `arborescence.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `arboriverse.py + jabouin.py`, `asimine.py`, `formatting.py + aucoindufruit.py`, `gammvert.py`, `leaderplant.py`, `lamaisondubananier.py`, `plantearomatique.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `verifier_couleurs.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `croux.py`, `jardinerie.py`, `planfor.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `foudebassin.py`, `jardinnelumbo.py`, `ripaud.py`, `rosesandreeve.py`, `senteursduquercy.py`, `http.py`, `hippuris.py`, `lejardindepascal.py`, `lejardindepascal.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredesfruitiers.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `pepinieres_huchet.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07855855855855856 - nodes in this community are weakly interconnected._