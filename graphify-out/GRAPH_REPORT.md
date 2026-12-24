# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 149 files · ~159,128 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2519 nodes · 6866 edges · 148 communities (119 shown, 29 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 434 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `110009c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- corriger_offres.py + notions.py
- verifier_couleurs.py + couleurs.py
- lots.py + test_porte_greffe.py
- chutes.py + test_chutes.py
- bdd.py + test_couleurs.py
- etape.yml
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- test_pepinieredelajarine.py + test_doublons_prix_a.py
- jardintropic.py
- lagreentouch.py
- test_jardintropic.py
- test_refus_temporaire.py + test_etapes.py
- test_couleurs.py
- test_rangements.py
- run.py + test_porte_greffe_seul.py
- import_releve.js
- jabouin.py + gaujard.py
- test_lagreentouch.py
- pepinierejardinforet.py
- test_planfor.py + test_recherches.py
- matching.py
- aatreeshop.py
- plantandstories.py
- test_plantandstories.py
- botanic.py
- promessedefleurs.py
- pepinieredesfruitiers.py + lesjardinssereins.py
- test_arborescence.py
- arborescence.py
- clorofila.py
- naudet.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- planfor.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- alsagarden.py
- pepinieresrouxel.py
- actualiser.yml
- meillandrichardier.py + truffaut.py
- formatting.py + test_tronc_age.py
- lejardindesgazelles.py
- attitudejardin.py
- gammvert.py
- heijnen.py
- plantearomatique.py
- matching.py + DEMARRAGE.md
- etape.yml
- test_willemse_bakker.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- baisses.py
- http.py + test_robots.py
- fermedesaintemarthe.py
- leaderplant.py
- rosesandreeve.py
- serreodelices.py
- test_chutes.py
- test_plantesavenue.py
- test_tronc_age.py
- aromaticulture.py
- jardindupicvert.py
- doublons-prix-a.md + lejardindepascal.py
- plantesshopping.py
- santonine.py
- verdiagarden.py
- zfarm.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- DEMARRAGE.md + verdict_essai.py
- matching.py
- actualiser.yml
- etape.yml + actualiser.sh
- test_filet_melanges.py + run.py
- bakker.py
- jardinnelumbo.py
- mapepiniere.py
- pentyfruits.py
- recherches.py + planfor.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- willemse.py
- COORDINATION.md
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- chateldesvivaces.py
- croux.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- http.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_naudet.py
- foudebassin.py
- hippuris.py
- rayondeserre.py
- SKILL.md
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- plantesavenue.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- test_recherches.py
- test_recherches.py
- arboriverse.py
- pepinieredelarz.py
- test_type_quantite.py + formatting.py
- test_autre_genre.py
- test_noms_mal_ranges.py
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
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `Plante` - 89 edges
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

## Communities (148 total, 29 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.05
Nodes (35): _format(), _format(), _port(), _port(), contenant_pv(), forme_pv(), _port(), contenant_mr() (+27 more)

### Community 1 - "corriger_offres.py + notions.py"
Cohesion: 0.06
Nodes (16): Analyse, cle(), corriger_releve(), lignes_arrivee(), lire(), norm(), plantes_relevees(), retirer_doublons_arrivee() (+8 more)

### Community 2 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 3 - "lots.py + test_porte_greffe.py"
Cohesion: 0.08
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire() (+3 more)

### Community 4 - "chutes.py + test_chutes.py"
Cohesion: 0.07
Nodes (13): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+5 more)

### Community 5 - "bdd.py + test_couleurs.py"
Cohesion: 0.08
Nodes (14): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+6 more)

### Community 6 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 9 - "test_pepinieredelajarine.py + test_doublons_prix_a.py"
Cohesion: 0.12
Nodes (12): Plante, Aatreeshop, deux_prix(), page(), Pascal, pascal(), CitronPasLime, BonnePlante (+4 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 11 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 12 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 13 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.11
Nodes (15): ecrire_fiche_releve(), charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), ImportReleve (+7 more)

### Community 14 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 15 - "test_rangements.py"
Cohesion: 0.09
Nodes (3): DoublonsArrivee, rang(), Rangements

### Community 16 - "run.py + test_porte_greffe_seul.py"
Cohesion: 0.09
Nodes (13): ecrire_tsv(), Actualisation automatique (prix, stocks), sans Claude, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres), _adaptateurs(), erreurs_texte(), garde_chute() (+5 more)

### Community 17 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 18 - "jabouin.py + gaujard.py"
Cohesion: 0.10
Nodes (16): _format(), _format(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num() (+8 more)

### Community 19 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 20 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 21 - "test_planfor.py + test_recherches.py"
Cohesion: 0.13
Nodes (8): Variete, Especes, Formats, Groupes, lignes(), releve(), Varietes, plante()

### Community 22 - "matching.py"
Cohesion: 0.12
Nodes (14): autre_genre(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange(), hors_plante() (+6 more)

### Community 23 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 24 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 25 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 26 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 27 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 28 - "pepinieredesfruitiers.py + lesjardinssereins.py"
Cohesion: 0.16
Nodes (6): Adaptateur, Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 29 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 30 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 31 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 32 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 33 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 34 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 35 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 36 - "planfor.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile()

### Community 37 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 38 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 39 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 40 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 41 - "actualiser.yml"
Cohesion: 0.11
Nodes (18): env, BRANCHE, default, description, type, essai, pepinieres, name (+10 more)

### Community 42 - "meillandrichardier.py + truffaut.py"
Cohesion: 0.16
Nodes (3): Adaptateur, _groupe(), Adaptateur

### Community 43 - "formatting.py + test_tronc_age.py"
Cohesion: 0.15
Nodes (7): age_de(), circonference_de(), frais_port(), _frais_port(), _segments(), Lecture, ScriptImport

### Community 44 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 45 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 46 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 47 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 48 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 49 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 50 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 51 - "test_willemse_bakker.py"
Cohesion: 0.22
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 52 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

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

### Community 57 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 58 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 59 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 60 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 61 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 62 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 63 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 64 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 65 - "test_tronc_age.py"
Cohesion: 0.30
Nodes (3): Chaine, lignes(), offre()

### Community 67 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 68 - "doublons-prix-a.md + lejardindepascal.py"
Cohesion: 0.15
Nodes (9): forme_jdp(), hauteur_forme(), _sans_zeros(), Causes, En bref, Les deux colonnes : où en est-on, Libellés identiques trouvés sur les 17 pages lues (à trancher), Tests (+1 more)

### Community 69 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 70 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 71 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 72 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 73 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 74 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 76 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 78 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 79 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 80 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 82 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 83 - "matching.py"
Cohesion: 0.18
Nodes (6): autre_espece(), _autre_espece_latin(), _distance(), _espece_d_une_autre_fiche(), especes_bdd(), latin_approche()

### Community 84 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 85 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 86 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 87 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 88 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 90 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 91 - "recherches.py + planfor.py"
Cohesion: 0.20
Nodes (3): _fichiers(), _lignes(), Varietes

### Community 93 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 94 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 95 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 96 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 97 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 98 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 99 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 101 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 104 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 106 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 108 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 109 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 112 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 114 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 115 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 116 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 117 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 118 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 119 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 120 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 126 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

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

### Community 138 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 139 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 140 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 807 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **29 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pepinieredesfruitiers.py + lesjardinssereins.py` to `formatting.py`, `lots.py + test_porte_greffe.py`, `chutes.py + test_chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `run.py + test_porte_greffe_seul.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `planfor.py`, `alsagarden.py`, `pepinieresrouxel.py`, `meillandrichardier.py + truffaut.py`, `formatting.py + test_tronc_age.py`, `lejardindesgazelles.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `plantearomatique.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `rosesandreeve.py`, `serreodelices.py`, `test_chutes.py`, `test_tronc_age.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `bakker.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `foudebassin.py`, `hippuris.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`, `test_type_quantite.py + formatting.py`?**
  _High betweenness centrality (0.145) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05305555555555556 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `verifier_couleurs.py + couleurs.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `pepinieredesfruitiers.py + lesjardinssereins.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `planfor.py`, `alsagarden.py`, `pepinieresrouxel.py`, `meillandrichardier.py + truffaut.py`, `lejardindesgazelles.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `plantearomatique.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `fermedesaintemarthe.py`, `leaderplant.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `plantesshopping.py`, `santonine.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `bakker.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `recherches.py + planfor.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `willemse.py`, `decrire_varietes.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `http.py`, `foudebassin.py`, `hippuris.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `corriger_offres.py + notions.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05575065847234416 - nodes in this community are weakly interconnected._