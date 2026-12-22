# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 115 files · ~121,426 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1842 nodes · 5383 edges · 122 communities (90 shown, 32 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b14be54`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- bilan_run.py
- formatting.py + chateldesvivaces.py
- verifier_couleurs.py + couleurs.py
- lejardindesgazelles.py + plantesshopping.py
- etape.yml
- heijnen.py + planfor.py
- actualiser_mac.yml
- test_couleurs.py
- aatreeshop.py + gaujard.py
- mapepiniere.py + truffaut.py
- jardintropic.py
- bdd.py + test_autre_espece.py
- matching.py
- notions.py
- pepinierejardinforet.py
- test_refus_temporaire.py + http.py
- corriger_offres.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- corriger_offres.py
- pentyfruits.py + pepinieredelarz.py
- alsagarden.py
- rayondeserre.py + lesjardinssereins.py
- lagreentouch.py
- lapepinieredufruitier.py
- clorofila.py
- pepinieresrouxel.py
- actualiser.yml
- zfarm.py
- SKILL.md + DEMARRAGE.md
- lots.py + export.py
- DEMARRAGE.md + etape.yml
- remplacement.py + resume.py
- truffaut.py + arborescence.py
- asimine.py
- etape.yml
- run.py
- formatting.py + georgesdelbard.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- plantearomatique.py
- promessedefleurs.py + test_type_quantite.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- gammvert.py
- jabouin.py
- serreodelices.py
- test_jardintropic.py
- aromaticulture.py
- aucoindufruit.py
- jardindupicvert.py
- rosesandreeve.py
- santonine.py
- vegetaleo.py
- actualiser.yml
- aquastore.py
- gaujard.py
- leaderplant.py
- lejardindeau.py
- lesjardinsdhautiere.py
- naudet.py
- plantandstories.py
- decrire_varietes.py
- croux.py
- foudebassin.py
- hippuris.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- lafermedemargaux.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- PASSATION.md
- test_jardintropic.py
- aromatiques.py
- chateldesvivaces.py
- lejardindepascal.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- DEMARRAGE.md
- test_rangements.py
- bakker.py
- mapepiniere.py
- pepinieredelajarine.py
- willemse.py
- aatreeshop.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- test_rangements.py
- arborescence.py
- arboriverse.py
- meillandrichardier.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- gammvert.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- asimine.py
- pepiniereauguste.py
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- aromatiques.py
- leaderplant.py
- lejardindepascal.py
- meillandrichardier.py
- pentyfruits.py
- plantandstories.py
- plantesshopping.py
- rosesandreeve.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 141 edges
4. `contenant()` - 128 edges
5. `InterditParRobots` - 120 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 64 edges
9. `forme()` - 62 edges
10. `lot()` - 42 edges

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

## Communities (122 total, 32 thin omitted)

### Community 0 - "bilan_run.py"
Cohesion: 0.10
Nodes (5): _donnees(), ecrire(), fusionner(), resumer(), verdict()

### Community 1 - "formatting.py + chateldesvivaces.py"
Cohesion: 0.11
Nodes (14): _format(), _format(), _port(), _texte(), _format(), _format(), _format(), contenant() (+6 more)

### Community 2 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.07
Nodes (25): _cle(), couleur_de(), latin(), Liste, mot_couleur(), motif_accord(), norm(), _radical() (+17 more)

### Community 3 - "lejardindesgazelles.py + plantesshopping.py"
Cohesion: 0.06
Nodes (14): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+6 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "heijnen.py + planfor.py"
Cohesion: 0.07
Nodes (17): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+9 more)

### Community 6 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 7 - "test_couleurs.py"
Cohesion: 0.10
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 8 - "aatreeshop.py + gaujard.py"
Cohesion: 0.10
Nodes (18): contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _prix(), _texte(), _deplier() (+10 more)

### Community 9 - "mapepiniere.py + truffaut.py"
Cohesion: 0.10
Nodes (4): _texte(), _port(), InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 10 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 11 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 12 - "matching.py"
Cohesion: 0.11
Nodes (16): autre_espece(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), especes_bdd(), est_candidat(), est_melange() (+8 more)

### Community 13 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 16 - "corriger_offres.py"
Cohesion: 0.18
Nodes (4): Analyse, cle(), norm(), k()

### Community 17 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 18 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 19 - "corriger_offres.py"
Cohesion: 0.15
Nodes (8): corriger_releve(), lignes_arrivee(), lire(), plantes_relevees(), retirer_doublons_arrivee(), ecrire_especes(), main(), num()

### Community 20 - "pentyfruits.py + pepinieredelarz.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _texte(), Adaptateur, _prix(), _texte(), ClientPoli, pause_refus()

### Community 21 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 22 - "rayondeserre.py + lesjardinssereins.py"
Cohesion: 0.15
Nodes (7): Adaptateur, Adaptateur, _texte(), frais_port(), _frais_port(), Offre, Export

### Community 23 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 24 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 25 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 26 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 27 - "actualiser.yml"
Cohesion: 0.11
Nodes (18): env, BRANCHE, default, description, type, essai, pepinieres, name (+10 more)

### Community 28 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 29 - "SKILL.md + DEMARRAGE.md"
Cohesion: 0.13
Nodes (17): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+9 more)

### Community 30 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 31 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 32 - "remplacement.py + resume.py"
Cohesion: 0.16
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 33 - "truffaut.py + arborescence.py"
Cohesion: 0.22
Nodes (3): Adaptateur, Adaptateur, _texte()

### Community 34 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 35 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 36 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 37 - "formatting.py + georgesdelbard.py"
Cohesion: 0.13
Nodes (3): _port(), _fr(), _nombre()

### Community 38 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 39 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 40 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 42 - "promessedefleurs.py + test_type_quantite.py"
Cohesion: 0.18
Nodes (4): Adaptateur, _fiches_validees(), quantite_de(), Quantite

### Community 43 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 44 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 45 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 46 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 47 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 48 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 49 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 50 - "test_jardintropic.py"
Cohesion: 0.31
Nodes (4): Fiche, fiche(), Kits, plante()

### Community 52 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 53 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 54 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 55 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 56 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 57 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 58 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 60 - "leaderplant.py"
Cohesion: 0.26
Nodes (3): Adaptateur, ligne(), _texte()

### Community 61 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 64 - "plantandstories.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _format_titre(), _hauteur(), _nb(), _texte()

### Community 65 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 67 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 68 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 69 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 70 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 71 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 73 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 74 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 75 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 76 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 77 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 79 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 80 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 83 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 86 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 93 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 95 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 96 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 98 - "arborescence.py"
Cohesion: 0.29
Nodes (4): contenant_arbo(), _litres(), taille_arbo(), _texte()

### Community 101 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 102 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 107 - "actualiser.yml"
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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 558 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + lesjardinssereins.py` to `bilan_run.py`, `formatting.py + chateldesvivaces.py`, `lejardindesgazelles.py + plantesshopping.py`, `heijnen.py + planfor.py`, `aatreeshop.py + gaujard.py`, `mapepiniere.py + truffaut.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pentyfruits.py + pepinieredelarz.py`, `alsagarden.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `SKILL.md + DEMARRAGE.md`, `remplacement.py + resume.py`, `truffaut.py + arborescence.py`, `asimine.py`, `formatting.py + georgesdelbard.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantearomatique.py`, `promessedefleurs.py + test_type_quantite.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `rosesandreeve.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `leaderplant.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `plantandstories.py`, `croux.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `willemse.py`, `aatreeshop.py`, `plantesavenue.py`, `arborescence.py`, `arboriverse.py`, `meillandrichardier.py`, `gammvert.py`?**
  _High betweenness centrality (0.191) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `bilan_run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10013670539986329 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pentyfruits.py + pepinieredelarz.py` to `bilan_run.py`, `formatting.py + chateldesvivaces.py`, `verifier_couleurs.py + couleurs.py`, `lejardindesgazelles.py + plantesshopping.py`, `heijnen.py + planfor.py`, `aatreeshop.py + gaujard.py`, `mapepiniere.py + truffaut.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `rayondeserre.py + lesjardinssereins.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `SKILL.md + DEMARRAGE.md`, `truffaut.py + arborescence.py`, `asimine.py`, `formatting.py + georgesdelbard.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantearomatique.py`, `promessedefleurs.py + test_type_quantite.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `serreodelices.py`, `aromaticulture.py`, `aucoindufruit.py`, `jardindupicvert.py`, `rosesandreeve.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `gaujard.py`, `leaderplant.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `plantandstories.py`, `decrire_varietes.py`, `croux.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `promofleur.py`, `ripaud.py`, `aromatiques.py`, `chateldesvivaces.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `willemse.py`, `aatreeshop.py`, `plantesavenue.py`, `arboriverse.py`, `meillandrichardier.py`, `gammvert.py`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + chateldesvivaces.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11008704557091654 - nodes in this community are weakly interconnected._