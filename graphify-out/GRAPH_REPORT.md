# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 143 files · ~142,602 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2133 nodes · 6034 edges · 140 communities (108 shown, 32 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 415 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `68dcc35`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- promessedefleurs.py
- corriger_offres.py
- naudet.py + formatting.py
- test_planfor.py + test_pepinieredelajarine.py
- lots.py + test_porte_greffe.py
- etape.yml
- actualiser_mac.yml
- test_doublons_prix_b.py
- gammvert.py + pepinieredelajarine.py
- pepiniereauguste.py + test_pepiniereauguste.py
- jardintropic.py
- lagreentouch.py
- import_releve.js
- test_lagreentouch.py
- run.py + bdd.py
- pepinierejardinforet.py
- aatreeshop.py
- lapepinieredufruitier.py
- plantandstories.py
- test_plantandstories.py
- botanic.py
- matching.py + SKILL.md
- clorofila.py
- heijnen.py
- promessedefleurs.py
- test_jardintropic.py
- gaujard.py + resume.py
- pepinieredelajarine.py
- test_promessedefleurs.py
- alsagarden.py
- rayondeserre.py + lesjardinssereins.py
- pepinieresrouxel.py
- planfor.py
- jardindupicvert.py
- truffaut.py + leaderplant.py
- zfarm.py
- lejardindesgazelles.py
- actualiser.yml + bilan_run.py
- asimine.py
- attitudejardin.py
- baisses.py + DEMARRAGE.md
- DEMARRAGE.md + etape.yml
- etape.yml
- test_willemse_bakker.py
- arborescence.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- plantearomatique.py
- plantesshopping.py
- verdiagarden.py
- http.py + test_robots.py
- fermedesaintemarthe.py
- gammvert.py
- rosesandreeve.py
- serreodelices.py
- test_plantesavenue.py
- aromaticulture.py
- santonine.py
- DEMARRAGE.md + verdict_essai.py
- matching.py + DEMARRAGE.md
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- jabouin.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- test_refus_temporaire.py
- test_filet_melanges.py + run.py
- formatting.py + aquastore.py
- bakker.py
- foudebassin.py
- jardinnelumbo.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- willemse.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- croux.py
- gaujard.py
- naudet.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- http.py
- test_naudet.py
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- plantesavenue.py
- SKILL.md
- COORDINATION.md
- actualiser.yml
- README.md
- arboriverse.py
- leaderplant.py
- pepinieredelarz.py
- truffaut.py + botanic.py
- lagreentouch.py
- test_huchet.py + pepinieres_huchet.py
- DEMARRAGE.md + lot.sh
- doublons-prix-dp-b.md
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- gaujard.py
- willemse.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- vegetaleo.py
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
9. `Plante` - 62 edges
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
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py

## Import Cycles
- None detected.

## Communities (140 total, 32 thin omitted)

### Community 0 - "promessedefleurs.py"
Cohesion: 0.10
Nodes (5): _port(), _texte(), _donnees(), lire_collection(), ClientPoli

### Community 1 - "corriger_offres.py"
Cohesion: 0.05
Nodes (20): frais_port(), _frais_port(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Analyse, cle(), corriger_releve() (+12 more)

### Community 2 - "naudet.py + formatting.py"
Cohesion: 0.08
Nodes (19): _format(), _format(), _port(), _contenant(), _texte(), _contenant_page(), _degressifs(), _format_naudet() (+11 more)

### Community 3 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 4 - "lots.py + test_porte_greffe.py"
Cohesion: 0.09
Nodes (9): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Margaux (+1 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 8 - "gammvert.py + pepinieredelajarine.py"
Cohesion: 0.10
Nodes (7): _format(), _contenant(), _format(), _format(), forme(), noter_references(), InterditParRobots

### Community 9 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 10 - "jardintropic.py"
Cohesion: 0.08
Nodes (12): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+4 more)

### Community 11 - "lagreentouch.py"
Cohesion: 0.09
Nodes (12): Adaptateur, _assortiment(), _decor(), _format_titre(), _hauteur(), _lire_page(), _nb(), _nb_fiche() (+4 more)

### Community 12 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 13 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 14 - "run.py + bdd.py"
Cohesion: 0.12
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), _adaptateurs(), ecrire_fiche_releve() (+4 more)

### Community 15 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 16 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 17 - "lapepinieredufruitier.py"
Cohesion: 0.12
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 18 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 19 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 20 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 21 - "matching.py + SKILL.md"
Cohesion: 0.13
Nodes (14): 3. Écrire l'adaptateur, candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange(), hors_plante() (+6 more)

### Community 22 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 23 - "heijnen.py"
Cohesion: 0.13
Nodes (9): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+1 more)

### Community 24 - "promessedefleurs.py"
Cohesion: 0.12
Nodes (7): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc()

### Community 25 - "test_jardintropic.py"
Cohesion: 0.19
Nodes (6): Fiche, fiche(), Kits, Lots, Melanges, plante()

### Community 26 - "gaujard.py + resume.py"
Cohesion: 0.13
Nodes (11): _format(), _hauteur(), lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire() (+3 more)

### Community 27 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 28 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 29 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 30 - "rayondeserre.py + lesjardinssereins.py"
Cohesion: 0.18
Nodes (6): ligne(), Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 31 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 32 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 33 - "jardindupicvert.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _contenant(), _forme(), _slug(), _texte()

### Community 34 - "truffaut.py + leaderplant.py"
Cohesion: 0.18
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 35 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 36 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 37 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (11): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur) (+3 more)

### Community 38 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 39 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 40 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 41 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.17
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 42 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 43 - "test_willemse_bakker.py"
Cohesion: 0.22
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 44 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 45 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 46 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 47 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 48 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 49 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 51 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 52 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 53 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 54 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 55 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 56 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 57 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 58 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 60 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 61 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 62 - "matching.py + DEMARRAGE.md"
Cohesion: 0.21
Nodes (8): autre_espece(), _distance(), especes_bdd(), latin_approche(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 63 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 64 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 66 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 67 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 68 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 69 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 70 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 72 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 73 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 74 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 75 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 77 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 78 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 79 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 80 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 82 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 83 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 84 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 85 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 86 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 87 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 88 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 89 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 91 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 96 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 97 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 99 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 102 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 105 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 106 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 107 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 108 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 109 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 110 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 111 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 114 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 117 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 118 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 119 - "doublons-prix-dp-b.md"
Cohesion: 0.33
Nodes (5): Choix faits, Par pépinière, Pour le lot dp-a : circonférence et âge, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 120 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 121 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 126 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 127 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 128 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 129 - "actualiser.yml"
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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 666 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + lesjardinssereins.py` to `promessedefleurs.py`, `naudet.py + formatting.py`, `lots.py + test_porte_greffe.py`, `gammvert.py + pepinieredelajarine.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `matching.py + SKILL.md`, `clorofila.py`, `heijnen.py`, `promessedefleurs.py`, `pepinieredelajarine.py`, `alsagarden.py`, `pepinieresrouxel.py`, `planfor.py`, `jardindupicvert.py`, `truffaut.py + leaderplant.py`, `zfarm.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `santonine.py`, `aquastore.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `formatting.py + aquastore.py`, `bakker.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `gaujard.py`, `naudet.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `plantesavenue.py`, `arboriverse.py`, `leaderplant.py`, `pepinieredelarz.py`, `truffaut.py + botanic.py`, `lagreentouch.py`, `lesjardinsdhautiere.py + pepinieres_huchet.py`, `gaujard.py`, `willemse.py`?**
  _High betweenness centrality (0.187) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `promessedefleurs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09971988795518208 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `promessedefleurs.py` to `naudet.py + formatting.py`, `gammvert.py + pepinieredelajarine.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `matching.py + SKILL.md`, `clorofila.py`, `heijnen.py`, `promessedefleurs.py`, `pepinieredelajarine.py`, `alsagarden.py`, `rayondeserre.py + lesjardinssereins.py`, `pepinieresrouxel.py`, `planfor.py`, `jardindupicvert.py`, `truffaut.py + leaderplant.py`, `zfarm.py`, `lejardindesgazelles.py`, `asimine.py`, `attitudejardin.py`, `arborescence.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `plantearomatique.py`, `plantesshopping.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `santonine.py`, `aquastore.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `formatting.py + aquastore.py`, `bakker.py`, `foudebassin.py`, `jardinnelumbo.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `willemse.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `gaujard.py`, `naudet.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `http.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `plantesavenue.py`, `arboriverse.py`, `leaderplant.py`, `pepinieredelarz.py`, `truffaut.py + botanic.py`, `lagreentouch.py`, `lesjardinsdhautiere.py + pepinieres_huchet.py`, `gaujard.py`, `willemse.py`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `corriger_offres.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05267778753292362 - nodes in this community are weakly interconnected._