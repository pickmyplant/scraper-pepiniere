# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 140 files · ~149,594 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2417 nodes · 6660 edges · 144 communities (106 shown, 38 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1886c63`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lejardindepascal.py + formatting.py
- http.py + arborescence.py
- matching.py + decrire_varietes.py
- lots.py
- verifier_couleurs.py + couleurs.py
- corriger_offres.py + notions.py
- test_chutes.py + chutes.py
- run.py + bdd.py
- arborescence.py + lejardindesgazelles.py
- jardintropic.py + jabouin.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- plantearomatique.py + rosesandreeve.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- lejardindeau.py + heijnen.py
- formatting.py + pentyfruits.py
- http.py + test_refus_temporaire.py
- test_couleurs.py
- import_releve.js
- lagreentouch.py
- test_lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- planfor.py + botanic.py
- test_plantandstories.py
- promessedefleurs.py
- truffaut.py + meillandrichardier.py
- test_arborescence.py
- clorofila.py
- plantandstories.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- alsagarden.py
- botanic.py
- lagreentouch.py + lesjardinssereins.py
- naudet.py
- pepinieredelajarine.py
- arboriverse.py + jabouin.py
- test_promessedefleurs.py
- extraire_lot.py
- asimine.py
- gammvert.py
- jardintropic.py
- leaderplant.py
- pepinieres_huchet.py + test_huchet.py
- DEMARRAGE.md + etape.yml
- etape.yml
- test_tronc_age.py
- test_willemse_bakker.py
- georgesdelbard.py
- lafermedemargaux.py
- lamaisondubananier.py
- pepinieresrouxel.py
- baisses.py
- test_rangements.py
- attitudejardin.py
- aucoindufruit.py
- heijnen.py
- serreodelices.py
- formatting.py + DEMARRAGE.md
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardinecologique.py
- plantesshopping.py
- santonine.py
- zfarm.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- test_jardintropic.py
- bakker.py
- croux.py
- promofleur.py
- willemse.py
- COORDINATION.md
- DEMARRAGE.md + resume.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- foudebassin.py
- jardinnelumbo.py
- lejardindepascal.py
- mapepiniere.py
- planfor.py
- rouepepinieres.py
- senteursduquercy.py
- formatting.py + test_tronc_age.py
- test_zfarm.py + test_type_quantite.py
- test_naudet.py
- test_rangements.py
- pepinieredelajarine.py + gammvert.py
- hippuris.py
- pepinieredesfruitiers.py
- SKILL.md
- DEMARRAGE.md + publier.sh
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- lejardindeau.py
- pentyfruits.py
- plantesavenue.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- actualiser.yml
- test_autre_genre.py
- asimine.py
- lapepinieredufruitier.py
- actualiser.yml
- bilan_run.py
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- test_jardintropic.py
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

## Communities (144 total, 38 thin omitted)

### Community 0 - "lejardindepascal.py + formatting.py"
Cohesion: 0.06
Nodes (26): _format(), _texte(), _port(), contenant_pv(), forme_pv(), _texte(), forme_jdp(), hauteur_forme() (+18 more)

### Community 1 - "http.py + arborescence.py"
Cohesion: 0.09
Nodes (9): _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), ClientPoli (+1 more)

### Community 2 - "matching.py + decrire_varietes.py"
Cohesion: 0.05
Nodes (37): _apres(), autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), cultivar_cite(), _distance() (+29 more)

### Community 3 - "lots.py"
Cohesion: 0.08
Nodes (9): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), retirer_doublons_arrivee(), verdict() (+1 more)

### Community 4 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.06
Nodes (26): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+18 more)

### Community 5 - "corriger_offres.py + notions.py"
Cohesion: 0.07
Nodes (11): Analyse, cle(), norm(), k(), nom_du_groupe(), charger(), empreinte(), _formes() (+3 more)

### Community 6 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 7 - "run.py + bdd.py"
Cohesion: 0.06
Nodes (18): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), _liste(), acceptee_depuis(), precedents(), ecrire_tsv() (+10 more)

### Community 8 - "arborescence.py + lejardindesgazelles.py"
Cohesion: 0.06
Nodes (15): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), Adaptateur (+7 more)

### Community 9 - "jardintropic.py + jabouin.py"
Cohesion: 0.08
Nodes (21): _format(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte() (+13 more)

### Community 10 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 11 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 12 - "plantearomatique.py + rosesandreeve.py"
Cohesion: 0.08
Nodes (9): Adaptateur, _texte(), Adaptateur, _nombre(), _texte(), Adaptateur, _formats(), _rosa() (+1 more)

### Community 13 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 15 - "lejardindeau.py + heijnen.py"
Cohesion: 0.10
Nodes (9): _texte(), _texte(), _hauteur(), _jsonld(), _lire_format(), _produit_ld(), _texte(), _donnees() (+1 more)

### Community 16 - "formatting.py + pentyfruits.py"
Cohesion: 0.08
Nodes (14): _format(), _contenant(), _texte(), _contenant(), _fmt_contenant(), _texte(), _contenant(), _texte() (+6 more)

### Community 17 - "http.py + test_refus_temporaire.py"
Cohesion: 0.10
Nodes (16): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes() (+8 more)

### Community 18 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 19 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 20 - "lagreentouch.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _assortiment(), _decor(), _format_titre(), _hauteur(), _moins_chere_par_decor(), _nb(), _nb_fiche() (+3 more)

### Community 21 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 22 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 23 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 24 - "planfor.py + botanic.py"
Cohesion: 0.12
Nodes (11): _attribut(), _contenant(), _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _port() (+3 more)

### Community 25 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 26 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 27 - "truffaut.py + meillandrichardier.py"
Cohesion: 0.13
Nodes (4): Adaptateur, Adaptateur, _prix(), Adaptateur

### Community 28 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 29 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 30 - "plantandstories.py"
Cohesion: 0.12
Nodes (9): Adaptateur, _autre_fiche(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb() (+1 more)

### Community 31 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 32 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 33 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 34 - "botanic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, fournisseur(), _hauteur(), _slug(), _texte()

### Community 35 - "lagreentouch.py + lesjardinssereins.py"
Cohesion: 0.15
Nodes (7): _texte(), _contenant(), _lire_page(), _texte(), _lire(), _texte(), _texte()

### Community 36 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 37 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 38 - "arboriverse.py + jabouin.py"
Cohesion: 0.20
Nodes (5): Adaptateur, Adaptateur, _variete(), Adaptateur, Offre

### Community 39 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 40 - "extraire_lot.py"
Cohesion: 0.18
Nodes (9): lire_varietes(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), lire(), ecrire_especes(), main(), num() (+1 more)

### Community 41 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 42 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 43 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 44 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 45 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _nombre(), note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 46 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Nouvelle pépinière, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+4 more)

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _port(), _skus()

### Community 51 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 52 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 53 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 54 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 56 - "attitudejardin.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _hauteur(), _prix(), _sans_supplement()

### Community 57 - "aucoindufruit.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _objet()

### Community 58 - "heijnen.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _n(), _prop(), _slug()

### Community 59 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 60 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (8): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 61 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 62 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 64 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 65 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 66 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 67 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 68 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 69 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 70 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 72 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 76 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 77 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 78 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 79 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 80 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 83 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 84 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 85 - "DEMARRAGE.md + resume.py"
Cohesion: 0.22
Nodes (7): Actualisation automatique (prix, stocks), sans Claude, Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres), lire(), main()

### Community 86 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 87 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 88 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 90 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 93 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 96 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "formatting.py + test_tronc_age.py"
Cohesion: 0.27
Nodes (4): age_de(), circonference_de(), _segments(), Lecture

### Community 99 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 103 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 105 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 106 - "DEMARRAGE.md + publier.sh"
Cohesion: 0.25
Nodes (5): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, publier.sh script

### Community 107 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 108 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 111 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 113 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 114 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 115 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 116 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 119 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 123 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 124 - "bilan_run.py"
Cohesion: 0.40
Nodes (3): ecrire(), fusionner(), resumer()

### Community 125 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 128 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 129 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 130 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 131 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 132 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 133 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 765 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **38 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + jabouin.py` to `lejardindepascal.py + formatting.py`, `http.py + arborescence.py`, `lots.py`, `test_chutes.py + chutes.py`, `run.py + bdd.py`, `arborescence.py + lejardindesgazelles.py`, `jardintropic.py + jabouin.py`, `plantearomatique.py + rosesandreeve.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lejardindeau.py + heijnen.py`, `formatting.py + pentyfruits.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `planfor.py + botanic.py`, `promessedefleurs.py`, `truffaut.py + meillandrichardier.py`, `clorofila.py`, `plantandstories.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `botanic.py`, `lagreentouch.py + lesjardinssereins.py`, `naudet.py`, `pepinieredelajarine.py`, `asimine.py`, `gammvert.py`, `jardintropic.py`, `leaderplant.py`, `pepinieres_huchet.py + test_huchet.py`, `test_tronc_age.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `attitudejardin.py`, `aucoindufruit.py`, `heijnen.py`, `serreodelices.py`, `formatting.py + DEMARRAGE.md`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `plantesshopping.py`, `santonine.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `vegetaleo.py`, `verdiagarden.py`, `bakker.py`, `croux.py`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `pepinieredelajarine.py + gammvert.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `SKILL.md`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.177) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lejardindepascal.py + formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.059466848940533154 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + arborescence.py` to `lejardindepascal.py + formatting.py`, `matching.py + decrire_varietes.py`, `verifier_couleurs.py + couleurs.py`, `arborescence.py + lejardindesgazelles.py`, `jardintropic.py + jabouin.py`, `plantearomatique.py + rosesandreeve.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lejardindeau.py + heijnen.py`, `formatting.py + pentyfruits.py`, `http.py + test_refus_temporaire.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `planfor.py + botanic.py`, `promessedefleurs.py`, `truffaut.py + meillandrichardier.py`, `clorofila.py`, `plantandstories.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `botanic.py`, `lagreentouch.py + lesjardinssereins.py`, `naudet.py`, `pepinieredelajarine.py`, `arboriverse.py + jabouin.py`, `asimine.py`, `gammvert.py`, `jardintropic.py`, `leaderplant.py`, `pepinieres_huchet.py + test_huchet.py`, `georgesdelbard.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `attitudejardin.py`, `aucoindufruit.py`, `heijnen.py`, `serreodelices.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `plantesshopping.py`, `santonine.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `vegetaleo.py`, `verdiagarden.py`, `bakker.py`, `croux.py`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `pepinieredelajarine.py + gammvert.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `SKILL.md`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `rayondeserre.py`, `asimine.py`, `lapepinieredufruitier.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `http.py + arborescence.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09497964721845319 - nodes in this community are weakly interconnected._