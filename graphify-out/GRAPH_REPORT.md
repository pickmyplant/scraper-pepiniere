# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 140 files · ~149,203 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2412 nodes · 6655 edges · 143 communities (114 shown, 29 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `475ef49`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- arborescence.py + lejardindesgazelles.py
- lots.py + corriger_offres.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- test_couleurs.py
- matching.py
- actualiser_mac.yml
- bakker.py + willemse.py
- http.py + test_refus_temporaire.py
- jardintropic.py
- lagreentouch.py
- asimine.py + gaujard.py
- corriger_offres.py
- DEMARRAGE.md + matching.py
- aucoindufruit.py + jardindupicvert.py
- import_releve.js
- test_lagreentouch.py
- plantandstories.py
- bdd.py + extraire_lot.py
- test_plantandstories.py
- pepinierejardinforet.py
- baisses.py + formatting.py
- promessedefleurs.py
- aatreeshop.py
- pepiniereauguste.py
- test_arborescence.py
- botanic.py
- clorofila.py
- naudet.py
- SKILL.md + DEMARRAGE.md
- lapepinieredufruitier.py
- pepinieredelajarine.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- alsagarden.py
- arboriverse.py + lesjardinssereins.py
- lejardindepascal.py
- pepinieresrouxel.py
- COORDINATION.md
- run.py + export.py
- planfor.py
- DEMARRAGE.md + etape.yml
- test_chutes.py
- asimine.py
- attitudejardin.py
- gammvert.py
- heijnen.py
- chutes.py + run.py
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- georgesdelbard.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- plantearomatique.py
- plantesshopping.py
- test_attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- plantesavenue.py
- rosesandreeve.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_plantesavenue.py
- aromaticulture.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- zfarm.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jabouin.py
- lejardindeau.py
- lesjardinsdhautiere.py
- chutes.py + test_chutes.py
- actualiser.yml
- construire-map.py
- test_filet_melanges.py + run.py
- test_jardintropic.py
- test_porte_greffe.py
- foudebassin.py
- jardinnelumbo.py
- meillandrichardier.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- chutes.py + test_chutes.py
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_latin_approche.py
- test_naudet.py
- test_rangements.py
- test_rangements.py
- hippuris.py
- mapepiniere.py
- rayondeserre.py
- truffaut.py + http.py
- couleurs.py + verifier_couleurs.py
- test_lapepinieredufruitier.py
- test_pepiniereauguste.py + pepiniereauguste.py
- COULEURS.md
- actualiser.yml
- README.md
- test_noms_entiers.py
- test_porte_greffe_seul.py
- pepinieredelarz.py
- actualiser.yml
- test_autre_genre.py
- test_chutes.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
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
8. `Plante` - 77 edges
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

## Communities (143 total, 29 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (28): _format(), _port(), _port(), contenant_pv(), forme_pv(), _port(), _texte(), _format() (+20 more)

### Community 1 - "arborescence.py + lejardindesgazelles.py"
Cohesion: 0.05
Nodes (18): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte() (+10 more)

### Community 2 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (10): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), lignes_arrivee(), plantes_relevees() (+2 more)

### Community 3 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 6 - "matching.py"
Cohesion: 0.08
Nodes (21): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+13 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "bakker.py + willemse.py"
Cohesion: 0.08
Nodes (11): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), quantite_de(), type_produit_de() (+3 more)

### Community 9 - "http.py + test_refus_temporaire.py"
Cohesion: 0.10
Nodes (16): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes() (+8 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 11 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 12 - "asimine.py + gaujard.py"
Cohesion: 0.08
Nodes (17): _format(), _format(), _hauteur(), _format(), _contenant(), lire_fiche(), _prix(), _texte() (+9 more)

### Community 13 - "corriger_offres.py"
Cohesion: 0.15
Nodes (5): Analyse, cle(), corriger_releve(), norm(), k()

### Community 14 - "DEMARRAGE.md + matching.py"
Cohesion: 0.10
Nodes (20): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes) (+12 more)

### Community 15 - "aucoindufruit.py + jardindupicvert.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte(), Adaptateur, _slug(), _texte()

### Community 16 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 17 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 18 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 19 - "bdd.py + extraire_lot.py"
Cohesion: 0.14
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), lire(), ecrire_especes() (+4 more)

### Community 20 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 21 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 22 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 23 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 24 - "aatreeshop.py"
Cohesion: 0.13
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 25 - "pepiniereauguste.py"
Cohesion: 0.15
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 26 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 27 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _attribut(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 28 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 29 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 30 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.11
Nodes (17): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+9 more)

### Community 31 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 32 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 33 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 34 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 35 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 36 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.18
Nodes (7): Adaptateur, _texte(), Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 37 - "lejardindepascal.py"
Cohesion: 0.15
Nodes (7): Adaptateur, forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 38 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 39 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 40 - "run.py + export.py"
Cohesion: 0.16
Nodes (7): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 41 - "planfor.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 42 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 43 - "test_chutes.py"
Cohesion: 0.18
Nodes (3): offre(), Relevé, releve()

### Community 44 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 45 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 46 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 47 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 48 - "chutes.py + run.py"
Cohesion: 0.16
Nodes (5): acceptee_depuis(), compter(), est_offre(), precedents(), garde_chute()

### Community 49 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 50 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 51 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 52 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 53 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 54 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 55 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 56 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 58 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 59 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 60 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 61 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 62 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 63 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 64 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 65 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 66 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 67 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 69 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 70 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 71 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 72 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 73 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 74 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 75 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 77 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 79 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 80 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 82 - "chutes.py + test_chutes.py"
Cohesion: 0.21
Nodes (4): Chute, juger(), VraisReleves, lire()

### Community 83 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 85 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 86 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 87 - "test_porte_greffe.py"
Cohesion: 0.24
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 88 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 89 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 90 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 91 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 93 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 94 - "chutes.py + test_chutes.py"
Cohesion: 0.25
Nodes (4): ecartees_expres(), page(), voulue(), Voulues

### Community 95 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 96 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 97 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 98 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 100 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 104 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 110 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 114 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 115 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 116 - "test_pepiniereauguste.py + pepiniereauguste.py"
Cohesion: 0.32
Nodes (4): facturation(), _formes(), test_facturation(), test_porte_greffe_quand_il_distingue()

### Community 117 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 118 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 119 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 122 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 123 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 126 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.33
Nodes (3): _format(), _hauteur(), test_scion_fort_et_preforme()

### Community 127 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 128 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 129 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 132 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 133 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 134 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 135 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 136 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 137 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 762 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py`, `arborescence.py + lejardindesgazelles.py`, `lots.py + corriger_offres.py`, `bakker.py + willemse.py`, `jardintropic.py`, `lagreentouch.py`, `aucoindufruit.py + jardindupicvert.py`, `plantandstories.py`, `pepinierejardinforet.py`, `promessedefleurs.py`, `aatreeshop.py`, `pepiniereauguste.py`, `botanic.py`, `clorofila.py`, `naudet.py`, `SKILL.md + DEMARRAGE.md`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `lejardindepascal.py`, `pepinieresrouxel.py`, `planfor.py`, `test_chutes.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `test_tronc_age.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `foudebassin.py`, `jardinnelumbo.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `rayondeserre.py`, `truffaut.py + http.py`, `test_porte_greffe_seul.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.176) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06050372871816519 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `arborescence.py + lejardindesgazelles.py`, `bakker.py + willemse.py`, `http.py + test_refus_temporaire.py`, `jardintropic.py`, `lagreentouch.py`, `aucoindufruit.py + jardindupicvert.py`, `plantandstories.py`, `pepinierejardinforet.py`, `promessedefleurs.py`, `aatreeshop.py`, `pepiniereauguste.py`, `botanic.py`, `clorofila.py`, `naudet.py`, `SKILL.md + DEMARRAGE.md`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `arboriverse.py + lesjardinssereins.py`, `lejardindepascal.py`, `pepinieresrouxel.py`, `planfor.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `verifier_couleurs.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `jardinnelumbo.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `rayondeserre.py`, `truffaut.py + http.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `arborescence.py + lejardindesgazelles.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053109713487071976 - nodes in this community are weakly interconnected._