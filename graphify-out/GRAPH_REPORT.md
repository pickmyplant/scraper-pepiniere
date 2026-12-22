# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 126 files · ~132,573 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2074 nodes · 5915 edges · 118 communities (96 shown, 22 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 415 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8c3d297`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- corriger_offres.py
- lejardindesgazelles.py + plantesshopping.py
- lots.py + test_porte_greffe.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- jabouin.py + arborescence.py
- actualiser_mac.yml
- willemse.py + test_filet_melanges.py
- jardintropic.py
- lagreentouch.py
- pepiniereauguste.py + test_pepiniereauguste.py
- bdd.py + extraire_lot.py
- import_releve.js
- test_refus_temporaire.py + http.py
- test_lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- plantandstories.py
- matching.py + SKILL.md
- test_plantandstories.py
- botanic.py
- promessedefleurs.py
- actualiser.yml + DEMARRAGE.md
- pepinieredesfruitiers.py + lesjardinssereins.py
- run.py + test_import_releve.py
- alsagarden.py
- pepinieredelarz.py + http.py
- clorofila.py
- naudet.py
- lapepinieredufruitier.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- planfor.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- zfarm.py
- test_promessedefleurs.py
- lafermedemargaux.py
- DEMARRAGE.md + etape.yml
- asimine.py
- attitudejardin.py
- bakker.py + test_type_quantite.py
- heijnen.py
- etape.yml
- test_willemse_bakker.py
- jardinecologique.py
- plantearomatique.py
- verdiagarden.py
- baisses.py
- fermedesaintemarthe.py
- gammvert.py
- leaderplant.py
- plantesavenue.py
- rosesandreeve.py
- serreodelices.py
- test_plantesavenue.py
- aromaticulture.py
- aucoindufruit.py
- jardindupicvert.py
- lamaisondubananier.py
- santonine.py
- vegetaleo.py
- actualiser.yml
- test_autre_espece.py
- aquastore.py
- gaujard.py
- georgesdelbard.py
- lejardindeau.py
- lesjardinsdhautiere.py
- decrire_varietes.py
- actualiser.yml
- test_jardintropic.py
- foudebassin.py
- jardinnelumbo.py
- mapepiniere.py
- meillandrichardier.py + truffaut.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- test_lapepinieredufruitier.py
- aromatiques.py
- chateldesvivaces.py
- croux.py
- lejardindepascal.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_est_ecarte.py
- test_naudet.py
- hippuris.py
- rayondeserre.py
- test_attitudejardin.py
- SKILL.md
- actualiser.yml
- README.md
- arboriverse.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_porte_greffe.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- matching.py
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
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

## Communities (118 total, 22 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.05
Nodes (34): _format(), _format(), _format(), _hauteur(), _format(), _port(), _contenant(), _port() (+26 more)

### Community 1 - "corriger_offres.py"
Cohesion: 0.07
Nodes (12): Analyse, cle(), corriger_releve(), lire(), norm(), nom_du_groupe(), charger(), empreinte() (+4 more)

### Community 2 - "lejardindesgazelles.py + plantesshopping.py"
Cohesion: 0.06
Nodes (15): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+7 more)

### Community 3 - "lots.py + test_porte_greffe.py"
Cohesion: 0.08
Nodes (10): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Kits (+2 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 6 - "jabouin.py + arborescence.py"
Cohesion: 0.07
Nodes (21): contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte(), hauteur_taille(), lire_fiche(), _prix() (+13 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "willemse.py + test_filet_melanges.py"
Cohesion: 0.09
Nodes (10): Adaptateur, groupe_de_varietes(), _texte(), type_produit_de(), hors_plante(), melange_ecarte(), Filet, offre() (+2 more)

### Community 9 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 10 - "lagreentouch.py"
Cohesion: 0.08
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 12 - "bdd.py + extraire_lot.py"
Cohesion: 0.12
Nodes (15): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+7 more)

### Community 13 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 14 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 15 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 16 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 17 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 18 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 19 - "matching.py + SKILL.md"
Cohesion: 0.12
Nodes (15): 3. Écrire l'adaptateur, _apres(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange() (+7 more)

### Community 20 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 21 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 22 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 23 - "actualiser.yml + DEMARRAGE.md"
Cohesion: 0.10
Nodes (15): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, env, BRANCHE, name, permissions, actions (+7 more)

### Community 24 - "pepinieredesfruitiers.py + lesjardinssereins.py"
Cohesion: 0.15
Nodes (7): Adaptateur, Adaptateur, _texte(), frais_port(), _frais_port(), Offre, Export

### Community 25 - "run.py + test_import_releve.py"
Cohesion: 0.11
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), journal(), main(), nature_erreur(), ImportReleve

### Community 26 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 27 - "pepinieredelarz.py + http.py"
Cohesion: 0.14
Nodes (6): Adaptateur, Adaptateur, _prix(), _texte(), ClientPoli, pause_refus()

### Community 28 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 29 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 30 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 31 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 32 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 33 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 34 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 35 - "matching.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (12): autre_espece(), cultivar_cite(), especes_bdd(), noms_latins(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues) (+4 more)

### Community 36 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 37 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 38 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 39 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 40 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 41 - "attitudejardin.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _contenant(), _hauteur(), _prix(), _sans_supplement(), _texte()

### Community 42 - "bakker.py + test_type_quantite.py"
Cohesion: 0.18
Nodes (5): Adaptateur, groupe_de_varietes(), _texte(), quantite_de(), Quantite

### Community 43 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 44 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 45 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 46 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 48 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 49 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 50 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 51 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 52 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 53 - "plantesavenue.py"
Cohesion: 0.20
Nodes (6): Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte()

### Community 54 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 55 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 56 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 58 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 59 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 60 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 61 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 62 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 63 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 64 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 65 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 67 - "georgesdelbard.py"
Cohesion: 0.21
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 68 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 70 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 71 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 72 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 73 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 74 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 77 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 79 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 80 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 81 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 82 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 83 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 84 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 86 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 89 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 90 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 96 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 97 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 98 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 99 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 101 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 102 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 103 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 107 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 108 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 110 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 111 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 645 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pepinieredesfruitiers.py + lesjardinssereins.py` to `formatting.py`, `lejardindesgazelles.py + plantesshopping.py`, `lots.py + test_porte_greffe.py`, `jabouin.py + arborescence.py`, `willemse.py + test_filet_melanges.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `matching.py + SKILL.md`, `botanic.py`, `promessedefleurs.py`, `run.py + test_import_releve.py`, `alsagarden.py`, `pepinieredelarz.py + http.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `planfor.py`, `zfarm.py`, `lafermedemargaux.py`, `asimine.py`, `attitudejardin.py`, `bakker.py + test_type_quantite.py`, `heijnen.py`, `jardinecologique.py`, `plantearomatique.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `georgesdelbard.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `meillandrichardier.py + truffaut.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `lejardindepascal.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `rayondeserre.py`, `arboriverse.py`?**
  _High betweenness centrality (0.188) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053266640340485276 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pepinieredelarz.py + http.py` to `formatting.py`, `lejardindesgazelles.py + plantesshopping.py`, `jabouin.py + arborescence.py`, `willemse.py + test_filet_melanges.py`, `jardintropic.py`, `lagreentouch.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `plantandstories.py`, `matching.py + SKILL.md`, `botanic.py`, `promessedefleurs.py`, `pepinieredesfruitiers.py + lesjardinssereins.py`, `alsagarden.py`, `clorofila.py`, `naudet.py`, `lapepinieredufruitier.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `planfor.py`, `zfarm.py`, `lafermedemargaux.py`, `asimine.py`, `attitudejardin.py`, `bakker.py + test_type_quantite.py`, `heijnen.py`, `jardinecologique.py`, `plantearomatique.py`, `verdiagarden.py`, `fermedesaintemarthe.py`, `gammvert.py`, `leaderplant.py`, `plantesavenue.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `georgesdelbard.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `decrire_varietes.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `meillandrichardier.py + truffaut.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `lejardindepascal.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `rayondeserre.py`, `arboriverse.py`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `corriger_offres.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06748911465892599 - nodes in this community are weakly interconnected._