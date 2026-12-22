# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 115 files · ~121,080 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1837 nodes · 5371 edges · 124 communities (94 shown, 30 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3257a95`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- verifier_couleurs.py + couleurs.py
- aquastore.py + jardinnelumbo.py
- formatting.py + pepinieredesfruitiers.py
- zfarm.py + test_type_quantite.py
- etape.yml
- jardintropic.py + aatreeshop.py
- matching.py + DEMARRAGE.md
- bilan_run.py
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- formatting.py + aucoindufruit.py
- bdd.py + corriger_offres.py
- corriger_offres.py
- arboriverse.py + aucoindufruit.py
- notions.py
- test_refus_temporaire.py + http.py
- botanic.py
- pepinierejardinforet.py
- DEMARRAGE.md + lot.sh
- test_couleurs.py + remplacement.py
- test_couleurs.py
- http.py + pepinieredelarz.py
- pepiniereauguste.py + test_pepiniereauguste.py
- lagreentouch.py
- alsagarden.py
- clorofila.py
- test_jardintropic.py
- leaderplant.py + lejardindeau.py
- naudet.py
- rosesandreeve.py
- lots.py + export.py
- asimine.py
- promessedefleurs.py + heijnen.py
- jardintropic.py
- lapepinieredufruitier.py
- planfor.py
- run.py
- jardinecologique.py
- leaderplant.py + truffaut.py
- baisses.py
- gammvert.py
- jabouin.py
- pepinieres_huchet.py
- pepinieresrouxel.py
- plantearomatique.py
- serreodelices.py
- test_autre_espece.py + bdd.py
- fermedesaintemarthe.py
- jardindupicvert.py
- lamaisondubananier.py
- actualiser.yml
- aromaticulture.py
- aromatiques.py
- attitudejardin.py
- lesjardinsdhautiere.py
- santonine.py
- verdiagarden.py
- decrire_varietes.py
- etape.yml + actualiser.sh
- aatreeshop.py
- aquastore.py
- arborescence.py
- asimine.py + attitudejardin.py
- aucoindufruit.py
- georgesdelbard.py
- heijnen.py
- meillandrichardier.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- etape.yml
- PASSATION.md
- test_jardintropic.py
- chateldesvivaces.py
- croux.py
- jardinnelumbo.py
- lafermedemargaux.py
- pentyfruits.py
- promofleur.py
- senteursduquercy.py
- actualiser.yml
- test_rangements.py
- gaujard.py
- hippuris.py
- lejardindepascal.py
- lejardindesgazelles.py + mapepiniere.py
- mapepiniere.py
- rouepepinieres.py
- vegetaleo.py
- SKILL.md
- actualiser.yml
- bakker.py
- foudebassin.py
- pepinieredelajarine.py
- pepinieredesfruitiers.py
- rayondeserre.py
- willemse.py
- COORDINATION.md
- actualiser.yml
- README.md
- test_rangements.py
- georgesdelbard.py
- jardintropic.py
- lejardindepascal.py
- plantesavenue.py
- arborescence.py
- lejardindeau.py
- test_huchet.py + pepinieres_huchet.py
- plantandstories.py
- plantesshopping.py
- actualiser.yml
- foudebassin.py
- lesjardinssereins.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- etape.yml
- lapepinieredufruitier.py
- pepiniereauguste.py
- pepinieresrouxel.py
- actualiser.yml
- actualiser.yml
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
- `Colonne « Couleur » (W), à faire après U « Circonférence du tronc » et V « Âge »` --references--> `noter_references()`  [INFERRED]
  COULEURS.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (124 total, 30 thin omitted)

### Community 0 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.05
Nodes (30): _cle(), couleur_de(), couleur_notee(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+22 more)

### Community 1 - "aquastore.py + jardinnelumbo.py"
Cohesion: 0.10
Nodes (7): _var(), _texte(), _variete(), _texte(), _texte(), _var(), InterditParRobots

### Community 2 - "formatting.py + pepinieredesfruitiers.py"
Cohesion: 0.11
Nodes (12): _format(), _format(), _port(), _format(), _format(), _texte(), _format(), forme() (+4 more)

### Community 3 - "zfarm.py + test_type_quantite.py"
Cohesion: 0.07
Nodes (16): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte() (+8 more)

### Community 4 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 5 - "jardintropic.py + aatreeshop.py"
Cohesion: 0.09
Nodes (21): contenant(), declinaisons(), hauteur_de(), lot_de(), _prix(), _texte(), lire_fiche(), _prix() (+13 more)

### Community 6 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 7 - "bilan_run.py"
Cohesion: 0.11
Nodes (9): _texte(), _prix(), _texte(), _donnees(), _prix(), _prix(), ecrire(), fusionner() (+1 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.08
Nodes (8): Adaptateur, _latin(), _texte(), Adaptateur, _slug(), _texte(), Adaptateur, Bloque

### Community 10 - "formatting.py + aucoindufruit.py"
Cohesion: 0.08
Nodes (14): _format(), hauteur_taille(), _contenant(), _latin_genre_approche(), _format(), _format(), _contenant(), _port() (+6 more)

### Community 11 - "bdd.py + corriger_offres.py"
Cohesion: 0.11
Nodes (13): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, lignes_arrivee() (+5 more)

### Community 12 - "corriger_offres.py"
Cohesion: 0.15
Nodes (6): Analyse, cle(), corriger_releve(), norm(), retirer_doublons_arrivee(), k()

### Community 13 - "arboriverse.py + aucoindufruit.py"
Cohesion: 0.11
Nodes (8): _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte()

### Community 14 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 15 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 16 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 17 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 18 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.12
Nodes (18): Actualisation automatique (prix, stocks), sans Claude, Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+10 more)

### Community 19 - "test_couleurs.py + remplacement.py"
Cohesion: 0.10
Nodes (7): main(), plages(), valeurs(), lire(), main(), ListeVersionnee, Vocabulaire

### Community 20 - "test_couleurs.py"
Cohesion: 0.15
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 21 - "http.py + pepinieredelarz.py"
Cohesion: 0.12
Nodes (6): Adaptateur, Adaptateur, Adaptateur, _prix(), ClientPoli, pause_refus()

### Community 22 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 23 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 24 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 25 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 26 - "test_jardintropic.py"
Cohesion: 0.22
Nodes (5): Fiche, fiche(), Kits, Lots, plante()

### Community 27 - "leaderplant.py + lejardindeau.py"
Cohesion: 0.17
Nodes (5): ligne(), _hauteur(), _port(), Adaptateur, Offre

### Community 28 - "naudet.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 29 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 30 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 31 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 32 - "promessedefleurs.py + heijnen.py"
Cohesion: 0.17
Nodes (5): _prop(), Adaptateur, _fiches_validees(), noter_references(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 33 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 34 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 35 - "planfor.py"
Cohesion: 0.19
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 36 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 37 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 39 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 40 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 41 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 42 - "pepinieres_huchet.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 43 - "pepinieresrouxel.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 45 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 46 - "test_autre_espece.py + bdd.py"
Cohesion: 0.22
Nodes (4): Variete, AutreEspece, HorsPlante, plante()

### Community 47 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 48 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 49 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 50 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 52 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 53 - "attitudejardin.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _contenant(), _prix()

### Community 55 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 56 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 57 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 58 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 59 - "aatreeshop.py"
Cohesion: 0.29
Nodes (3): Adaptateur, latin_de_page(), _n()

### Community 60 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 61 - "arborescence.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _deplier(), taille_arbo()

### Community 62 - "asimine.py + attitudejardin.py"
Cohesion: 0.18
Nodes (3): _hauteur(), _hauteur(), _texte()

### Community 63 - "aucoindufruit.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _charge_next(), _objet()

### Community 65 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 66 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 67 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 68 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 69 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 70 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 71 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 72 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 73 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 76 - "lafermedemargaux.py"
Cohesion: 0.36
Nodes (3): Adaptateur, _porte_greffe(), _texte()

### Community 77 - "pentyfruits.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _contenant(), _en_tete()

### Community 80 - "actualiser.yml"
Cohesion: 0.20
Nodes (9): env, BRANCHE, name, on, schedule, permissions, actions, contents (+1 more)

### Community 83 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 85 - "lejardindesgazelles.py + mapepiniere.py"
Cohesion: 0.25
Nodes (3): _fmt_contenant(), _hauteur(), _texte()

### Community 89 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 90 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 97 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 98 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 99 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 101 - "georgesdelbard.py"
Cohesion: 0.38
Nodes (3): lire_fiche(), _skus(), _texte()

### Community 102 - "jardintropic.py"
Cohesion: 0.38
Nodes (3): _format(), _format_option(), _format_titre()

### Community 103 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): option_grisee(), _prix(), _sans_zeros()

### Community 105 - "arborescence.py"
Cohesion: 0.33
Nodes (3): contenant_arbo(), _litres(), _texte()

### Community 106 - "lejardindeau.py"
Cohesion: 0.40
Nodes (3): _lire_format(), _produit_ld(), _texte()

### Community 107 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 109 - "plantesshopping.py"
Cohesion: 0.33
Nodes (3): _latin(), _prix(), _texte()

### Community 110 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 113 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 114 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 115 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 116 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 117 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

### Community 121 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 122 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 557 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `leaderplant.py + lejardindeau.py` to `aquastore.py + jardinnelumbo.py`, `formatting.py + pepinieredesfruitiers.py`, `zfarm.py + test_type_quantite.py`, `jardintropic.py + aatreeshop.py`, `bilan_run.py`, `lejardindesgazelles.py + jardinerie.py`, `formatting.py + aucoindufruit.py`, `arboriverse.py + aucoindufruit.py`, `botanic.py`, `pepinierejardinforet.py`, `http.py + pepinieredelarz.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `alsagarden.py`, `clorofila.py`, `naudet.py`, `rosesandreeve.py`, `asimine.py`, `promessedefleurs.py + heijnen.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `planfor.py`, `jardinecologique.py`, `leaderplant.py + truffaut.py`, `gammvert.py`, `jabouin.py`, `pepinieres_huchet.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `serreodelices.py`, `fermedesaintemarthe.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `aromaticulture.py`, `aromatiques.py`, `attitudejardin.py`, `lesjardinsdhautiere.py`, `santonine.py`, `verdiagarden.py`, `aatreeshop.py`, `aquastore.py`, `arborescence.py`, `asimine.py + attitudejardin.py`, `aucoindufruit.py`, `georgesdelbard.py`, `heijnen.py`, `meillandrichardier.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `senteursduquercy.py`, `gaujard.py`, `hippuris.py`, `lejardindepascal.py`, `lejardindesgazelles.py + mapepiniere.py`, `mapepiniere.py`, `rouepepinieres.py`, `vegetaleo.py`, `SKILL.md`, `bakker.py`, `foudebassin.py`, `pepinieredelajarine.py`, `pepinieredesfruitiers.py`, `rayondeserre.py`, `willemse.py`, `georgesdelbard.py`, `jardintropic.py`, `lejardindepascal.py`, `plantesavenue.py`, `arborescence.py`, `lejardindeau.py`, `plantandstories.py`, `plantesshopping.py`, `foudebassin.py`, `lesjardinssereins.py`, `lapepinieredufruitier.py`, `pepiniereauguste.py`, `pepinieresrouxel.py`?**
  _High betweenness centrality (0.188) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `verifier_couleurs.py + couleurs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05480225988700565 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + pepinieredelarz.py` to `verifier_couleurs.py + couleurs.py`, `aquastore.py + jardinnelumbo.py`, `formatting.py + pepinieredesfruitiers.py`, `zfarm.py + test_type_quantite.py`, `jardintropic.py + aatreeshop.py`, `bilan_run.py`, `lejardindesgazelles.py + jardinerie.py`, `arboriverse.py + aucoindufruit.py`, `botanic.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `lagreentouch.py`, `alsagarden.py`, `clorofila.py`, `leaderplant.py + lejardindeau.py`, `naudet.py`, `rosesandreeve.py`, `asimine.py`, `promessedefleurs.py + heijnen.py`, `jardintropic.py`, `lapepinieredufruitier.py`, `planfor.py`, `jardinecologique.py`, `leaderplant.py + truffaut.py`, `gammvert.py`, `jabouin.py`, `pepinieres_huchet.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `serreodelices.py`, `fermedesaintemarthe.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `aromaticulture.py`, `aromatiques.py`, `attitudejardin.py`, `lesjardinsdhautiere.py`, `santonine.py`, `verdiagarden.py`, `decrire_varietes.py`, `aatreeshop.py`, `aquastore.py`, `arborescence.py`, `asimine.py + attitudejardin.py`, `aucoindufruit.py`, `georgesdelbard.py`, `heijnen.py`, `meillandrichardier.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `senteursduquercy.py`, `gaujard.py`, `hippuris.py`, `lejardindepascal.py`, `lejardindesgazelles.py + mapepiniere.py`, `mapepiniere.py`, `rouepepinieres.py`, `vegetaleo.py`, `SKILL.md`, `bakker.py`, `foudebassin.py`, `pepinieredelajarine.py`, `pepinieredesfruitiers.py`, `rayondeserre.py`, `willemse.py`, `georgesdelbard.py`, `lejardindepascal.py`, `plantesavenue.py`, `arborescence.py`, `lejardindeau.py`, `plantandstories.py`, `plantesshopping.py`, `foudebassin.py`, `lesjardinssereins.py`, `lapepinieredufruitier.py`, `pepiniereauguste.py`, `pepinieresrouxel.py`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `aquastore.py + jardinnelumbo.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09840425531914894 - nodes in this community are weakly interconnected._