# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 127 files · ~134,613 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2106 nodes · 5987 edges · 126 communities (99 shown, 27 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 415 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fe52acc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- jardintropic.py
- formatting.py + jardindupicvert.py
- arborescence.py + jardintropic.py
- lots.py + test_type_quantite.py
- lejardindesgazelles.py + plantesshopping.py
- matching.py + DEMARRAGE.md
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- actualiser_mac.yml
- formatting.py
- lagreentouch.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_jardintropic.py
- bdd.py + extraire_lot.py
- notions.py
- import_releve.js
- leaderplant.py + jardinnelumbo.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- corriger_offres.py
- aatreeshop.py
- hippuris.py + lesjardinssereins.py
- plantandstories.py
- test_plantandstories.py
- zfarm.py + test_zfarm.py
- alsagarden.py
- botanic.py
- clorofila.py
- naudet.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- run.py + test_import_releve.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- COORDINATION.md
- promessedefleurs.py + bakker.py
- asimine.py
- attitudejardin.py
- planfor.py + botanic.py
- heijnen.py
- jardintropic.py
- plantearomatique.py
- etape.yml
- test_willemse_bakker.py
- arboriverse.py + http.py
- jardinecologique.py
- lafermedemargaux.py
- pepinieresrouxel.py
- rosesandreeve.py
- baisses.py
- test_attitudejardin.py
- truffaut.py + georgesdelbard.py
- fermedesaintemarthe.py
- gammvert.py
- plantesavenue.py
- serreodelices.py
- test_plantesavenue.py
- arborescence.py + truffaut.py
- aromaticulture.py
- aucoindufruit.py
- georgesdelbard.py
- jardindupicvert.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- gaujard.py
- jabouin.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- test_filet_melanges.py + run.py
- croux.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- PASSATION.md
- test_clorofila.py
- aromatiques.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- planfor.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- etape.yml + actualiser.sh
- test_naudet.py
- foudebassin.py
- rayondeserre.py
- test_lapepinieredufruitier.py
- bakker.py
- willemse.py
- SKILL.md
- actualiser.yml
- README.md
- meillandrichardier.py
- pepinieredelarz.py
- promessedefleurs.py
- DEMARRAGE.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_porte_greffe.py
- gammvert.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_lagreentouch.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 282 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 67 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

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

## Communities (126 total, 27 thin omitted)

### Community 1 - "formatting.py + jardindupicvert.py"
Cohesion: 0.07
Nodes (24): _format(), _format(), contenant_pv(), forme_pv(), _format(), _format_option(), _format_titre(), _format() (+16 more)

### Community 2 - "arborescence.py + jardintropic.py"
Cohesion: 0.04
Nodes (28): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), _format(), _hauteur(), hauteur_taille() (+20 more)

### Community 3 - "lots.py + test_type_quantite.py"
Cohesion: 0.07
Nodes (11): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Margaux (+3 more)

### Community 4 - "lejardindesgazelles.py + plantesshopping.py"
Cohesion: 0.06
Nodes (15): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+7 more)

### Community 5 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (29): 3. Écrire l'adaptateur, _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee() (+21 more)

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 7 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "formatting.py"
Cohesion: 0.12
Nodes (3): _texte(), _fr(), _nombre()

### Community 10 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 12 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 13 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (15): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+7 more)

### Community 14 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 15 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 16 - "leaderplant.py + jardinnelumbo.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _prix(), _texte(), Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 17 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 18 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 19 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 20 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 21 - "hippuris.py + lesjardinssereins.py"
Cohesion: 0.14
Nodes (9): Adaptateur, nom_corrige(), _texte(), Adaptateur, offre(), frais_port(), _frais_port(), Offre (+1 more)

### Community 22 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 23 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 24 - "zfarm.py + test_zfarm.py"
Cohesion: 0.15
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 25 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 26 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _attribut(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 27 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 28 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 29 - "test_lagreentouch.py"
Cohesion: 0.16
Nodes (6): adaptateur(), analyse(), CachePot, Lots, Page, produit()

### Community 30 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 31 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 32 - "run.py + test_import_releve.py"
Cohesion: 0.13
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur(), ImportReleve

### Community 33 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 34 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 35 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 36 - "promessedefleurs.py + bakker.py"
Cohesion: 0.14
Nodes (6): _format(), _fiches_validees(), lire_collection(), quantite_de(), type_produit_de(), test_conditionnement_et_hauteur()

### Community 37 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 38 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 39 - "planfor.py + botanic.py"
Cohesion: 0.16
Nodes (7): _contenant(), _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 40 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 41 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 42 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 43 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 44 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 45 - "arboriverse.py + http.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _texte(), ClientPoli, pause_refus()

### Community 46 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 47 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 48 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 49 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 50 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 51 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 52 - "truffaut.py + georgesdelbard.py"
Cohesion: 0.19
Nodes (6): _port(), _port(), _skus(), _port(), _texte(), prix_fr()

### Community 53 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 54 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 55 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 56 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 57 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 60 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 61 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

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

### Community 67 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 68 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 69 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 71 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 73 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 74 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 75 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 77 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 78 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 79 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 82 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 84 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 85 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 86 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 87 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 89 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 91 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 93 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 95 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 96 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 100 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 103 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 104 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 105 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 107 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 109 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 110 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 111 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 112 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 115 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 116 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 117 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 118 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 119 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 120 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 656 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `hippuris.py + lesjardinssereins.py` to `jardintropic.py`, `formatting.py + jardindupicvert.py`, `arborescence.py + jardintropic.py`, `lots.py + test_type_quantite.py`, `lejardindesgazelles.py + plantesshopping.py`, `matching.py + DEMARRAGE.md`, `formatting.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `leaderplant.py + jardinnelumbo.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `zfarm.py + test_zfarm.py`, `alsagarden.py`, `botanic.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `promessedefleurs.py + bakker.py`, `asimine.py`, `attitudejardin.py`, `planfor.py + botanic.py`, `heijnen.py`, `jardintropic.py`, `plantearomatique.py`, `arboriverse.py + http.py`, `jardinecologique.py`, `lafermedemargaux.py`, `pepinieresrouxel.py`, `rosesandreeve.py`, `truffaut.py + georgesdelbard.py`, `fermedesaintemarthe.py`, `gammvert.py`, `plantesavenue.py`, `serreodelices.py`, `arborescence.py + truffaut.py`, `aromaticulture.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `test_filet_melanges.py + run.py`, `croux.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `foudebassin.py`, `rayondeserre.py`, `bakker.py`, `willemse.py`, `meillandrichardier.py`, `pepinieredelarz.py`, `promessedefleurs.py`, `gammvert.py`?**
  _High betweenness centrality (0.180) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `jardintropic.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0907563025210084 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `arboriverse.py + http.py` to `jardintropic.py`, `formatting.py + jardindupicvert.py`, `lejardindesgazelles.py + plantesshopping.py`, `matching.py + DEMARRAGE.md`, `formatting.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `leaderplant.py + jardinnelumbo.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `hippuris.py + lesjardinssereins.py`, `plantandstories.py`, `zfarm.py + test_zfarm.py`, `alsagarden.py`, `botanic.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `promessedefleurs.py + bakker.py`, `asimine.py`, `attitudejardin.py`, `planfor.py + botanic.py`, `heijnen.py`, `jardintropic.py`, `plantearomatique.py`, `jardinecologique.py`, `lafermedemargaux.py`, `pepinieresrouxel.py`, `rosesandreeve.py`, `truffaut.py + georgesdelbard.py`, `fermedesaintemarthe.py`, `gammvert.py`, `plantesavenue.py`, `serreodelices.py`, `arborescence.py + truffaut.py`, `aromaticulture.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `gaujard.py`, `jabouin.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `croux.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `foudebassin.py`, `rayondeserre.py`, `bakker.py`, `willemse.py`, `meillandrichardier.py`, `pepinieredelarz.py`, `promessedefleurs.py`, `gammvert.py`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + jardindupicvert.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0670886075949367 - nodes in this community are weakly interconnected._