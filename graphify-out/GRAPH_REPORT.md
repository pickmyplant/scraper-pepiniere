# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 166 files · ~169,125 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2573 nodes · 6988 edges · 157 communities (122 shown, 35 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 436 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2eae3a4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- heijnen.py + planfor.py
- bilan_run.py
- matching.py + recherches.py
- formatting.py
- test_planfor.py + test_pepinieredelajarine.py
- lejardindepascal.py + test_formes_deux_prix.py
- botanic.py + COORDINATION.md
- etape.yml
- jardinerie.py + lejardindesgazelles.py
- pepiniereauguste.py + test_pepiniereauguste.py
- actualiser_mac.yml
- asimine.py + arborescence.py
- jardintropic.py
- lagreentouch.py
- bdd.py + extraire_lot.py
- test_couleurs.py
- bakker.py + test_type_quantite.py
- lots.py + corriger_offres.py
- corriger_offres.py
- import_releve.js
- pepinierejardinforet.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- plantandstories.py
- baisses.py + formatting.py
- test_refus_temporaire.py + http.py
- promessedefleurs.py
- aatreeshop.py
- naudet.py + formatting.py
- pepinieredelajarine.py
- test_plantandstories.py
- chateldesvivaces.py + arboriverse.py
- test_arborescence.py
- alsagarden.py
- clorofila.py
- pepinieresrouxel.py
- jardinnelumbo.py + lesjardinssereins.py
- arboriverse.py + http.py
- gammvert.py
- pepinieres_huchet.py + lejardindesgazelles.py
- run.py + export.py
- attitudejardin.py
- gaujard.py
- georgesdelbard.py
- jardindupicvert.py
- zfarm.py
- test_doublons_prix_b.py
- test_promessedefleurs.py
- test_rangements.py
- aucoindufruit.py
- jardinecologique.py
- lafermedemargaux.py
- rosesandreeve.py
- fermedesaintemarthe.py
- leaderplant.py
- plantesavenue.py
- serreodelices.py
- verdiagarden.py
- notions.py
- test_doublons_prix_b.py
- test_tronc_age.py
- test_willemse_bakker.py
- lamaisondubananier.py
- meillandrichardier.py
- plantearomatique.py
- santonine.py
- vegetaleo.py
- test_attitudejardin.py
- aquastore.py
- aromatiques.py
- jabouin.py
- lejardindeau.py
- willemse.py
- chutes.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- foudebassin.py
- pentyfruits.py
- promofleur.py
- rouepepinieres.py
- actualiser.yml
- verifier_couleurs.py
- test_est_ecarte.py
- lesjardinsdhautiere.py
- ripaud.py
- senteursduquercy.py
- chutes.py + test_chutes.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_filet_melanges.py + run.py
- test_doublons_prix_a.py
- test_jardintropic.py
- croux.py
- hippuris.py
- plantesshopping.py + formatting.py
- rayondeserre.py
- chutes.py + test_chutes.py
- DEMARRAGE.md + lot.sh
- etape.yml
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- mapepiniere.py
- actualiser.yml
- test_etapes.py
- test_naudet.py
- test_rangements.py
- arborescence.py
- pepinieredelarz.py
- pepinieredesfruitiers.py
- truffaut.py + http.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_autre_espece.py
- test_lapepinieredufruitier.py
- COULEURS.md
- etape.yml + actualiser.sh
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- DEMARRAGE.md
- actualiser.yml
- test_autre_genre.py
- test_chutes.py
- test_doublons_prix_b.py
- test_noms_mal_ranges.py
- test_huchet.py + pepinieres_huchet.py
- DEMARRAGE.md + publier_releves.sh
- doublons-prix-dp-b.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- verifier_couleurs.py
- test_import_releve.py
- test_porte_greffe.py
- test_porte_greffe_seul.py
- actualiser.yml
- actualiser.yml
- etape.yml
- actualiser.yml
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `Plante` - 91 edges
8. `repartis()` - 89 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Causes` --references--> `hauteur_forme()`  [INFERRED]
  docs/doublons-prix-a.md → adapters/lejardindepascal.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `Circonférence et âge` --references--> `circonference_de()`  [INFERRED]
  docs/doublons-prix-dp-b.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `Circonférence et âge` --references--> `age_de()`  [INFERRED]
  docs/doublons-prix-dp-b.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (157 total, 35 thin omitted)

### Community 0 - "heijnen.py + planfor.py"
Cohesion: 0.05
Nodes (21): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+13 more)

### Community 1 - "bilan_run.py"
Cohesion: 0.07
Nodes (9): ecrire(), fusionner(), resumer(), main(), plages(), valeurs(), verdict(), Margaux (+1 more)

### Community 2 - "matching.py + recherches.py"
Cohesion: 0.06
Nodes (33): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+25 more)

### Community 3 - "formatting.py"
Cohesion: 0.09
Nodes (14): _prix(), _texte(), _lire(), _texte(), _texte(), _texte(), _port(), _texte() (+6 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.08
Nodes (16): Plante, Variete, HorsPlante, CitronPasLime, BonnePlante, Formats, ligne(), releve() (+8 more)

### Community 5 - "lejardindepascal.py + test_formes_deux_prix.py"
Cohesion: 0.07
Nodes (29): Adaptateur, forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros(), _texte(), Causes (+21 more)

### Community 6 - "botanic.py + COORDINATION.md"
Cohesion: 0.06
Nodes (25): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte(), Archive (+17 more)

### Community 7 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 8 - "jardinerie.py + lejardindesgazelles.py"
Cohesion: 0.08
Nodes (9): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _slug(), _texte(), Adaptateur (+1 more)

### Community 9 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 10 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 11 - "asimine.py + arborescence.py"
Cohesion: 0.08
Nodes (9): Adaptateur, _deplier(), FicheIllisible, page_entiere(), Adaptateur, _format(), _hauteur(), _prix() (+1 more)

### Community 12 - "jardintropic.py"
Cohesion: 0.09
Nodes (12): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+4 more)

### Community 13 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 14 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (16): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+8 more)

### Community 15 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 16 - "bakker.py + test_type_quantite.py"
Cohesion: 0.10
Nodes (12): Adaptateur, _format(), groupe_de_varietes(), _texte(), quantite_de(), type_produit_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port) (+4 more)

### Community 17 - "lots.py + corriger_offres.py"
Cohesion: 0.12
Nodes (10): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+2 more)

### Community 18 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 19 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 20 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 21 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 22 - "lapepinieredufruitier.py"
Cohesion: 0.13
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 23 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 24 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 25 - "test_refus_temporaire.py + http.py"
Cohesion: 0.14
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 26 - "promessedefleurs.py"
Cohesion: 0.12
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 27 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 28 - "naudet.py + formatting.py"
Cohesion: 0.15
Nodes (7): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt(), repartis()

### Community 29 - "pepinieredelajarine.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _apres_nom(), _format(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 30 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 31 - "chateldesvivaces.py + arboriverse.py"
Cohesion: 0.15
Nodes (8): _format(), Adaptateur, _port(), _prix(), _texte(), _format(), forme(), hauteur()

### Community 32 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 33 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 34 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 35 - "pepinieresrouxel.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 36 - "jardinnelumbo.py + lesjardinssereins.py"
Cohesion: 0.16
Nodes (6): Adaptateur, Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 37 - "arboriverse.py + http.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _texte(), ClientPoli, pause_refus()

### Community 38 - "gammvert.py"
Cohesion: 0.18
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 39 - "pepinieres_huchet.py + lejardindesgazelles.py"
Cohesion: 0.17
Nodes (6): _fmt_contenant(), _hauteur(), Adaptateur, _nombre(), _texte(), lot()

### Community 40 - "run.py + export.py"
Cohesion: 0.16
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal(), main(), nature_erreur()

### Community 41 - "attitudejardin.py"
Cohesion: 0.18
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 42 - "gaujard.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 43 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 44 - "jardindupicvert.py"
Cohesion: 0.16
Nodes (5): Adaptateur, contenant_pv(), forme_pv(), _slug(), _texte()

### Community 45 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 46 - "test_doublons_prix_b.py"
Cohesion: 0.27
Nodes (5): fiche(), fichier(), Pages, plante(), releve()

### Community 47 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 49 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 50 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 51 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 52 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 53 - "fermedesaintemarthe.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 54 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 55 - "plantesavenue.py"
Cohesion: 0.21
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 56 - "serreodelices.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 57 - "verdiagarden.py"
Cohesion: 0.25
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 58 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 59 - "test_doublons_prix_b.py"
Cohesion: 0.16
Nodes (5): adaptateur(), get(), Colonnes, Libelles, Reponse

### Community 60 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 61 - "test_willemse_bakker.py"
Cohesion: 0.22
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 62 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 63 - "meillandrichardier.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 64 - "plantearomatique.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 65 - "santonine.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 66 - "vegetaleo.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 67 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 68 - "aquastore.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 69 - "aromatiques.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _format(), _texte()

### Community 70 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 71 - "lejardindeau.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 72 - "willemse.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _format(), groupe_de_varietes(), _texte()

### Community 73 - "chutes.py"
Cohesion: 0.18
Nodes (4): acceptee_depuis(), compter(), est_offre(), precedents()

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

### Community 79 - "foudebassin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _format(), _texte()

### Community 80 - "pentyfruits.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 82 - "rouepepinieres.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _prix(), _texte()

### Community 83 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 84 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 87 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 89 - "chutes.py + test_chutes.py"
Cohesion: 0.21
Nodes (4): Chute, juger(), VraisReleves, lire()

### Community 90 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 91 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 93 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 94 - "test_doublons_prix_a.py"
Cohesion: 0.29
Nodes (5): Aatreeshop, deux_prix(), page(), Pascal, pascal()

### Community 95 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 97 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 98 - "plantesshopping.py + formatting.py"
Cohesion: 0.25
Nodes (5): _latin(), _port(), _prix(), _texte(), taille_contenant()

### Community 100 - "chutes.py + test_chutes.py"
Cohesion: 0.25
Nodes (4): ecartees_expres(), page(), voulue(), Voulues

### Community 101 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 102 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 103 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 104 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 105 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 106 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 108 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 109 - "test_etapes.py"
Cohesion: 0.33
Nodes (6): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie()

### Community 112 - "arborescence.py"
Cohesion: 0.31
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 113 - "pepinieredelarz.py"
Cohesion: 0.33
Nodes (3): Adaptateur, _prix(), _texte()

### Community 116 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 117 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 119 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 120 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 121 - "etape.yml + actualiser.sh"
Cohesion: 0.32
Nodes (6): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 122 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 125 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 126 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 131 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 132 - "DEMARRAGE.md + publier_releves.sh"
Cohesion: 0.47
Nodes (4): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script

### Community 133 - "doublons-prix-dp-b.md"
Cohesion: 0.33
Nodes (5): Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 134 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 135 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 136 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 137 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 138 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 143 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 144 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 145 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

### Community 146 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 822 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `jardinnelumbo.py + lesjardinssereins.py` to `heijnen.py + planfor.py`, `bilan_run.py`, `formatting.py`, `lejardindepascal.py + test_formes_deux_prix.py`, `botanic.py + COORDINATION.md`, `jardinerie.py + lejardindesgazelles.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `asimine.py + arborescence.py`, `jardintropic.py`, `lagreentouch.py`, `bakker.py + test_type_quantite.py`, `pepinierejardinforet.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `promessedefleurs.py`, `aatreeshop.py`, `naudet.py + formatting.py`, `pepinieredelajarine.py`, `chateldesvivaces.py + arboriverse.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `arboriverse.py + http.py`, `gammvert.py`, `pepinieres_huchet.py + lejardindesgazelles.py`, `attitudejardin.py`, `gaujard.py`, `georgesdelbard.py`, `jardindupicvert.py`, `zfarm.py`, `aucoindufruit.py`, `jardinecologique.py`, `lafermedemargaux.py`, `rosesandreeve.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `plantesavenue.py`, `serreodelices.py`, `verdiagarden.py`, `test_tronc_age.py`, `lamaisondubananier.py`, `meillandrichardier.py`, `plantearomatique.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `jabouin.py`, `lejardindeau.py`, `willemse.py`, `test_chutes.py`, `aromaticulture.py`, `foudebassin.py`, `pentyfruits.py`, `promofleur.py`, `rouepepinieres.py`, `lesjardinsdhautiere.py`, `ripaud.py`, `senteursduquercy.py`, `test_filet_melanges.py + run.py`, `croux.py`, `hippuris.py`, `plantesshopping.py + formatting.py`, `rayondeserre.py`, `mapepiniere.py`, `arborescence.py`, `pepinieredelarz.py`, `pepinieredesfruitiers.py`, `truffaut.py + http.py`, `SKILL.md`, `test_porte_greffe_seul.py`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `heijnen.py + planfor.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05110809588421529 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser_mac.yml`, `etape.yml + actualiser.sh`, `actualiser.yml`, `DEMARRAGE.md + publier_releves.sh`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `bilan_run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06682692307692308 - nodes in this community are weakly interconnected._