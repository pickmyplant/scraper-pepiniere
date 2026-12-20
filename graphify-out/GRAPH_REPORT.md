# Graph Report - scraper-pepiniere  (2026-12-20)

## Corpus Check
- 99 files · ~104,203 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1527 nodes · 4563 edges · 102 communities (83 shown, 19 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 359 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cc3d500`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- actualiser_mac.yml
- heijnen.py + planfor.py
- notions.py
- jabouin.py + lesjardinssereins.py
- pepinierejardinforet.py
- botanic.py
- jardintropic.py
- alsagarden.py
- matching.py + SKILL.md
- aatreeshop.py
- clorofila.py
- pepinieresrouxel.py
- COORDINATION.md
- bdd.py + test_autre_espece.py
- corriger_offres.py
- lagreentouch.py
- extraire_lot.py
- run.py + export.py
- http.py + croux.py
- DEMARRAGE.md + etape.yml
- gammvert.py
- gaujard.py
- lapepinieredufruitier.py
- leaderplant.py
- pentyfruits.py + lesjardinssereins.py
- etape.yml
- arborescence.py
- georgesdelbard.py
- lamaisondubananier.py
- naudet.py
- plantearomatique.py
- plantesshopping.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- lots.py + export.py
- attitudejardin.py
- fermedesaintemarthe.py
- plantandstories.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- lafermedemargaux.py
- santonine.py
- vegetaleo.py
- test_type_quantite.py + formatting.py
- matching.py + DEMARRAGE.md
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- lejardindeau.py
- lejardindepascal.py
- remplacement.py + resume.py
- actualiser.yml
- test_refus_temporaire.py
- aucoindufruit.py
- foudebassin.py
- jardinerie.py
- jardinnelumbo.py
- meillandrichardier.py
- promofleur.py
- ripaud.py
- truffaut.py + http.py
- DEMARRAGE.md + verdict_essai.py
- matching.py + DEMARRAGE.md
- decrire_varietes.py
- PASSATION.md
- aromatiques.py
- chateldesvivaces.py
- croux.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- bakker.py
- hippuris.py
- mapepiniere.py
- pepinieredelajarine.py
- rayondeserre.py
- willemse.py
- test_autre_espece.py
- plantesavenue.py
- SKILL.md
- actualiser.yml
- README.md
- arboriverse.py
- pepinieredelarz.py
- actualiser.yml
- DEMARRAGE.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- lapepinieredufruitier.py
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 254 edges
2. `ClientPoli` - 195 edges
3. `prix_fr()` - 129 edges
4. `contenant()` - 109 edges
5. `InterditParRobots` - 107 edges
6. `taille_contenant()` - 86 edges
7. `repartis()` - 85 edges
8. `hauteur()` - 60 edges
9. `forme()` - 56 edges
10. `lot()` - 38 edges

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

## Communities (102 total, 19 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (23): _format(), _objet(), _format(), _port(), _port(), _texte(), _contenant(), _format() (+15 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 3 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 4 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 5 - "jabouin.py + lesjardinssereins.py"
Cohesion: 0.12
Nodes (12): _format(), hauteur_taille(), Adaptateur, _cle(), _grille(), _num(), _texte(), _variete() (+4 more)

### Community 6 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 7 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 8 - "jardintropic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _format(), _format_titre(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 9 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 10 - "matching.py + SKILL.md"
Cohesion: 0.14
Nodes (13): 3. Écrire l'adaptateur, candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_melange(), hors_plante(), latin_sur_fiche() (+5 more)

### Community 11 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 12 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 13 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 14 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 15 - "bdd.py + test_autre_espece.py"
Cohesion: 0.16
Nodes (9): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+1 more)

### Community 16 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 17 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 18 - "extraire_lot.py"
Cohesion: 0.18
Nodes (6): frais_port(), _frais_port(), lire(), ecrire_especes(), main(), num()

### Community 19 - "run.py + export.py"
Cohesion: 0.16
Nodes (8): ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 20 - "http.py + croux.py"
Cohesion: 0.15
Nodes (4): Bloque, ClientPoli, pause_refus(), Robots

### Community 21 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 22 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 23 - "gaujard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 24 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 25 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 26 - "pentyfruits.py + lesjardinssereins.py"
Cohesion: 0.22
Nodes (5): Adaptateur, Adaptateur, _texte(), Offre, Export

### Community 27 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 28 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 29 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 30 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 31 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 33 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 34 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 35 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 36 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 37 - "lots.py + export.py"
Cohesion: 0.22
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 38 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 39 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 40 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 41 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 43 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 44 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 45 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 46 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 47 - "test_type_quantite.py + formatting.py"
Cohesion: 0.21
Nodes (4): quantite_de(), type_produit_de(), Quantite, TypeProduit

### Community 48 - "matching.py + DEMARRAGE.md"
Cohesion: 0.21
Nodes (8): autre_espece(), _distance(), especes_bdd(), latin_approche(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 49 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 50 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 51 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 52 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 53 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 54 - "remplacement.py + resume.py"
Cohesion: 0.24
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 55 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 56 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 57 - "aucoindufruit.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _charge_next(), _texte()

### Community 58 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 59 - "jardinerie.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 60 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 61 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 63 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 65 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 66 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 67 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 68 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 70 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 73 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 75 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 77 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 79 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 85 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 86 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 87 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 88 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 90 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 91 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 92 - "DEMARRAGE.md"
Cohesion: 0.50
Nodes (4): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur)

### Community 93 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 94 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 95 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 96 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 98 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 99 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 463 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `pentyfruits.py + lesjardinssereins.py` to `formatting.py`, `heijnen.py + planfor.py`, `jabouin.py + lesjardinssereins.py`, `pepinierejardinforet.py`, `botanic.py`, `jardintropic.py`, `alsagarden.py`, `matching.py + SKILL.md`, `aatreeshop.py`, `clorofila.py`, `pepinieresrouxel.py`, `lagreentouch.py`, `gammvert.py`, `gaujard.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `arborescence.py`, `georgesdelbard.py`, `lamaisondubananier.py`, `naudet.py`, `plantearomatique.py`, `plantesshopping.py`, `rosesandreeve.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `santonine.py`, `vegetaleo.py`, `test_type_quantite.py + formatting.py`, `aquastore.py`, `lejardindeau.py`, `lejardindepascal.py`, `aucoindufruit.py`, `foudebassin.py`, `jardinerie.py`, `jardinnelumbo.py`, `meillandrichardier.py`, `promofleur.py`, `ripaud.py`, `truffaut.py + http.py`, `aromatiques.py`, `chateldesvivaces.py`, `croux.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `mapepiniere.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 64 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 64 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06805194805194806 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._