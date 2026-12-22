# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 126 files · ~132,814 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2076 nodes · 5917 edges · 131 communities (103 shown, 28 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 415 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6e043e7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + plantesavenue.py
- plantearomatique.py
- corriger_offres.py + notions.py
- lots.py + test_porte_greffe.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- http.py
- arborescence.py + gaujard.py
- actualiser_mac.yml
- bdd.py
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- lagreentouch.py
- pepiniereauguste.py + test_pepiniereauguste.py
- baisses.py + run.py
- import_releve.js
- test_refus_temporaire.py + http.py
- test_lagreentouch.py
- senteursduquercy.py + pentyfruits.py
- test_plantandstories.py
- pepinierejardinforet.py
- aatreeshop.py
- plantandstories.py
- botanic.py
- matching.py + SKILL.md
- alsagarden.py
- clorofila.py
- test_jardintropic.py
- formatting.py + bakker.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- truffaut.py + lamaisondubananier.py
- pepinieresrouxel.py
- planfor.py
- promessedefleurs.py
- SKILL.md + DEMARRAGE.md
- naudet.py + leaderplant.py
- promofleur.py + meillandrichardier.py
- zfarm.py
- test_promessedefleurs.py
- arboriverse.py + http.py
- lafermedemargaux.py
- naudet.py
- DEMARRAGE.md + etape.yml
- asimine.py
- attitudejardin.py
- heijnen.py
- actualiser.yml + bilan_run.py
- etape.yml
- test_willemse_bakker.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- plantearomatique.py
- DEMARRAGE.md + lot.sh
- fermedesaintemarthe.py
- gammvert.py
- jabouin.py
- rosesandreeve.py
- serreodelices.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- test_autre_espece.py
- aquastore.py
- gaujard.py
- leaderplant.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- test_filet_melanges.py + run.py
- test_est_ecarte.py
- bakker.py
- croux.py
- hippuris.py
- jardinnelumbo.py
- mapepiniere.py
- plantesshopping.py
- ripaud.py
- willemse.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- test_zfarm.py + test_type_quantite.py
- test_naudet.py
- foudebassin.py
- rayondeserre.py
- actualiser.yml
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- pepinieres_huchet.py
- arborescence.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
- gammvert.py
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- asimine.py
- lapepinieredufruitier.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- aromatiques.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 282 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 65 edges
9. `forme()` - 62 edges
10. `Plante` - 60 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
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

## Communities (131 total, 28 thin omitted)

### Community 0 - "formatting.py + plantesavenue.py"
Cohesion: 0.09
Nodes (17): _format(), _port(), _texte(), _format(), _hauteur(), _format(), _format(), _contenant() (+9 more)

### Community 2 - "corriger_offres.py + notions.py"
Cohesion: 0.07
Nodes (11): Analyse, cle(), corriger_releve(), norm(), nom_du_groupe(), charger(), empreinte(), _formes() (+3 more)

### Community 3 - "lots.py + test_porte_greffe.py"
Cohesion: 0.08
Nodes (9): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Margaux (+1 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 7 - "arborescence.py + gaujard.py"
Cohesion: 0.06
Nodes (21): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _hauteur(), _format(), lire_fiche() (+13 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "bdd.py"
Cohesion: 0.10
Nodes (14): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+6 more)

### Community 10 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 11 - "jardintropic.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 12 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 13 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 14 - "baisses.py + run.py"
Cohesion: 0.11
Nodes (15): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+7 more)

### Community 15 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 16 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 17 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 18 - "senteursduquercy.py + pentyfruits.py"
Cohesion: 0.14
Nodes (7): Adaptateur, Adaptateur, _texte(), Adaptateur, _texte(), Offre, Export

### Community 19 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 20 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 21 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 22 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 23 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 24 - "matching.py + SKILL.md"
Cohesion: 0.13
Nodes (14): 3. Écrire l'adaptateur, candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange(), hors_plante() (+6 more)

### Community 25 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 26 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 27 - "test_jardintropic.py"
Cohesion: 0.19
Nodes (6): Fiche, fiche(), Kits, Lots, Melanges, plante()

### Community 28 - "formatting.py + bakker.py"
Cohesion: 0.12
Nodes (6): _format(), _format(), _fr(), _nombre(), noter_references(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 29 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 30 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 31 - "truffaut.py + lamaisondubananier.py"
Cohesion: 0.16
Nodes (5): _texte(), lire_collection(), Adaptateur, _port(), _texte()

### Community 32 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 33 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 34 - "promessedefleurs.py"
Cohesion: 0.13
Nodes (6): Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc()

### Community 35 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.12
Nodes (16): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026) (+8 more)

### Community 36 - "naudet.py + leaderplant.py"
Cohesion: 0.14
Nodes (6): _port(), _port(), _degressifs(), _lot_naudet(), _port(), prix_fr()

### Community 37 - "promofleur.py + meillandrichardier.py"
Cohesion: 0.19
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 38 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 39 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 40 - "arboriverse.py + http.py"
Cohesion: 0.17
Nodes (4): Adaptateur, _texte(), ClientPoli, pause_refus()

### Community 41 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 42 - "naudet.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _contenant_page(), _format_naudet(), _txt()

### Community 43 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 44 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 45 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 46 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 47 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (12): env, BRANCHE, name, on, schedule, permissions, actions, contents (+4 more)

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

### Community 54 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.17
Nodes (10): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76 (+2 more)

### Community 55 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 56 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 57 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 58 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 59 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 60 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 62 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 63 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 64 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 65 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 66 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 67 - "matching.py + DEMARRAGE.md"
Cohesion: 0.21
Nodes (8): autre_espece(), _distance(), especes_bdd(), latin_approche(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 68 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 69 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 70 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 72 - "leaderplant.py"
Cohesion: 0.26
Nodes (3): Adaptateur, ligne(), _texte()

### Community 73 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 74 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 76 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 78 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 80 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 81 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 83 - "plantesshopping.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 85 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 86 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 87 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 88 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 89 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 90 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 91 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 93 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 95 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 96 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 100 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 101 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 102 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 103 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 104 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 105 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 106 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 107 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 110 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 111 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 112 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 117 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 118 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 119 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 120 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 123 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 124 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 647 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `senteursduquercy.py + pentyfruits.py` to `formatting.py + plantesavenue.py`, `plantearomatique.py`, `lots.py + test_porte_greffe.py`, `http.py`, `arborescence.py + gaujard.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `matching.py + SKILL.md`, `alsagarden.py`, `clorofila.py`, `formatting.py + bakker.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `truffaut.py + lamaisondubananier.py`, `pepinieresrouxel.py`, `planfor.py`, `promessedefleurs.py`, `naudet.py + leaderplant.py`, `promofleur.py + meillandrichardier.py`, `zfarm.py`, `arboriverse.py + http.py`, `lafermedemargaux.py`, `naudet.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `plantearomatique.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `leaderplant.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `bakker.py`, `croux.py`, `hippuris.py`, `jardinnelumbo.py`, `mapepiniere.py`, `plantesshopping.py`, `ripaud.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `foudebassin.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`, `pepinieres_huchet.py`, `arborescence.py`, `gammvert.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09267793138760881 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `arboriverse.py + http.py` to `formatting.py + plantesavenue.py`, `plantearomatique.py`, `http.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `senteursduquercy.py + pentyfruits.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `botanic.py`, `matching.py + SKILL.md`, `alsagarden.py`, `clorofila.py`, `formatting.py + bakker.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `truffaut.py + lamaisondubananier.py`, `pepinieresrouxel.py`, `planfor.py`, `promessedefleurs.py`, `naudet.py + leaderplant.py`, `promofleur.py + meillandrichardier.py`, `zfarm.py`, `lafermedemargaux.py`, `naudet.py`, `asimine.py`, `attitudejardin.py`, `heijnen.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `plantearomatique.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `leaderplant.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `bakker.py`, `croux.py`, `hippuris.py`, `jardinnelumbo.py`, `mapepiniere.py`, `plantesshopping.py`, `ripaud.py`, `willemse.py`, `decrire_varietes.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `foudebassin.py`, `rayondeserre.py`, `plantesavenue.py`, `pepinieredelarz.py`, `pepinieres_huchet.py`, `arborescence.py`, `gammvert.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `plantearomatique.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11591836734693878 - nodes in this community are weakly interconnected._