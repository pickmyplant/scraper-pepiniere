# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 170 files · ~172,113 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2642 nodes · 7151 edges · 151 communities (111 shown, 40 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 439 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `97b2de4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- aucoindufruit.py
- arborescence.py + gaujard.py
- formatting.py + meillandrichardier.py
- lots.py
- corriger_offres.py + notions.py
- verifier_couleurs.py + couleurs.py
- arborescence.py + lejardindesgazelles.py
- test_planfor.py + test_pepinieredelajarine.py
- test_chutes.py + chutes.py
- pentyfruits.py + truffaut.py
- bdd.py + test_synonymes.py
- etape.yml
- test_doublons_prix_b.py
- actualiser_mac.yml
- test_recherches.py + planfor.py
- test_refus_temporaire.py + test_etapes.py
- lagreentouch.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_couleurs.py
- run.py + chutes.py
- test_doublons_prix_a.py + doublons_prix.py
- jardintropic.py
- matching.py
- import_releve.js
- test_lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- test_plantandstories.py
- mapepiniere.py + arboriverse.py
- botanic.py
- lejardindepascal.py + doublons-prix-a.md
- truffaut.py + meillandrichardier.py
- promessedefleurs.py
- lejardindeau.py + http.py
- test_arborescence.py
- alsagarden.py
- clorofila.py
- test_doublons_prix.py
- lapepinieredufruitier.py
- plantandstories.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- pepinieredelajarine.py
- COORDINATION.md
- DEMARRAGE.md + etape.yml
- decrire_varietes.py + resume.py
- test_rangements.py
- naudet.py
- doublons-prix-dp-b.md + formatting.py
- asimine.py
- gammvert.py
- leaderplant.py
- rosesandreeve.py
- formatting.py + DEMARRAGE.md
- matching.py + DEMARRAGE.md
- etape.yml
- test_tronc_age.py
- test_willemse_bakker.py
- georgesdelbard.py
- pepinieresrouxel.py
- plantearomatique.py
- verdiagarden.py
- SKILL.md + DEMARRAGE.md
- baisses.py
- test_offres_mal_classees.py
- jabouin.py
- lafermedemargaux.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- attitudejardin.py
- fermedesaintemarthe.py
- jardinecologique.py
- lamaisondubananier.py
- serreodelices.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aucoindufruit.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- zfarm.py
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- aquastore.py
- bakker.py
- croux.py
- heijnen.py
- heijnen.py
- planfor.py + COORDINATION.md
- promofleur.py
- willemse.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- foudebassin.py
- jardinnelumbo.py
- ripaud.py
- senteursduquercy.py
- matching.py + SKILL.md
- test_zfarm.py + test_type_quantite.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_latin_approche.py
- test_naudet.py
- test_rangements.py
- chateldesvivaces.py
- hippuris.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- pentyfruits.py
- pepinieres_huchet.py
- rayondeserre.py
- COULEURS.md
- README.md
- test_noms_entiers.py
- lejardindeau.py
- test_noms_mal_ranges.py
- jardintropic.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- test_porte_greffe.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- test_import_releve.py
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
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (151 total, 40 thin omitted)

### Community 0 - "aucoindufruit.py"
Cohesion: 0.08
Nodes (4): _var(), _objet(), _port(), InterditParRobots

### Community 1 - "arborescence.py + gaujard.py"
Cohesion: 0.04
Nodes (48): contenant_arbo(), _litres(), taille_arbo(), _texte(), _texte(), _contenant(), _hauteur(), _texte() (+40 more)

### Community 2 - "formatting.py + meillandrichardier.py"
Cohesion: 0.10
Nodes (17): _format(), _port(), forme_pv(), _texte(), contenant_mr(), _texte(), _degressifs(), _forme() (+9 more)

### Community 3 - "lots.py"
Cohesion: 0.07
Nodes (8): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), lignes_arrivee(), plantes_relevees()

### Community 4 - "corriger_offres.py + notions.py"
Cohesion: 0.06
Nodes (13): Analyse, cle(), corriger_releve(), norm(), retirer_doublons_arrivee(), k(), nom_du_groupe(), charger() (+5 more)

### Community 5 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 6 - "arborescence.py + lejardindesgazelles.py"
Cohesion: 0.05
Nodes (13): Adaptateur, _deplier(), FicheIllisible, page_entiere(), Adaptateur, _latin(), _texte(), Adaptateur (+5 more)

### Community 7 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.08
Nodes (16): Plante, Variete, AutreGenre, plante(), CitronPasLime, BonnePlante, Formats, ligne() (+8 more)

### Community 8 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 9 - "pentyfruits.py + truffaut.py"
Cohesion: 0.05
Nodes (23): _format(), _format(), _hauteur(), _format(), contenant_pv(), _contenant(), _format(), _hauteur() (+15 more)

### Community 10 - "bdd.py + test_synonymes.py"
Cohesion: 0.08
Nodes (18): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+10 more)

### Community 11 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.11
Nodes (11): adaptateur(), get(), Colonnes, fiche(), fichier(), JardinTropic, Libelles, Pages (+3 more)

### Community 13 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 14 - "test_recherches.py + planfor.py"
Cohesion: 0.09
Nodes (8): Adaptateur, _variete_utile(), _fichiers(), Varietes, Base, Choix, Planfor, plante()

### Community 15 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.09
Nodes (21): jeton_robot(), Robots, _vise_notre_robot(), charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier() (+13 more)

### Community 16 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 17 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 18 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 19 - "run.py + chutes.py"
Cohesion: 0.09
Nodes (10): acceptee_depuis(), precedents(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal() (+2 more)

### Community 20 - "test_doublons_prix_a.py + doublons_prix.py"
Cohesion: 0.11
Nodes (11): _cle(), garder_moins_chere(), _nombre(), raison(), relire(), Aatreeshop, deux_prix(), page() (+3 more)

### Community 21 - "jardintropic.py"
Cohesion: 0.10
Nodes (9): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _repare(), _taille_adresse() (+1 more)

### Community 22 - "matching.py"
Cohesion: 0.11
Nodes (15): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+7 more)

### Community 23 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 24 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 25 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 26 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 27 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 28 - "mapepiniere.py + arboriverse.py"
Cohesion: 0.16
Nodes (5): Adaptateur, Adaptateur, Adaptateur, Offre, Export

### Community 29 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 30 - "lejardindepascal.py + doublons-prix-a.md"
Cohesion: 0.11
Nodes (11): Adaptateur, forme_jdp(), hauteur_forme(), _sans_zeros(), _texte(), Causes, En bref, Les deux colonnes : où en est-on (+3 more)

### Community 31 - "truffaut.py + meillandrichardier.py"
Cohesion: 0.14
Nodes (4): Adaptateur, Adaptateur, _texte(), Adaptateur

### Community 32 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 33 - "lejardindeau.py + http.py"
Cohesion: 0.13
Nodes (5): Adaptateur, Adaptateur, _prix(), ClientPoli, pause_refus()

### Community 34 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 35 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 36 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 37 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 38 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 39 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 40 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 41 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 42 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 43 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 44 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.13
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 45 - "decrire_varietes.py + resume.py"
Cohesion: 0.16
Nodes (9): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), extraire(), lire_site(), main(), metres(), simple(), texte(), lire() (+1 more)

### Community 47 - "naudet.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _contenant_page(), _format_naudet(), _txt()

### Community 48 - "doublons-prix-dp-b.md + formatting.py"
Cohesion: 0.15
Nodes (9): age_de(), circonference_de(), _segments(), Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026) (+1 more)

### Community 49 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 50 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 51 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 52 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 53 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.15
Nodes (8): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 54 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 55 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 56 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 57 - "test_willemse_bakker.py"
Cohesion: 0.22
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 58 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 59 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 61 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 62 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.15
Nodes (12): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026) (+4 more)

### Community 63 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 65 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 66 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 67 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 68 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 70 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 71 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 72 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 73 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 74 - "serreodelices.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _attribut(), _prix()

### Community 75 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 76 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 77 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 79 - "aucoindufruit.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _charge_next(), hauteur_taille()

### Community 83 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 84 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 85 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 86 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 88 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 89 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 90 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 92 - "heijnen.py"
Cohesion: 0.24
Nodes (6): _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _prop()

### Community 93 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 94 - "planfor.py + COORDINATION.md"
Cohesion: 0.18
Nodes (6): _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 96 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 97 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 98 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 99 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 105 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 106 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 107 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 108 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 113 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 116 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 117 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 121 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 122 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 124 - "lejardindeau.py"
Cohesion: 0.43
Nodes (3): _lire_format(), _produit_ld(), _texte()

### Community 126 - "jardintropic.py"
Cohesion: 0.33
Nodes (3): _format(), _format_option(), _format_titre()

### Community 127 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 128 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 129 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 130 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 131 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 132 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 133 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 135 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 136 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 137 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 840 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `mapepiniere.py + arboriverse.py` to `aucoindufruit.py`, `arborescence.py + gaujard.py`, `formatting.py + meillandrichardier.py`, `lots.py`, `arborescence.py + lejardindesgazelles.py`, `test_chutes.py + chutes.py`, `pentyfruits.py + truffaut.py`, `test_recherches.py + planfor.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `run.py + chutes.py`, `test_doublons_prix_a.py + doublons_prix.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `botanic.py`, `lejardindepascal.py + doublons-prix-a.md`, `truffaut.py + meillandrichardier.py`, `promessedefleurs.py`, `lejardindeau.py + http.py`, `alsagarden.py`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `pepinieredelajarine.py`, `naudet.py`, `asimine.py`, `gammvert.py`, `leaderplant.py`, `rosesandreeve.py`, `formatting.py + DEMARRAGE.md`, `test_tronc_age.py`, `georgesdelbard.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `verdiagarden.py`, `jabouin.py`, `lafermedemargaux.py`, `test_chutes.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lamaisondubananier.py`, `serreodelices.py`, `aucoindufruit.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `zfarm.py`, `aquastore.py`, `bakker.py`, `croux.py`, `heijnen.py`, `heijnen.py`, `planfor.py + COORDINATION.md`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `foudebassin.py`, `jardinnelumbo.py`, `ripaud.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `chateldesvivaces.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`?**
  _High betweenness centrality (0.124) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `aucoindufruit.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `SKILL.md + DEMARRAGE.md`, `actualiser.yml + bilan_run.py`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `arborescence.py + gaujard.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04430379746835443 - nodes in this community are weakly interconnected._