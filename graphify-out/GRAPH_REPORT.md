# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 141 files · ~150,109 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2429 nodes · 6687 edges · 147 communities (118 shown, 29 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 428 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6849661`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- lots.py + corriger_offres.py
- matching.py + DEMARRAGE.md
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- actualiser_mac.yml
- verifier_couleurs.py
- pepiniereauguste.py + test_pepiniereauguste.py
- jardintropic.py
- lagreentouch.py
- aatreeshop.py + gaujard.py
- test_couleurs.py
- rayondeserre.py + arboriverse.py
- notions.py
- corriger_offres.py
- import_releve.js
- bdd.py + extraire_lot.py
- test_lagreentouch.py
- test_plantandstories.py
- pepinierejardinforet.py
- baisses.py + formatting.py
- plantandstories.py
- test_arborescence.py
- botanic.py
- promessedefleurs.py
- arborescence.py
- clorofila.py
- naudet.py
- test_jardintropic.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- alsagarden.py
- pepinieresrouxel.py
- planfor.py
- couleurs.py
- mapepiniere.py + truffaut.py
- DEMARRAGE.md + etape.yml
- lejardindepascal.py
- lejardindesgazelles.py
- asimine.py
- bakker.py + test_type_quantite.py
- gammvert.py
- heijnen.py
- run.py + export.py
- etape.yml
- test_tronc_age.py
- test_willemse_bakker.py
- georgesdelbard.py
- test_porte_greffe.py + test_willemse_bakker.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- plantearomatique.py
- chutes.py + run.py
- http.py + test_robots.py
- test_attitudejardin.py
- test_rangements.py
- attitudejardin.py
- fermedesaintemarthe.py
- leaderplant.py
- plantesavenue.py
- rosesandreeve.py
- serreodelices.py
- test_filet_melanges.py + run.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- aucoindufruit.py
- jardindupicvert.py
- meillandrichardier.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- zfarm.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- aromatiques.py
- gaujard.py
- jabouin.py
- jardinerie.py
- lejardindeau.py
- lesjardinsdhautiere.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- test_refus_temporaire.py
- foudebassin.py
- jardinnelumbo.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- willemse.py
- COORDINATION.md
- chutes.py + test_chutes.py
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- test_lapepinieredufruitier.py
- chateldesvivaces.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- http.py
- DEMARRAGE.md + lot.sh
- test_naudet.py
- test_rangements.py
- hippuris.py
- SKILL.md
- aatreeshop.py
- COORDINATION.md
- test_chutes.py + chutes.py
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- pepinieredelarz.py
- test_autre_genre.py
- test_chutes.py
- test_noms_mal_ranges.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe_seul.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- chutes.py
- actualiser.yml
- actualiser.yml
- test_couleurs.py
- test_couleurs.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 80 edges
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

## Communities (147 total, 29 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (32): _format(), _format(), _sans_supplement(), _objet(), _format(), _port(), _port(), contenant_pv() (+24 more)

### Community 1 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (14): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), corriger_releve() (+6 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.06
Nodes (31): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+23 more)

### Community 3 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.10
Nodes (14): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+6 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 6 - "verifier_couleurs.py"
Cohesion: 0.09
Nodes (17): candidats(), client(), espece_de(), fiche_rhs(), fiches_par_espece(), index_rhs(), lire(), main() (+9 more)

### Community 7 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 8 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 9 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 10 - "aatreeshop.py + gaujard.py"
Cohesion: 0.09
Nodes (19): contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), porte_greffe(), _prix() (+11 more)

### Community 11 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 12 - "rayondeserre.py + arboriverse.py"
Cohesion: 0.12
Nodes (9): Adaptateur, _texte(), Adaptateur, Adaptateur, _texte(), frais_port(), _frais_port(), Offre (+1 more)

### Community 13 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 14 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 15 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 16 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+4 more)

### Community 17 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 18 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 19 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 20 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 21 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 22 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 23 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 24 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 25 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 26 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 27 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 28 - "test_jardintropic.py"
Cohesion: 0.19
Nodes (6): Fiche, fiche(), Kits, Lots, Melanges, plante()

### Community 29 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 30 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 31 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 32 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 33 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 34 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 35 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 36 - "couleurs.py"
Cohesion: 0.17
Nodes (9): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+1 more)

### Community 38 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 39 - "lejardindepascal.py"
Cohesion: 0.17
Nodes (6): Adaptateur, forme_jdp(), hauteur_forme(), _prix(), _sans_zeros(), _texte()

### Community 40 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 41 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 42 - "bakker.py + test_type_quantite.py"
Cohesion: 0.18
Nodes (5): Adaptateur, groupe_de_varietes(), _texte(), quantite_de(), Quantite

### Community 43 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 44 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 45 - "run.py + export.py"
Cohesion: 0.17
Nodes (7): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 46 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 47 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 48 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 49 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 50 - "test_porte_greffe.py + test_willemse_bakker.py"
Cohesion: 0.18
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 51 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 52 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 53 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 55 - "chutes.py + run.py"
Cohesion: 0.17
Nodes (5): acceptee_depuis(), compter(), est_offre(), precedents(), garde_chute()

### Community 56 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 57 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 59 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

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

### Community 65 - "test_filet_melanges.py + run.py"
Cohesion: 0.26
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 66 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 67 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 69 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _texte()

### Community 70 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 71 - "meillandrichardier.py"
Cohesion: 0.22
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 72 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 73 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 74 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 75 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 76 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 77 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 78 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 79 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 81 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 82 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 84 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 85 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 86 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 88 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 89 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 90 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 91 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 92 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 93 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 95 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 96 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 97 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 98 - "chutes.py + test_chutes.py"
Cohesion: 0.25
Nodes (4): ecartees_expres(), page(), voulue(), Voulues

### Community 99 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 100 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 101 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 102 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 103 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 104 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 107 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 108 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 110 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 112 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 115 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 116 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 118 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 119 - "test_chutes.py + chutes.py"
Cohesion: 0.29
Nodes (3): juger(), VraisReleves, lire()

### Community 120 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 121 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 122 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 125 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 129 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 130 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 131 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 134 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 135 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 136 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 137 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 139 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 140 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 768 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + arboriverse.py` to `formatting.py`, `lots.py + corriger_offres.py`, `test_porte_greffe_seul.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `aatreeshop.py + gaujard.py`, `bdd.py + extraire_lot.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `pepinieresrouxel.py`, `planfor.py`, `mapepiniere.py + truffaut.py`, `lejardindepascal.py`, `lejardindesgazelles.py`, `asimine.py`, `bakker.py + test_type_quantite.py`, `gammvert.py`, `heijnen.py`, `test_tronc_age.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `test_filet_melanges.py + run.py`, `test_chutes.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `meillandrichardier.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `SKILL.md`, `aatreeshop.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05623826591568527 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `verifier_couleurs.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `rayondeserre.py + arboriverse.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `alsagarden.py`, `pepinieresrouxel.py`, `planfor.py`, `mapepiniere.py + truffaut.py`, `lejardindepascal.py`, `lejardindesgazelles.py`, `asimine.py`, `bakker.py + test_type_quantite.py`, `gammvert.py`, `heijnen.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `meillandrichardier.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `decrire_varietes.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `http.py`, `hippuris.py`, `SKILL.md`, `aatreeshop.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lots.py + corriger_offres.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07268170426065163 - nodes in this community are weakly interconnected._