# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 140 files · ~149,103 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2410 nodes · 6653 edges · 151 communities (115 shown, 36 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9ae32fc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + planfor.py
- jardintropic.py + zfarm.py
- arborescence.py
- lejardindeau.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- test_couleurs.py
- chutes.py + test_chutes.py
- actualiser_mac.yml
- matching.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_jardintropic.py
- test_porte_greffe.py + remplacement.py
- corriger_offres.py
- import_releve.js
- lagreentouch.py + lesjardinssereins.py
- test_refus_temporaire.py + http.py
- test_lagreentouch.py
- plantandstories.py
- baisses.py + formatting.py
- test_plantandstories.py
- pepinierejardinforet.py
- test_tronc_age.py
- lagreentouch.py
- test_arborescence.py
- bdd.py + extraire_lot.py
- aatreeshop.py
- promessedefleurs.py
- test_formes_deux_prix.py
- test_rangements.py
- alsagarden.py
- arborescence.py
- clorofila.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- aucoindufruit.py + meillandrichardier.py
- lapepinieredufruitier.py
- run.py + http.py
- test_promessedefleurs.py
- lots.py + export.py
- test_type_quantite.py + test_zfarm.py
- test_chutes.py
- asimine.py
- botanic.py
- gammvert.py
- jardintropic.py
- leaderplant.py
- etape.yml
- notions.py
- test_willemse_bakker.py
- http.py + pepinieredelarz.py
- georgesdelbard.py
- jabouin.py + lesjardinssereins.py
- lafermedemargaux.py
- lamaisondubananier.py
- pepinieres_huchet.py + test_huchet.py
- plantearomatique.py
- test_attitudejardin.py
- lejardindesgazelles.py
- plantesshopping.py
- serreodelices.py
- DEMARRAGE.md + verdict_essai.py
- couleurs.py
- DEMARRAGE.md + etape.yml
- verifier_couleurs.py
- test_plantesavenue.py
- aromaticulture.py
- attitudejardin.py
- fermedesaintemarthe.py
- heijnen.py
- jardinecologique.py
- naudet.py
- rosesandreeve.py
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
- decrire_varietes.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- construire-map.py
- test_filet_melanges.py + run.py
- aquastore.py
- bakker.py
- croux.py
- jardinerie.py
- promofleur.py
- ripaud.py
- willemse.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- DEMARRAGE.md + lot.sh
- corriger_offres.py
- PASSATION.md
- test_noms_entiers.py
- test_clorofila.py
- test_lapepinieredufruitier.py
- aromatiques.py
- botanic.py + COORDINATION.md
- chateldesvivaces.py
- foudebassin.py
- jardinnelumbo.py
- lejardindepascal.py
- lejardindepascal.py
- mapepiniere.py
- naudet.py
- planfor.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py
- DEMARRAGE.md
- test_latin_approche.py
- test_naudet.py
- hippuris.py
- pepinieredesfruitiers.py
- zfarm.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- lapepinieredufruitier.py
- lejardindeau.py
- pentyfruits.py
- plantesavenue.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_porte_greffe_seul.py
- test_autre_genre.py
- test_chutes.py
- arboriverse.py
- asimine.py
- actualiser.yml
- verifier_couleurs.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- resume.py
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
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (151 total, 36 thin omitted)

### Community 0 - "formatting.py + planfor.py"
Cohesion: 0.07
Nodes (27): _format(), _format(), _port(), contenant_pv(), forme_pv(), _format_option(), contenant_mr(), _texte() (+19 more)

### Community 1 - "jardintropic.py + zfarm.py"
Cohesion: 0.05
Nodes (35): _format(), _contenant(), _hauteur(), _texte(), hauteur_taille(), _nom_attr(), lire_fiche(), _prix() (+27 more)

### Community 2 - "arborescence.py"
Cohesion: 0.08
Nodes (14): _var(), _litres(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte() (+6 more)

### Community 3 - "lejardindeau.py"
Cohesion: 0.08
Nodes (13): _texte(), _texte(), _prix(), _lire_format(), _produit_ld(), _texte(), _donnees(), _texte() (+5 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.10
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 6 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 7 - "chutes.py + test_chutes.py"
Cohesion: 0.08
Nodes (13): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+5 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "matching.py"
Cohesion: 0.08
Nodes (20): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+12 more)

### Community 10 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 11 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 12 - "test_porte_greffe.py + remplacement.py"
Cohesion: 0.10
Nodes (7): main(), plages(), valeurs(), aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 13 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 14 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 15 - "lagreentouch.py + lesjardinssereins.py"
Cohesion: 0.10
Nodes (13): _texte(), _texte(), _texte(), _contenant(), _lire_page(), _nb(), _nb_fiche(), _texte() (+5 more)

### Community 16 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 17 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 18 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 19 - "baisses.py + formatting.py"
Cohesion: 0.14
Nodes (13): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+5 more)

### Community 20 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 21 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 22 - "test_tronc_age.py"
Cohesion: 0.14
Nodes (5): ImportReleve, Chaine, lignes(), offre(), ScriptImport

### Community 23 - "lagreentouch.py"
Cohesion: 0.10
Nodes (9): Adaptateur, _assortiment(), _decor(), _format_titre(), _hauteur(), _moins_chere_par_decor(), _port(), _producteur() (+1 more)

### Community 24 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 25 - "bdd.py + extraire_lot.py"
Cohesion: 0.14
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+4 more)

### Community 26 - "aatreeshop.py"
Cohesion: 0.13
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 27 - "promessedefleurs.py"
Cohesion: 0.14
Nodes (7): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection()

### Community 28 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 29 - "test_rangements.py"
Cohesion: 0.15
Nodes (3): DoublonsArrivee, rang(), Rangements

### Community 30 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 31 - "arborescence.py"
Cohesion: 0.13
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, page_entiere(), taille_arbo()

### Community 32 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, autre_espece_nommee(), _fiches_validees(), _slug(), _texte()

### Community 33 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 34 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 35 - "aucoindufruit.py + meillandrichardier.py"
Cohesion: 0.18
Nodes (4): Adaptateur, _charge_next(), _objet(), Adaptateur

### Community 36 - "lapepinieredufruitier.py"
Cohesion: 0.18
Nodes (4): Adaptateur, distinguer_greffes(), _prix(), _texte()

### Community 37 - "run.py + http.py"
Cohesion: 0.14
Nodes (7): Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 38 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 39 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 40 - "test_type_quantite.py + test_zfarm.py"
Cohesion: 0.15
Nodes (5): quantite_de(), type_produit_de(), Quantite, TypeProduit, test_conditionnement_et_hauteur()

### Community 41 - "test_chutes.py"
Cohesion: 0.18
Nodes (3): offre(), Relevé, releve()

### Community 42 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 43 - "botanic.py"
Cohesion: 0.18
Nodes (3): Adaptateur, _hauteur(), _slug()

### Community 44 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 45 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 46 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "http.py + pepinieredelarz.py"
Cohesion: 0.18
Nodes (4): Adaptateur, _prix(), ClientPoli, pause_refus()

### Community 51 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _port(), _skus()

### Community 52 - "jabouin.py + lesjardinssereins.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _variete(), Adaptateur, Offre, Export

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 54 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 55 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.21
Nodes (4): Adaptateur, note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 57 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 59 - "plantesshopping.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _port(), _prix()

### Community 60 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 61 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.18
Nodes (9): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script (+1 more)

### Community 62 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 63 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.20
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 64 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 65 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 67 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 68 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 69 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 70 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 71 - "naudet.py"
Cohesion: 0.23
Nodes (5): _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 72 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 73 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 74 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 75 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 80 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 81 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 82 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 83 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 84 - "actualiser.yml + bilan_run.py"
Cohesion: 0.18
Nodes (8): env, BRANCHE, name, permissions, actions, contents, fusionner(), resumer()

### Community 85 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 88 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 89 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 91 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 93 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 94 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 95 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 96 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 97 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 98 - "corriger_offres.py"
Cohesion: 0.24
Nodes (4): corriger_releve(), lignes_arrivee(), plantes_relevees(), retirer_doublons_arrivee()

### Community 99 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 101 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 102 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 104 - "botanic.py + COORDINATION.md"
Cohesion: 0.24
Nodes (5): _attribut(), _contenant(), fournisseur(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 105 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 108 - "lejardindepascal.py"
Cohesion: 0.24
Nodes (4): forme_jdp(), hauteur_forme(), option_grisee(), _sans_zeros()

### Community 109 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 113 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 116 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 119 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 121 - "zfarm.py"
Cohesion: 0.33
Nodes (3): Adaptateur, hauteur_de(), _prix_api()

### Community 122 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 123 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 124 - "lapepinieredufruitier.py"
Cohesion: 0.29
Nodes (3): _format(), _hauteur(), _nom_greffe()

### Community 127 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 129 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 130 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 131 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 132 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 138 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 140 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 141 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 142 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 143 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 144 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 145 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 761 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `jabouin.py + lesjardinssereins.py` to `formatting.py + planfor.py`, `jardintropic.py + zfarm.py`, `arborescence.py`, `lejardindeau.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `test_porte_greffe.py + remplacement.py`, `lagreentouch.py + lesjardinssereins.py`, `plantandstories.py`, `pepinierejardinforet.py`, `test_tronc_age.py`, `lagreentouch.py`, `aatreeshop.py`, `promessedefleurs.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `aucoindufruit.py + meillandrichardier.py`, `lapepinieredufruitier.py`, `test_type_quantite.py + test_zfarm.py`, `test_chutes.py`, `asimine.py`, `botanic.py`, `gammvert.py`, `jardintropic.py`, `leaderplant.py`, `http.py + pepinieredelarz.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `serreodelices.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `naudet.py`, `rosesandreeve.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `test_filet_melanges.py + run.py`, `aquastore.py`, `bakker.py`, `croux.py`, `jardinerie.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `aromatiques.py`, `botanic.py + COORDINATION.md`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `lejardindepascal.py`, `mapepiniere.py`, `naudet.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `zfarm.py`, `SKILL.md`, `lapepinieredufruitier.py`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `test_porte_greffe_seul.py`, `arboriverse.py`, `asimine.py`?**
  _High betweenness centrality (0.175) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + planfor.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0694938440492476 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + pepinieredelarz.py` to `formatting.py + planfor.py`, `jardintropic.py + zfarm.py`, `arborescence.py`, `lejardindeau.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py + lesjardinssereins.py`, `plantandstories.py`, `pepinierejardinforet.py`, `lagreentouch.py`, `aatreeshop.py`, `promessedefleurs.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `aucoindufruit.py + meillandrichardier.py`, `lapepinieredufruitier.py`, `asimine.py`, `botanic.py`, `gammvert.py`, `jardintropic.py`, `leaderplant.py`, `georgesdelbard.py`, `jabouin.py + lesjardinssereins.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `serreodelices.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `naudet.py`, `rosesandreeve.py`, `verifier_couleurs.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `decrire_varietes.py`, `aquastore.py`, `bakker.py`, `croux.py`, `jardinerie.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `aromatiques.py`, `botanic.py + COORDINATION.md`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `lejardindepascal.py`, `mapepiniere.py`, `naudet.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `zfarm.py`, `SKILL.md`, `lapepinieredufruitier.py`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `arboriverse.py`, `asimine.py`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `jardintropic.py + zfarm.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0456540825285338 - nodes in this community are weakly interconnected._