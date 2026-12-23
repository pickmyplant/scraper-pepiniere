# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 116 files · ~121,840 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1854 nodes · 5404 edges · 114 communities (91 shown, 23 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ad67f63`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- zfarm.py + bakker.py
- etape.yml
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- test_jardintropic.py
- bdd.py + test_autre_espece.py
- corriger_offres.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_refus_temporaire.py + http.py
- verifier_couleurs.py
- test_couleurs.py
- botanic.py
- pepinierejardinforet.py
- corriger_offres.py + extraire_lot.py
- senteursduquercy.py + lesjardinssereins.py
- matching.py + SKILL.md
- alsagarden.py
- aatreeshop.py
- chateldesvivaces.py + pepinieres_huchet.py
- lagreentouch.py
- lapepinieredufruitier.py
- lots.py + export.py
- clorofila.py
- pepinieresrouxel.py
- matching.py + DEMARRAGE.md
- arborescence.py + gaujard.py
- DEMARRAGE.md + etape.yml
- asimine.py
- gammvert.py
- leaderplant.py
- etape.yml
- notions.py
- run.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- plantearomatique.py
- promessedefleurs.py + http.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- serreodelices.py
- test_couleurs.py
- aromaticulture.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- couleurs.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- aromatiques.py
- aucoindufruit.py
- gaujard.py
- heijnen.py
- lejardindeau.py
- lesjardinsdhautiere.py
- naudet.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- construire-map.py
- test_rangements.py
- foudebassin.py
- hippuris.py
- jardinnelumbo.py
- lafermedemargaux.py
- pentyfruits.py
- plantesshopping.py
- promofleur.py
- ripaud.py
- COORDINATION.md
- decrire_varietes.py
- PASSATION.md
- croux.py
- lejardindepascal.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- truffaut.py + http.py
- DEMARRAGE.md + lot.sh
- mapepiniere.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- arborescence.py
- plantesavenue.py
- SKILL.md
- COORDINATION.md
- COULEURS.md + couleurs.py
- couleurs.py + verifier_couleurs.py
- actualiser.yml
- README.md
- test_noms_entiers.py
- test_rangements.py
- arboriverse.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- verifier_couleurs.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- matching.py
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

## Communities (114 total, 23 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.05
Nodes (34): _format(), _format(), _hauteur(), hauteur_taille(), _format(), _port(), _port(), _contenant() (+26 more)

### Community 1 - "zfarm.py + bakker.py"
Cohesion: 0.06
Nodes (17): Adaptateur, _texte(), Adaptateur, _texte(), Adaptateur, bareme(), conditionnement(), hauteur_de() (+9 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 5 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 6 - "test_jardintropic.py"
Cohesion: 0.13
Nodes (8): Fiche, fiche(), Kits, Lots, option(), plante(), Tailles, titre()

### Community 7 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 8 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 9 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (7): Adaptateur, facturation(), _format(), _hauteur(), _prix(), _texte(), test_facturation()

### Community 10 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 11 - "verifier_couleurs.py"
Cohesion: 0.13
Nodes (14): candidats(), client(), espece_de(), fiche_rhs(), index_rhs(), lire(), nom_court(), noms_plante() (+6 more)

### Community 12 - "test_couleurs.py"
Cohesion: 0.15
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 13 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 14 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 15 - "corriger_offres.py + extraire_lot.py"
Cohesion: 0.14
Nodes (11): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), corriger_releve(), lignes_arrivee(), lire(), plantes_relevees(), retirer_doublons_arrivee() (+3 more)

### Community 16 - "senteursduquercy.py + lesjardinssereins.py"
Cohesion: 0.15
Nodes (7): Adaptateur, Adaptateur, _texte(), frais_port(), _frais_port(), Offre, Export

### Community 17 - "matching.py + SKILL.md"
Cohesion: 0.13
Nodes (14): 3. Écrire l'adaptateur, _apres(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), hors_plante() (+6 more)

### Community 18 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 19 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 20 - "chateldesvivaces.py + pepinieres_huchet.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _prix(), _texte(), Adaptateur, _nombre(), _texte()

### Community 21 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 22 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 23 - "lots.py + export.py"
Cohesion: 0.16
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 24 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 25 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 26 - "matching.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (12): autre_espece(), cultivar_cite(), especes_bdd(), noms_latins(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues) (+4 more)

### Community 27 - "arborescence.py + gaujard.py"
Cohesion: 0.16
Nodes (10): contenant_arbo(), _litres(), taille_arbo(), _texte(), lire_fiche(), _prix(), _texte(), _lire() (+2 more)

### Community 28 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 29 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 30 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 31 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 32 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 33 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 34 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 35 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 36 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 37 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 39 - "promessedefleurs.py + http.py"
Cohesion: 0.18
Nodes (3): Adaptateur, ClientPoli, pause_refus()

### Community 40 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 41 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 42 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 43 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 44 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 45 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 46 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 47 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 48 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 51 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 52 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 53 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 54 - "couleurs.py"
Cohesion: 0.27
Nodes (7): _cle(), couleur_de(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 55 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 56 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 57 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 58 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 59 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 60 - "aucoindufruit.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 62 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _jsonld(), _n(), _slug()

### Community 63 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 66 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Nouvelle pépinière, État, Couleurs notées comme variétés : décision vérifiée plante par plante (RHS, puis Kew), Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 67 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 70 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 71 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 72 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 73 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 74 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 75 - "plantesshopping.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 77 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 78 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 79 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 80 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 82 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 86 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 92 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 93 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 94 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 95 - "COULEURS.md + couleurs.py"
Cohesion: 0.25
Nodes (6): couleur_notee(), Colonne « Couleur » (W), à faire après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix, Outils, Règle (décision du propriétaire, plante par plante)

### Community 96 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.29
Nodes (3): Liste, fiches_par_espece(), main()

### Community 97 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 98 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 102 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 103 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 104 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 107 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 108 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 109 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 111 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 112 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 566 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `senteursduquercy.py + lesjardinssereins.py` to `formatting.py`, `zfarm.py + bakker.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `botanic.py`, `pepinierejardinforet.py`, `matching.py + SKILL.md`, `alsagarden.py`, `aatreeshop.py`, `chateldesvivaces.py + pepinieres_huchet.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `lots.py + export.py`, `clorofila.py`, `pepinieresrouxel.py`, `arborescence.py + gaujard.py`, `asimine.py`, `gammvert.py`, `leaderplant.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantearomatique.py`, `promessedefleurs.py + http.py`, `rosesandreeve.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `aucoindufruit.py`, `gaujard.py`, `heijnen.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `plantesshopping.py`, `promofleur.py`, `ripaud.py`, `croux.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `truffaut.py + http.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `arborescence.py`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.054672984020810104 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `promessedefleurs.py + http.py` to `formatting.py`, `zfarm.py + bakker.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `verifier_couleurs.py`, `botanic.py`, `pepinierejardinforet.py`, `senteursduquercy.py + lesjardinssereins.py`, `matching.py + SKILL.md`, `alsagarden.py`, `aatreeshop.py`, `chateldesvivaces.py + pepinieres_huchet.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `clorofila.py`, `pepinieresrouxel.py`, `asimine.py`, `gammvert.py`, `leaderplant.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantearomatique.py`, `rosesandreeve.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromatiques.py`, `aucoindufruit.py`, `gaujard.py`, `heijnen.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `naudet.py`, `foudebassin.py`, `hippuris.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `plantesshopping.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `croux.py`, `lejardindepascal.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `truffaut.py + http.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `arborescence.py`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.131) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `zfarm.py + bakker.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06033182503770739 - nodes in this community are weakly interconnected._