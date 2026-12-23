# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 139 files · ~147,617 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2384 nodes · 6591 edges · 139 communities (113 shown, 26 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b9161ce`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- bakker.py + willemse.py
- test_planfor.py + test_pepinieredelajarine.py
- test_couleurs.py
- etape.yml
- lots.py + test_attitudejardin.py
- actualiser_mac.yml
- matching.py
- pepiniereauguste.py + test_pepiniereauguste.py
- verifier_couleurs.py
- leaderplant.py + jardinnelumbo.py
- aatreeshop.py + asimine.py
- jardintropic.py
- lagreentouch.py
- corriger_offres.py
- test_couleurs.py
- notions.py
- import_releve.js
- test_lagreentouch.py
- pepinierejardinforet.py
- plantandstories.py
- test_plantandstories.py
- botanic.py
- promessedefleurs.py
- chutes.py + test_chutes.py
- test_arborescence.py
- alsagarden.py
- arborescence.py
- clorofila.py
- naudet.py
- test_jardintropic.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- couleurs.py
- DEMARRAGE.md + lot.sh
- test_formes_deux_prix.py
- lejardindepascal.py
- pepinieresrouxel.py
- planfor.py
- DEMARRAGE.md + etape.yml
- test_promessedefleurs.py
- lejardindesgazelles.py
- rayondeserre.py + lesjardinssereins.py
- asimine.py
- attitudejardin.py
- gammvert.py
- heijnen.py
- SKILL.md + DEMARRAGE.md
- etape.yml
- test_willemse_bakker.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- plantearomatique.py
- plantesshopping.py
- rosesandreeve.py
- baisses.py
- bdd.py + test_filet_melanges.py
- http.py + test_robots.py
- fermedesaintemarthe.py
- plantesavenue.py
- serreodelices.py
- test_tronc_age.py + formatting.py
- formatting.py + DEMARRAGE.md
- test_plantesavenue.py
- test_tronc_age.py
- aromaticulture.py
- jardindupicvert.py
- meillandrichardier.py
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
- actualiser.yml
- test_refus_temporaire.py
- test_porte_greffe.py
- foudebassin.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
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
- http.py
- test_naudet.py
- test_rangements.py
- hippuris.py
- mapepiniere.py
- truffaut.py + http.py
- test_import_releve.py
- test_attitudejardin.py
- test_chutes.py
- aatreeshop.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- test_rangements.py
- arboriverse.py
- test_autre_genre.py
- test_chutes.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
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
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (139 total, 26 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.06
Nodes (32): _format(), _format(), _port(), _port(), contenant_pv(), forme_pv(), _texte(), _format() (+24 more)

### Community 1 - "bakker.py + willemse.py"
Cohesion: 0.07
Nodes (13): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), type_produit_de(), hors_plante() (+5 more)

### Community 2 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 3 - "test_couleurs.py"
Cohesion: 0.08
Nodes (10): lignes_arrivee(), lire(), plantes_relevees(), ecrire_especes(), main(), num(), lire(), main() (+2 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "lots.py + test_attitudejardin.py"
Cohesion: 0.09
Nodes (8): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Groupes

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "matching.py"
Cohesion: 0.08
Nodes (20): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+12 more)

### Community 8 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 9 - "verifier_couleurs.py"
Cohesion: 0.10
Nodes (17): candidats(), client(), espece_de(), fiche_rhs(), fiches_par_espece(), index_rhs(), lire(), main() (+9 more)

### Community 10 - "leaderplant.py + jardinnelumbo.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _prix(), _texte(), Adaptateur, ligne(), _hauteur(), _port(), _texte() (+3 more)

### Community 11 - "aatreeshop.py + asimine.py"
Cohesion: 0.09
Nodes (20): contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), porte_greffe(), _prix() (+12 more)

### Community 12 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 13 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 14 - "corriger_offres.py"
Cohesion: 0.14
Nodes (6): Analyse, cle(), corriger_releve(), norm(), retirer_doublons_arrivee(), k()

### Community 15 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 16 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 17 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 18 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 19 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 20 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 21 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 22 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 23 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 24 - "chutes.py + test_chutes.py"
Cohesion: 0.11
Nodes (8): acceptee_depuis(), Chute, compter(), est_offre(), juger(), precedents(), VraisReleves, lire()

### Community 25 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 26 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 27 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 28 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 29 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 30 - "test_jardintropic.py"
Cohesion: 0.19
Nodes (6): Fiche, fiche(), Kits, Lots, Melanges, plante()

### Community 31 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 32 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 33 - "couleurs.py"
Cohesion: 0.16
Nodes (9): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+1 more)

### Community 34 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.15
Nodes (14): Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme) (+6 more)

### Community 35 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 36 - "lejardindepascal.py"
Cohesion: 0.15
Nodes (7): Adaptateur, forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 37 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 38 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 39 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.14
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 40 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 41 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 42 - "rayondeserre.py + lesjardinssereins.py"
Cohesion: 0.20
Nodes (5): Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 43 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 44 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 45 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 46 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 47 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.14
Nodes (13): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+5 more)

### Community 48 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 51 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 52 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 54 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 56 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 57 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 58 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 59 - "bdd.py + test_filet_melanges.py"
Cohesion: 0.19
Nodes (6): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste()

### Community 60 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 61 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 62 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 63 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 64 - "test_tronc_age.py + formatting.py"
Cohesion: 0.20
Nodes (5): age_de(), circonference_de(), _segments(), Lecture, ScriptImport

### Community 65 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (8): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 66 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 67 - "test_tronc_age.py"
Cohesion: 0.30
Nodes (3): Chaine, lignes(), offre()

### Community 69 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 70 - "meillandrichardier.py"
Cohesion: 0.22
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 71 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 72 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 73 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 74 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 75 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 76 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 77 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 79 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 80 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 82 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 83 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 84 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 86 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 88 - "test_porte_greffe.py"
Cohesion: 0.24
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 89 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 90 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 92 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 93 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 94 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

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

### Community 99 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 100 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 104 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 109 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 113 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 114 - "test_chutes.py"
Cohesion: 0.31
Nodes (3): offre(), Relevé, releve()

### Community 116 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 117 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 118 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 119 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 126 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 127 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 128 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 129 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 130 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 131 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 132 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 133 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 134 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 754 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + lesjardinssereins.py` to `formatting.py + run.py`, `bakker.py + willemse.py`, `test_couleurs.py`, `lots.py + test_attitudejardin.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `leaderplant.py + jardinnelumbo.py`, `aatreeshop.py + asimine.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `lejardindepascal.py`, `pepinieresrouxel.py`, `planfor.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `SKILL.md + DEMARRAGE.md`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `rosesandreeve.py`, `bdd.py + test_filet_melanges.py`, `fermedesaintemarthe.py`, `plantesavenue.py`, `serreodelices.py`, `test_tronc_age.py + formatting.py`, `formatting.py + DEMARRAGE.md`, `test_tronc_age.py`, `aromaticulture.py`, `jardindupicvert.py`, `meillandrichardier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `truffaut.py + http.py`, `test_chutes.py`, `aatreeshop.py`, `arboriverse.py`?**
  _High betweenness centrality (0.172) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.056900673766572485 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py + run.py` to `bakker.py + willemse.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `verifier_couleurs.py`, `leaderplant.py + jardinnelumbo.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `lejardindepascal.py`, `pepinieresrouxel.py`, `planfor.py`, `lejardindesgazelles.py`, `rayondeserre.py + lesjardinssereins.py`, `asimine.py`, `attitudejardin.py`, `gammvert.py`, `heijnen.py`, `SKILL.md + DEMARRAGE.md`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `rosesandreeve.py`, `fermedesaintemarthe.py`, `plantesavenue.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `meillandrichardier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `http.py`, `hippuris.py`, `mapepiniere.py`, `truffaut.py + http.py`, `aatreeshop.py`, `arboriverse.py`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `bakker.py + willemse.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0708245243128964 - nodes in this community are weakly interconnected._