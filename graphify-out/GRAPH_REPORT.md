# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 174 files · ~173,671 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2686 nodes · 7245 edges · 168 communities (126 shown, 42 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3f43bdc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- verifier_couleurs.py + couleurs.py
- corriger_offres.py
- test_pepinieredelajarine.py + test_doublons_prix_a.py
- etape.yml
- foudebassin.py + rayondeserre.py
- test_doublons_prix_b.py
- lots.py + test_jardintropic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- actualiser_mac.yml
- jardintropic.py
- plantesshopping.py + promofleur.py
- vegetaleo.py + hippuris.py
- promessedefleurs.py + test_type_quantite.py
- lagreentouch.py
- asimine.py + naudet.py
- test_couleurs.py
- import_releve.js
- pepinierejardinforet.py
- test_planfor.py + test_recherches.py
- formatting.py + doublons-prix-dp-b.md
- corriger_offres.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- plantandstories.py
- botanic.py
- zfarm.py + foudebassin.py
- bdd.py + test_synonymes.py
- aatreeshop.py
- pepinieredelajarine.py
- test_plantandstories.py
- arborescence.py
- clorofila.py
- heijnen.py
- lejardindesgazelles.py + naudet.py
- planfor.py
- alsagarden.py
- pepinieresrouxel.py
- doublons_prix.py + run.py
- test_refus_temporaire.py + test_etapes.py
- run.py + chutes.py
- test_formes_deux_prix.py
- aucoindufruit.py
- lejardindepascal.py + formatting.py
- pepinieres_huchet.py + test_huchet.py
- attitudejardin.py
- gaujard.py
- bilan_run.py + remplacement.py
- jardindupicvert.py
- plantearomatique.py
- test_promessedefleurs.py
- test_rangements.py
- jardinecologique.py
- lafermedemargaux.py
- rosesandreeve.py
- gammvert.py
- serreodelices.py
- baisses.py + DEMARRAGE.md
- matching.py
- matching.py
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- lamaisondubananier.py
- meillandrichardier.py
- santonine.py
- verdiagarden.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- aquastore.py
- georgesdelbard.py
- jabouin.py
- plantesavenue.py
- extraire_lot.py + DEMARRAGE.md
- test_arborescence.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- bakker.py
- fermedesaintemarthe.py
- jardinnelumbo.py
- test_chutes.py + chutes.py
- DEMARRAGE.md + matching.py
- actualiser.yml
- test_autre_espece.py
- test_doublons_prix.py
- test_est_ecarte.py
- jardinerie.py
- leaderplant.py
- lejardindeau.py
- lesjardinsdhautiere.py
- test_recherches.py + recherches.py
- ripaud.py
- COORDINATION.md
- chutes.py + test_chutes.py
- matching.py
- actualiser.yml
- construire-map.py
- test_filet_melanges.py + run.py
- test_jardintropic.py
- test_rangements.py
- chateldesvivaces.py
- croux.py
- doublons-prix-a.md + lejardindepascal.py
- mapepiniere.py
- rouepepinieres.py
- willemse.py
- chutes.py + test_chutes.py
- DEMARRAGE.md + lot.sh
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- test_lapepinieredufruitier.py
- aromatiques.py
- pepinieredesfruitiers.py
- senteursduquercy.py
- http.py
- actualiser.yml
- actualiser.yml
- test_arborescence.py
- test_latin_approche.py
- test_naudet.py
- naudet.py
- SKILL.md
- actualiser.yml
- test_attitudejardin.py
- COORDINATION.md
- COULEURS.md
- etape.yml + actualiser.sh
- README.md
- test_deux_fiches.py
- test_doublons_prix.py
- test_nom_tronque.py
- test_noms_entiers.py
- test_recherches.py
- recherches.py
- DEMARRAGE.md
- test_autre_genre.py
- test_noms_mal_ranges.py
- DEMARRAGE.md + publier_releves.sh
- matching.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_nom_autre_fiche.py
- test_porte_greffe.py
- test_porte_greffe_seul.py
- actualiser.yml
- actualiser.yml
- test_zfarm.py
- naudet.py
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- CLAUDE.md
- recherches.py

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
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py

## Import Cycles
- None detected.

## Communities (168 total, 42 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.08
Nodes (18): _format(), _format(), _port(), _texte(), _port(), _contenant(), _format(), _port() (+10 more)

### Community 1 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 2 - "corriger_offres.py"
Cohesion: 0.09
Nodes (7): lignes_arrivee(), lire(), plantes_relevees(), lire(), main(), plante(), Pommier

### Community 3 - "test_pepinieredelajarine.py + test_doublons_prix_a.py"
Cohesion: 0.10
Nodes (13): Plante, Aatreeshop, deux_prix(), page(), Pascal, pascal(), VraiesPages, CitronPasLime (+5 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "foudebassin.py + rayondeserre.py"
Cohesion: 0.08
Nodes (12): Adaptateur, _texte(), Adaptateur, _texte(), Adaptateur, _lire(), _texte(), Adaptateur (+4 more)

### Community 6 - "test_doublons_prix_b.py"
Cohesion: 0.11
Nodes (11): adaptateur(), get(), Colonnes, fiche(), fichier(), JardinTropic, Libelles, Pages (+3 more)

### Community 7 - "lots.py + test_jardintropic.py"
Cohesion: 0.08
Nodes (11): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve() (+3 more)

### Community 8 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 9 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.09
Nodes (12): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+4 more)

### Community 11 - "plantesshopping.py + promofleur.py"
Cohesion: 0.09
Nodes (9): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _texte(), Adaptateur, _port() (+1 more)

### Community 12 - "vegetaleo.py + hippuris.py"
Cohesion: 0.09
Nodes (11): Adaptateur, nom_corrige(), _texte(), Adaptateur, _prix(), _texte(), Adaptateur, _latin() (+3 more)

### Community 13 - "promessedefleurs.py + test_type_quantite.py"
Cohesion: 0.09
Nodes (12): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc() (+4 more)

### Community 14 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 15 - "asimine.py + naudet.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _format(), _hauteur(), _prix(), _texte(), _contenant_page(), _format_naudet(), _txt()

### Community 16 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 17 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 18 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 19 - "test_planfor.py + test_recherches.py"
Cohesion: 0.14
Nodes (8): Variete, Especes, Formats, Groupes, lignes(), releve(), Varietes, plante()

### Community 20 - "formatting.py + doublons-prix-dp-b.md"
Cohesion: 0.10
Nodes (16): age_de(), circonference_de(), frais_port(), _frais_port(), _segments(), État, Choix faits, Circonférence et âge (+8 more)

### Community 21 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 22 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 23 - "lapepinieredufruitier.py"
Cohesion: 0.13
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 24 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 25 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 26 - "zfarm.py + foudebassin.py"
Cohesion: 0.14
Nodes (11): _format(), _hauteur(), _en_tete(), Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre() (+3 more)

### Community 27 - "bdd.py + test_synonymes.py"
Cohesion: 0.13
Nodes (10): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+2 more)

### Community 28 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 29 - "pepinieredelajarine.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _apres_nom(), _format(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 30 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 31 - "arborescence.py"
Cohesion: 0.13
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 32 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 33 - "heijnen.py"
Cohesion: 0.15
Nodes (9): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+1 more)

### Community 34 - "lejardindesgazelles.py + naudet.py"
Cohesion: 0.15
Nodes (7): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte(), _lot_naudet(), lot()

### Community 35 - "planfor.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile()

### Community 36 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 37 - "pepinieresrouxel.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 38 - "doublons_prix.py + run.py"
Cohesion: 0.12
Nodes (11): acceptee_depuis(), _cle(), garder_moins_chere(), _nombre(), raison(), erreurs_texte(), garde_chute(), journal() (+3 more)

### Community 39 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 40 - "run.py + chutes.py"
Cohesion: 0.12
Nodes (4): precedents(), _adaptateurs(), ecrire_fiche_releve(), ImportReleve

### Community 41 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 42 - "aucoindufruit.py"
Cohesion: 0.18
Nodes (6): Adaptateur, _charge_next(), hauteur_taille(), latin_corrige(), _objet(), _texte()

### Community 43 - "lejardindepascal.py + formatting.py"
Cohesion: 0.17
Nodes (6): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte(), noter_references()

### Community 44 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.18
Nodes (6): Adaptateur, _nombre(), note_format_sans_contenant(), _texte(), test_autre_format(), test_bonsai_plateau()

### Community 45 - "attitudejardin.py"
Cohesion: 0.18
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 46 - "gaujard.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 47 - "bilan_run.py + remplacement.py"
Cohesion: 0.16
Nodes (8): _skus(), ecrire(), fusionner(), resumer(), main(), plages(), valeurs(), verdict()

### Community 48 - "jardindupicvert.py"
Cohesion: 0.16
Nodes (5): Adaptateur, contenant_pv(), forme_pv(), _slug(), _texte()

### Community 49 - "plantearomatique.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 50 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 52 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 54 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 55 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 56 - "serreodelices.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 57 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 58 - "matching.py"
Cohesion: 0.18
Nodes (8): _apres(), est_ecarte(), hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle(), _tokens()

### Community 59 - "matching.py"
Cohesion: 0.19
Nodes (9): autre_genre(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), nom_d_une_autre_fiche(), noms_bdd() (+1 more)

### Community 60 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 61 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 62 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 63 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 64 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 65 - "meillandrichardier.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 66 - "santonine.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 67 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 68 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 70 - "aquastore.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 71 - "georgesdelbard.py"
Cohesion: 0.21
Nodes (4): Adaptateur, lire_fiche(), _port(), _texte()

### Community 72 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 73 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 74 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (7): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), ecrire_especes(), main(), num()

### Community 75 - "test_arborescence.py"
Cohesion: 0.26
Nodes (3): Formats, page(), releve()

### Community 76 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 77 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 79 - "bakker.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _format(), groupe_de_varietes(), _texte()

### Community 80 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 81 - "jardinnelumbo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "test_chutes.py + chutes.py"
Cohesion: 0.23
Nodes (3): compter(), est_offre(), Regle

### Community 83 - "DEMARRAGE.md + matching.py"
Cohesion: 0.24
Nodes (9): cultivar_cite(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets (+1 more)

### Community 84 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 85 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 86 - "test_doublons_prix.py"
Cohesion: 0.35
Nodes (3): gardes(), offre(), Regle

### Community 88 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 89 - "leaderplant.py"
Cohesion: 0.26
Nodes (3): Adaptateur, ligne(), _texte()

### Community 90 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 92 - "test_recherches.py + recherches.py"
Cohesion: 0.27
Nodes (3): Varietes, Base, Choix

### Community 93 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 94 - "COORDINATION.md"
Cohesion: 0.17
Nodes (12): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+4 more)

### Community 95 - "chutes.py + test_chutes.py"
Cohesion: 0.21
Nodes (4): Chute, juger(), VraisReleves, lire()

### Community 96 - "matching.py"
Cohesion: 0.20
Nodes (6): _autre_espece_latin(), _distance(), _espece_d_une_autre_fiche(), especes_bdd(), latin_approche(), noms_latins()

### Community 97 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 99 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 100 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 102 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 104 - "doublons-prix-a.md + lejardindepascal.py"
Cohesion: 0.18
Nodes (8): forme_jdp(), hauteur_forme(), Causes, En bref, Les deux colonnes : où en est-on, Libellés identiques trouvés sur les 17 pages lues (à trancher), Tests, Un même produit à deux prix : lot dp-a (24/12/2026)

### Community 106 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 107 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 108 - "chutes.py + test_chutes.py"
Cohesion: 0.25
Nodes (4): ecartees_expres(), page(), voulue(), Voulues

### Community 109 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 110 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 111 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 112 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 113 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 114 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 119 - "actualiser.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, name, on, schedule, permissions, actions, contents (+1 more)

### Community 120 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 125 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 126 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 127 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 128 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 129 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 130 - "etape.yml + actualiser.sh"
Cohesion: 0.32
Nodes (6): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 131 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 138 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 141 - "DEMARRAGE.md + publier_releves.sh"
Cohesion: 0.47
Nodes (4): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script

### Community 142 - "matching.py"
Cohesion: 0.33
Nodes (3): autre_espece(), nom_tronque(), varietes_par_genre()

### Community 143 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 144 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 145 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 146 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 147 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 151 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 152 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 155 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 861 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `foudebassin.py + rayondeserre.py` to `formatting.py`, `corriger_offres.py`, `test_pepinieredelajarine.py + test_doublons_prix_a.py`, `lots.py + test_jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `plantesshopping.py + promofleur.py`, `vegetaleo.py + hippuris.py`, `promessedefleurs.py + test_type_quantite.py`, `lagreentouch.py`, `asimine.py + naudet.py`, `pepinierejardinforet.py`, `formatting.py + doublons-prix-dp-b.md`, `test_porte_greffe_seul.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `naudet.py`, `zfarm.py + foudebassin.py`, `aatreeshop.py`, `pepinieredelajarine.py`, `arborescence.py`, `clorofila.py`, `heijnen.py`, `lejardindesgazelles.py + naudet.py`, `planfor.py`, `alsagarden.py`, `pepinieresrouxel.py`, `run.py + chutes.py`, `aucoindufruit.py`, `lejardindepascal.py + formatting.py`, `pepinieres_huchet.py + test_huchet.py`, `attitudejardin.py`, `gaujard.py`, `jardindupicvert.py`, `plantearomatique.py`, `jardinecologique.py`, `lafermedemargaux.py`, `rosesandreeve.py`, `gammvert.py`, `serreodelices.py`, `test_tronc_age.py`, `lamaisondubananier.py`, `meillandrichardier.py`, `santonine.py`, `verdiagarden.py`, `aquastore.py`, `georgesdelbard.py`, `jabouin.py`, `plantesavenue.py`, `test_chutes.py`, `aromaticulture.py`, `bakker.py`, `fermedesaintemarthe.py`, `jardinnelumbo.py`, `jardinerie.py`, `leaderplant.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `ripaud.py`, `test_filet_melanges.py + run.py`, `chateldesvivaces.py`, `croux.py`, `mapepiniere.py`, `rouepepinieres.py`, `willemse.py`, `aromatiques.py`, `pepinieredesfruitiers.py`, `senteursduquercy.py`, `naudet.py`, `SKILL.md`?**
  _High betweenness centrality (0.137) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07673637042569081 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `actualiser_mac.yml`, `etape.yml + actualiser.sh`, `DEMARRAGE.md + publier_releves.sh`, `actualiser.yml`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `verifier_couleurs.py + couleurs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06168831168831169 - nodes in this community are weakly interconnected._