# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 139 files · ~148,868 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2402 nodes · 6632 edges · 137 communities (99 shown, 38 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fe91550`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + decrire_varietes.py
- lots.py
- lejardindepascal.py + formatting.py
- asimine.py + pepinieresrouxel.py
- verifier_couleurs.py + couleurs.py
- corriger_offres.py + notions.py
- arborescence.py + lejardindesgazelles.py
- bdd.py + test_couleurs.py
- test_planfor.py + test_pepinieredelajarine.py
- chutes.py + test_chutes.py
- bakker.py + willemse.py
- jardintropic.py + pepinieredelajarine.py
- etape.yml
- lagreentouch.py + zfarm.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- http.py + test_refus_temporaire.py
- test_couleurs.py
- import_releve.js
- run.py
- test_lagreentouch.py
- attitudejardin.py + bakker.py
- lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- baisses.py + formatting.py
- test_plantandstories.py
- promessedefleurs.py
- test_arborescence.py
- clorofila.py
- plantandstories.py
- lejardindeau.py + rosesandreeve.py
- planfor.py + botanic.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- alsagarden.py
- naudet.py
- pepinieredelajarine.py
- arboriverse.py + jabouin.py
- SKILL.md + DEMARRAGE.md
- test_tronc_age.py + baisses.py
- test_promessedefleurs.py
- botanic.py
- DEMARRAGE.md + etape.yml
- jardintropic.py
- leaderplant.py
- meillandrichardier.py + http.py
- pepinieres_huchet.py + test_huchet.py
- actualiser.yml + bilan_run.py
- etape.yml
- test_willemse_bakker.py
- georgesdelbard.py
- heijnen.py
- lafermedemargaux.py
- lamaisondubananier.py
- plantearomatique.py
- aucoindufruit.py
- gammvert.py
- serreodelices.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardinecologique.py
- rosesandreeve.py
- santonine.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- attitudejardin.py
- gaujard.py
- jardindupicvert.py
- vegetaleo.py
- verdiagarden.py
- test_jardintropic.py
- croux.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- DEMARRAGE.md + lot.sh
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- foudebassin.py
- jardinnelumbo.py
- lejardindepascal.py
- mapepiniere.py
- planfor.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- test_latin_approche.py
- test_naudet.py
- test_rangements.py
- hippuris.py
- pepinieredesfruitiers.py
- zfarm.py
- actualiser.yml
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- lejardindeau.py
- pentyfruits.py
- plantesavenue.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_noms_entiers.py
- test_rangements.py
- asimine.py
- lapepinieredufruitier.py
- pepinieres_huchet.py + lesjardinsdhautiere.py
- pepinieredelarz.py
- actualiser.yml
- remplacement.py
- test_porte_greffe.py
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
- test_porte_greffe.py
- formatting.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 286 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 76 edges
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

## Communities (137 total, 38 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (20): _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte() (+12 more)

### Community 1 - "matching.py + decrire_varietes.py"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+29 more)

### Community 2 - "lots.py"
Cohesion: 0.08
Nodes (9): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), retirer_doublons_arrivee(), verdict() (+1 more)

### Community 3 - "lejardindepascal.py + formatting.py"
Cohesion: 0.07
Nodes (19): _format(), _texte(), _port(), contenant_pv(), forme_pv(), _texte(), forme_jdp(), hauteur_forme() (+11 more)

### Community 4 - "asimine.py + pepinieresrouxel.py"
Cohesion: 0.05
Nodes (12): Adaptateur, _prix(), _texte(), Adaptateur, _texte(), Adaptateur, _nom_site(), _texte() (+4 more)

### Community 5 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 6 - "corriger_offres.py + notions.py"
Cohesion: 0.07
Nodes (11): Analyse, cle(), norm(), k(), nom_du_groupe(), charger(), empreinte(), _formes() (+3 more)

### Community 7 - "arborescence.py + lejardindesgazelles.py"
Cohesion: 0.06
Nodes (15): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), Adaptateur (+7 more)

### Community 8 - "bdd.py + test_couleurs.py"
Cohesion: 0.07
Nodes (21): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+13 more)

### Community 9 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (15): Plante, Variete, AutreGenre, plante(), BonnePlante, Formats, ligne(), releve() (+7 more)

### Community 10 - "chutes.py + test_chutes.py"
Cohesion: 0.07
Nodes (13): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+5 more)

### Community 11 - "bakker.py + willemse.py"
Cohesion: 0.07
Nodes (13): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), type_produit_de(), hors_plante() (+5 more)

### Community 12 - "jardintropic.py + pepinieredelajarine.py"
Cohesion: 0.08
Nodes (13): _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt() (+5 more)

### Community 13 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 14 - "lagreentouch.py + zfarm.py"
Cohesion: 0.08
Nodes (19): lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte(), _contenant() (+11 more)

### Community 15 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 16 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 17 - "http.py + test_refus_temporaire.py"
Cohesion: 0.10
Nodes (16): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes() (+8 more)

### Community 18 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 19 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 20 - "run.py"
Cohesion: 0.10
Nodes (9): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal(), main(), nature_erreur() (+1 more)

### Community 21 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 22 - "attitudejardin.py + bakker.py"
Cohesion: 0.09
Nodes (11): _format(), _contenant(), _sans_supplement(), _texte(), _format(), _contenant(), _contenant(), _fmt_contenant() (+3 more)

### Community 23 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _hauteur(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 24 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 25 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 26 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (12): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), verifier() (+4 more)

### Community 27 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 28 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 29 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 30 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 31 - "plantandstories.py"
Cohesion: 0.12
Nodes (9): Adaptateur, _autre_fiche(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb() (+1 more)

### Community 32 - "lejardindeau.py + rosesandreeve.py"
Cohesion: 0.12
Nodes (8): _texte(), _jsonld(), _lire_format(), _produit_ld(), _texte(), option_grisee(), _donnees(), _produit()

### Community 33 - "planfor.py + botanic.py"
Cohesion: 0.13
Nodes (9): _attribut(), _contenant(), fournisseur(), _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte() (+1 more)

### Community 34 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 35 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 36 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 37 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 38 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 39 - "arboriverse.py + jabouin.py"
Cohesion: 0.20
Nodes (5): Adaptateur, Adaptateur, _variete(), Adaptateur, Offre

### Community 40 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.13
Nodes (16): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+8 more)

### Community 41 - "test_tronc_age.py + baisses.py"
Cohesion: 0.22
Nodes (5): suspectes(), Chaine, lignes(), offre(), ScriptImport

### Community 42 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 43 - "botanic.py"
Cohesion: 0.18
Nodes (4): Adaptateur, _hauteur(), _slug(), _texte()

### Community 44 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 45 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 46 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 47 - "meillandrichardier.py + http.py"
Cohesion: 0.21
Nodes (5): Adaptateur, contenant_mr(), _groupe(), _texte(), ClientPoli

### Community 48 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _nombre(), note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 49 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (12): env, BRANCHE, name, on, schedule, permissions, actions, contents (+4 more)

### Community 50 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 51 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 52 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _port(), _skus()

### Community 53 - "heijnen.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _hauteur(), _n(), _prop(), _slug()

### Community 54 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 55 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 57 - "aucoindufruit.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _objet()

### Community 58 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 59 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 60 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 61 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 63 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 64 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 65 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 66 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 67 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 68 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 70 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 71 - "attitudejardin.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _hauteur(), _prix()

### Community 74 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 75 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 76 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 79 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 80 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 81 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 82 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 83 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 84 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 86 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 89 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 92 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 100 - "zfarm.py"
Cohesion: 0.33
Nodes (3): Adaptateur, hauteur_de(), _prix_api()

### Community 101 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 102 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 103 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 106 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 108 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 109 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 110 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 111 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 118 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 119 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 122 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 123 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 124 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 125 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 126 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 127 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 758 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + jabouin.py` to `formatting.py`, `lots.py`, `lejardindepascal.py + formatting.py`, `asimine.py + pepinieresrouxel.py`, `arborescence.py + lejardindesgazelles.py`, `chutes.py + test_chutes.py`, `bakker.py + willemse.py`, `jardintropic.py + pepinieredelajarine.py`, `lagreentouch.py + zfarm.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `attitudejardin.py + bakker.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `baisses.py + formatting.py`, `promessedefleurs.py`, `clorofila.py`, `plantandstories.py`, `lejardindeau.py + rosesandreeve.py`, `planfor.py + botanic.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `naudet.py`, `pepinieredelajarine.py`, `SKILL.md + DEMARRAGE.md`, `test_tronc_age.py + baisses.py`, `botanic.py`, `jardintropic.py`, `leaderplant.py`, `meillandrichardier.py + http.py`, `pepinieres_huchet.py + test_huchet.py`, `georgesdelbard.py`, `heijnen.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `aucoindufruit.py`, `gammvert.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `rosesandreeve.py`, `santonine.py`, `aquastore.py`, `attitudejardin.py`, `gaujard.py`, `jardindupicvert.py`, `vegetaleo.py`, `verdiagarden.py`, `croux.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `zfarm.py`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieres_huchet.py + lesjardinsdhautiere.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.163) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07109106529209622 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `meillandrichardier.py + http.py` to `formatting.py`, `matching.py + decrire_varietes.py`, `lejardindepascal.py + formatting.py`, `asimine.py + pepinieresrouxel.py`, `verifier_couleurs.py + couleurs.py`, `arborescence.py + lejardindesgazelles.py`, `bakker.py + willemse.py`, `jardintropic.py + pepinieredelajarine.py`, `lagreentouch.py + zfarm.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `http.py + test_refus_temporaire.py`, `attitudejardin.py + bakker.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `promessedefleurs.py`, `clorofila.py`, `plantandstories.py`, `lejardindeau.py + rosesandreeve.py`, `planfor.py + botanic.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `naudet.py`, `pepinieredelajarine.py`, `arboriverse.py + jabouin.py`, `SKILL.md + DEMARRAGE.md`, `botanic.py`, `jardintropic.py`, `leaderplant.py`, `pepinieres_huchet.py + test_huchet.py`, `georgesdelbard.py`, `heijnen.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `aucoindufruit.py`, `gammvert.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `rosesandreeve.py`, `santonine.py`, `aquastore.py`, `attitudejardin.py`, `gaujard.py`, `jardindupicvert.py`, `vegetaleo.py`, `verdiagarden.py`, `croux.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `zfarm.py`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieres_huchet.py + lesjardinsdhautiere.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + decrire_varietes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.051587301587301584 - nodes in this community are weakly interconnected._