# Graph Report - scr  (2026-12-29)

## Corpus Check
- 179 files · ~177,730 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 4 file(s) not represented in the graph (top: (none) 3, .gs 1)

## Summary
- 2769 nodes · 7414 edges · 169 communities (123 shown, 46 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 444 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5522099`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- http.py
- formatting.py + plantesavenue.py
- chutes.py + test_chutes.py
- matching.py + DEMARRAGE.md
- lots.py + test_aucoindufruit.py
- promessedefleurs.py + test_filet_melanges.py
- test_planfor.py + test_pepinieredelajarine.py
- test_couleurs.py + bdd.py
- planfor.py + test_recherches.py
- etape.yml
- jardintropic.py + test_controle_200.py
- actualiser_mac.yml
- test_doublons_prix_b.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_refus_temporaire.py + test_etapes.py
- pentyfruits.py + arboriverse.py
- rosesandreeve.py + test_controle_200.py
- zfarm.py + lapepinieredufruitier.py
- lagreentouch.py
- test_couleurs.py
- test_doublons_prix_a.py + doublons_prix.py
- import_releve.js
- corriger_offres.py
- test_lagreentouch.py
- aatreeshop.py
- pepinierejardinforet.py
- plantesshopping.py + http.py
- plantandstories.py
- test_arborescence.py
- test_promessedefleurs.py + test_jardintropic.py
- test_plantandstories.py
- botanic.py
- naudet.py
- test_controle_200.py
- arborescence.py
- clorofila.py
- heijnen.py
- jardinecologique.py
- test_doublons_prix.py
- aromaticulture.py + prestashop.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- test_formes_deux_prix.py
- alsagarden.py
- pepinieresrouxel.py
- lamaisondubananier.py
- extraire_lot.py + DEMARRAGE.md
- doublons-prix-dp-b.md + test_tronc_age.py
- test_rangements.py
- baisses.py + formatting.py
- attitudejardin.py
- fermedesaintemarthe.py
- gammvert.py
- plantearomatique.py
- test_synonymes.py + bdd.py
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- chateldesvivaces.py + test_controle_200.py
- lafermedemargaux.py
- test_offres_mal_classees.py
- aucoindufruit.py
- georgesdelbard.py
- lejardindesgazelles.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- gaujard.py
- jardindupicvert.py
- doublons-prix-a.md + lejardindepascal.py
- santonine.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_est_ecarte.py
- aquastore.py
- jabouin.py
- jardinerie.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_jardintropic.py
- test_rangements.py
- foudebassin.py
- jardinnelumbo.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- vegetaleo.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- etape.yml + actualiser.sh
- test_naudet.py
- test_nom_tronque.py
- hippuris.py
- leaderplant.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredelarz.py
- rayondeserre.py
- truffaut.py + http.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_autre_espece.py
- test_lapepinieredufruitier.py
- bakker.py
- plantesavenue.py
- plantesshopping.py
- willemse.py
- COORDINATION.md
- COULEURS.md
- DEMARRAGE.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- lejardindeau.py
- lejardindeau.py
- test_autre_genre.py
- test_formes_seules.py
- test_noms_mal_ranges.py
- test_huchet.py + pepinieres_huchet.py
- formatting.py + test_type_quantite.py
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
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_porte_greffe.py
- test_import_releve.py
- test_jardintropic.py
- aromatiques.py
- botanic.py
- gaujard.py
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

## Communities (169 total, 46 thin omitted)

### Community 0 - "http.py"
Cohesion: 0.09
Nodes (4): _texte(), ClientPoli, InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 1 - "formatting.py + plantesavenue.py"
Cohesion: 0.07
Nodes (27): _format(), _format(), _port(), _port(), contenant_pv(), forme_pv(), _texte(), contenant_mr() (+19 more)

### Community 2 - "chutes.py + test_chutes.py"
Cohesion: 0.05
Nodes (21): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+13 more)

### Community 3 - "matching.py + DEMARRAGE.md"
Cohesion: 0.05
Nodes (35): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+27 more)

### Community 4 - "lots.py + test_aucoindufruit.py"
Cohesion: 0.08
Nodes (9): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), retirer_doublons_arrivee(), plante() (+1 more)

### Community 5 - "promessedefleurs.py + test_filet_melanges.py"
Cohesion: 0.05
Nodes (17): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc() (+9 more)

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.08
Nodes (15): Plante, Variete, HorsPlante, CitronPasLime, BonnePlante, Formats, ligne(), releve() (+7 more)

### Community 7 - "test_couleurs.py + bdd.py"
Cohesion: 0.07
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), _liste(), _lignes(), corriger_releve(), lignes_arrivee() (+4 more)

### Community 8 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (13): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile(), _fichiers() (+5 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "jardintropic.py + test_controle_200.py"
Cohesion: 0.07
Nodes (14): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+6 more)

### Community 11 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 13 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 14 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.10
Nodes (21): jeton_robot(), Robots, _vise_notre_robot(), charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier() (+13 more)

### Community 15 - "pentyfruits.py + arboriverse.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _texte(), ligne(), _port(), _texte(), Adaptateur, Adaptateur, _contenant() (+3 more)

### Community 16 - "rosesandreeve.py + test_controle_200.py"
Cohesion: 0.08
Nodes (11): Adaptateur, est_tige(), _formats(), _nom_vendu(), noms_entiers(), _produit(), _rosa(), rosiers_bdd() (+3 more)

### Community 17 - "zfarm.py + lapepinieredufruitier.py"
Cohesion: 0.09
Nodes (16): hauteur_taille(), groupe_de_varietes(), _format(), _hauteur(), _hauteur(), _lire(), _texte(), groupe_de_varietes() (+8 more)

### Community 18 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 19 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 20 - "test_doublons_prix_a.py + doublons_prix.py"
Cohesion: 0.12
Nodes (11): _cle(), garder_moins_chere(), _nombre(), raison(), relire(), Aatreeshop, deux_prix(), page() (+3 more)

### Community 21 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 22 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 23 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 24 - "aatreeshop.py"
Cohesion: 0.14
Nodes (12): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+4 more)

### Community 25 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 26 - "plantesshopping.py + http.py"
Cohesion: 0.10
Nodes (8): _fmt_contenant(), _hauteur(), _latin(), _port(), _prix(), _texte(), Bloque, pause_refus()

### Community 27 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 28 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 29 - "test_promessedefleurs.py + test_jardintropic.py"
Cohesion: 0.17
Nodes (6): Lots, Formats, Groupes, page(), plante(), releve()

### Community 30 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 31 - "botanic.py"
Cohesion: 0.13
Nodes (6): Adaptateur, _attribut(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 32 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 33 - "test_controle_200.py"
Cohesion: 0.13
Nodes (6): Client, lire(), MauvaisesPlantes, plante(), RetraitSurPlace, VarieteDuTitre

### Community 34 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 35 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 36 - "heijnen.py"
Cohesion: 0.13
Nodes (9): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+1 more)

### Community 37 - "jardinecologique.py"
Cohesion: 0.15
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 38 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 39 - "aromaticulture.py + prestashop.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _texte(), vente_fermee(), VenteFermee

### Community 40 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 41 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 42 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 43 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 44 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 45 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 46 - "lamaisondubananier.py"
Cohesion: 0.18
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 47 - "extraire_lot.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (9): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), ecrire_especes(), main(), num(), lire() (+1 more)

### Community 48 - "doublons-prix-dp-b.md + test_tronc_age.py"
Cohesion: 0.12
Nodes (10): age_de(), _segments(), Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026), cles() (+2 more)

### Community 50 - "baisses.py + formatting.py"
Cohesion: 0.21
Nodes (10): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+2 more)

### Community 51 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 52 - "fermedesaintemarthe.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 53 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 54 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 55 - "test_synonymes.py + bdd.py"
Cohesion: 0.18
Nodes (5): _couper(), lire_synonymes(), lire_varietes(), plante(), Synonymes

### Community 56 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 57 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 58 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 59 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 60 - "chateldesvivaces.py + test_controle_200.py"
Cohesion: 0.18
Nodes (5): Adaptateur, grand_sujet(), message_stock(), _prix(), _texte()

### Community 61 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 63 - "aucoindufruit.py"
Cohesion: 0.20
Nodes (5): Adaptateur, _charge_next(), latin_corrige(), _objet(), _texte()

### Community 64 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 65 - "lejardindesgazelles.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 66 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 67 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 68 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 69 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 70 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 71 - "gaujard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _prix(), _texte()

### Community 72 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 73 - "doublons-prix-a.md + lejardindepascal.py"
Cohesion: 0.15
Nodes (9): forme_jdp(), hauteur_forme(), _sans_zeros(), Causes, En bref, Les deux colonnes : où en est-on, Libellés identiques trouvés sur les 17 pages lues (à trancher), Tests (+1 more)

### Community 74 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 75 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 76 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 77 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 78 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 80 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 81 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 82 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 83 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 85 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 86 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 89 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 91 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 92 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 95 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 96 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 97 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 98 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 99 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 103 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 104 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 106 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _texte()

### Community 107 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 108 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 109 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 111 - "test_nom_tronque.py"
Cohesion: 0.27
Nodes (3): NomTronque, Obtenteur, plante()

### Community 112 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 116 - "pepinieredelarz.py"
Cohesion: 0.33
Nodes (3): Adaptateur, _prix(), _texte()

### Community 119 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 120 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 121 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 123 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 125 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 128 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 129 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 130 - "DEMARRAGE.md"
Cohesion: 0.32
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 131 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 135 - "lejardindeau.py"
Cohesion: 0.43
Nodes (3): _lire_format(), _produit_ld(), _texte()

### Community 140 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 141 - "formatting.py + test_type_quantite.py"
Cohesion: 0.33
Nodes (3): frais_port(), _frais_port(), Export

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

### Community 153 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 154 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 155 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 892 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pentyfruits.py + arboriverse.py` to `http.py`, `formatting.py + plantesavenue.py`, `chutes.py + test_chutes.py`, `lots.py + test_aucoindufruit.py`, `promessedefleurs.py + test_filet_melanges.py`, `lejardindeau.py`, `lejardindeau.py`, `planfor.py + test_recherches.py`, `jardintropic.py + test_controle_200.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `formatting.py + test_type_quantite.py`, `rosesandreeve.py + test_controle_200.py`, `zfarm.py + lapepinieredufruitier.py`, `lagreentouch.py`, `test_doublons_prix_a.py + doublons_prix.py`, `aatreeshop.py`, `pepinierejardinforet.py`, `plantesshopping.py + http.py`, `plantandstories.py`, `botanic.py`, `naudet.py`, `arborescence.py`, `clorofila.py`, `heijnen.py`, `jardinecologique.py`, `aromaticulture.py + prestashop.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `pepinieresrouxel.py`, `lamaisondubananier.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `plantearomatique.py`, `test_tronc_age.py`, `chateldesvivaces.py + test_controle_200.py`, `lafermedemargaux.py`, `aucoindufruit.py`, `georgesdelbard.py`, `lejardindesgazelles.py`, `serreodelices.py`, `test_chutes.py`, `gaujard.py`, `jardindupicvert.py`, `santonine.py`, `verdiagarden.py`, `aquastore.py`, `jabouin.py`, `jardinerie.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `jardinnelumbo.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `hippuris.py`, `leaderplant.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelarz.py`, `rayondeserre.py`, `truffaut.py + http.py`, `SKILL.md`, `bakker.py`, `plantesavenue.py`, `plantesshopping.py`, `willemse.py`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `http.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08558352402745996 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md` to `DEMARRAGE.md + verdict_essai.py`, `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `etape.yml + actualiser.sh`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0727078321304464 - nodes in this community are weakly interconnected._