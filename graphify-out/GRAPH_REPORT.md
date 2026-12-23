# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 129 files · ~135,315 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2151 nodes · 6074 edges · 125 communities (107 shown, 18 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 420 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `23f5fb8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + decrire_varietes.py
- promessedefleurs.py + bakker.py
- corriger_offres.py
- test_planfor.py + test_pepinieredelajarine.py
- bdd.py
- etape.yml
- test_naudet.py + lots.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- lagreentouch.py
- jardintropic.py
- import_releve.js
- test_lagreentouch.py
- test_plantandstories.py
- pepinierejardinforet.py
- chutes.py + test_chutes.py
- aatreeshop.py
- plantandstories.py
- test_arborescence.py
- botanic.py
- alsagarden.py
- arborescence.py
- clorofila.py
- lapepinieredufruitier.py
- truffaut.py + mapepiniere.py
- pepinieredelajarine.py
- test_promessedefleurs.py
- arboriverse.py + lesjardinssereins.py
- asimine.py + gaujard.py
- naudet.py
- pepinieresrouxel.py
- planfor.py
- lejardindesgazelles.py
- asimine.py
- attitudejardin.py
- heijnen.py
- leaderplant.py
- plantearomatique.py
- baisses.py + DEMARRAGE.md
- run.py + export.py
- etape.yml
- test_willemse_bakker.py
- aucoindufruit.py
- georgesdelbard.py
- lafermedemargaux.py
- lamaisondubananier.py
- rosesandreeve.py
- verdiagarden.py
- http.py + test_robots.py
- test_attitudejardin.py
- fermedesaintemarthe.py
- gammvert.py
- plantesavenue.py
- serreodelices.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- jardinecologique.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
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
- lejardindepascal.py
- lesjardinsdhautiere.py
- actualiser.yml
- etape.yml + actualiser.sh
- test_refus_temporaire.py
- test_filet_melanges.py + run.py
- test_jardintropic.py
- test_porte_greffe.py
- foudebassin.py
- hippuris.py
- jardinnelumbo.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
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
- DEMARRAGE.md + lot.sh
- meillandrichardier.py
- rayondeserre.py
- SKILL.md
- test_chutes.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- test_chutes.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- test_import_releve.py
- DEMARRAGE.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 284 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 65 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `3. Écrire l'adaptateur` --references--> `latin_sur_fiche()`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/matching.py

## Import Cycles
- None detected.

## Communities (125 total, 18 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (30): _format(), _format(), _port(), _contenant(), _port(), _contenant(), _format(), _texte() (+22 more)

### Community 1 - "matching.py + decrire_varietes.py"
Cohesion: 0.06
Nodes (34): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+26 more)

### Community 2 - "promessedefleurs.py + bakker.py"
Cohesion: 0.05
Nodes (17): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes() (+9 more)

### Community 3 - "corriger_offres.py"
Cohesion: 0.07
Nodes (12): Analyse, cle(), corriger_releve(), lire(), norm(), nom_du_groupe(), charger(), empreinte() (+4 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 5 - "bdd.py"
Cohesion: 0.08
Nodes (18): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+10 more)

### Community 6 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 7 - "test_naudet.py + lots.py"
Cohesion: 0.09
Nodes (9): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Kits, Naudet (+1 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 10 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 11 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 12 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 13 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 14 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 15 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 16 - "chutes.py + test_chutes.py"
Cohesion: 0.11
Nodes (9): acceptee_depuis(), Chute, compter(), est_offre(), juger(), precedents(), garde_chute(), VraisReleves (+1 more)

### Community 17 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 18 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 19 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 20 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 21 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 22 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 23 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 24 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 25 - "truffaut.py + mapepiniere.py"
Cohesion: 0.16
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 26 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 27 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 28 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.18
Nodes (7): Adaptateur, _texte(), Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 29 - "asimine.py + gaujard.py"
Cohesion: 0.13
Nodes (11): _format(), _hauteur(), lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire() (+3 more)

### Community 30 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _format_naudet(), _lot_naudet(), _txt()

### Community 31 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 32 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 33 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 34 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 35 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 36 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 37 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 38 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 39 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 40 - "run.py + export.py"
Cohesion: 0.17
Nodes (7): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur()

### Community 41 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 42 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 43 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 44 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 45 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 46 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 47 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 48 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 49 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 50 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 51 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 52 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 53 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 54 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 55 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 57 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 58 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 59 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 60 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 61 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 62 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 63 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 64 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 65 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 67 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 68 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 70 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 71 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 72 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 73 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 75 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 76 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 77 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 78 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 79 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 80 - "test_porte_greffe.py"
Cohesion: 0.24
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 81 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 82 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 83 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 86 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 87 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 88 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 89 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 90 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 91 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 92 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 93 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 96 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 97 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 100 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 103 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 104 - "test_chutes.py"
Cohesion: 0.31
Nodes (3): offre(), Relevé, releve()

### Community 105 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 106 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 107 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 108 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 110 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 111 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 113 - "DEMARRAGE.md"
Cohesion: 0.60
Nodes (4): Actualisation automatique (prix, stocks), sans Claude, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 114 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 115 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 116 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 117 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 118 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 119 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 673 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py`, `promessedefleurs.py + bakker.py`, `bdd.py`, `test_naudet.py + lots.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `lapepinieredufruitier.py`, `truffaut.py + mapepiniere.py`, `pepinieredelajarine.py`, `naudet.py`, `pepinieresrouxel.py`, `planfor.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `aucoindufruit.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `plantesavenue.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `jardinecologique.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `meillandrichardier.py`, `rayondeserre.py`, `SKILL.md`, `test_chutes.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05891546294103718 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `formatting.py` to `matching.py + decrire_varietes.py`, `promessedefleurs.py + bakker.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `jardintropic.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `alsagarden.py`, `arborescence.py`, `clorofila.py`, `lapepinieredufruitier.py`, `truffaut.py + mapepiniere.py`, `pepinieredelajarine.py`, `arboriverse.py + lesjardinssereins.py`, `naudet.py`, `pepinieresrouxel.py`, `planfor.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `aucoindufruit.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `rosesandreeve.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `plantesavenue.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `jardinecologique.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `http.py`, `meillandrichardier.py`, `rayondeserre.py`, `SKILL.md`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + decrire_varietes.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05565638233514821 - nodes in this community are weakly interconnected._