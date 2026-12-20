# Graph Report - scraper-pepiniere  (2026-12-20)

## Corpus Check
- 105 files · ~111,234 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1632 nodes · 4910 edges · 104 communities (88 shown, 16 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 384 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9c8a7c4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- bdd.py + test_autre_espece.py
- notions.py
- pepinierejardinforet.py
- run.py + extraire_lot.py
- corriger_offres.py
- botanic.py
- jardintropic.py
- pepiniereauguste.py
- lots.py + DEMARRAGE.md
- aatreeshop.py
- asimine.py
- lagreentouch.py
- lapepinieredufruitier.py
- alsagarden.py
- clorofila.py
- pepinieresrouxel.py
- COORDINATION.md
- zfarm.py
- DEMARRAGE.md + lot.sh
- arborescence.py
- gammvert.py
- heijnen.py
- leaderplant.py
- decrire_varietes.py + resume.py
- actualiser.yml + bilan_run.py
- aucoindufruit.py
- georgesdelbard.py
- jardinecologique.py
- lamaisondubananier.py
- naudet.py
- plantearomatique.py
- plantesshopping.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- planfor.py
- plantandstories.py
- rosesandreeve.py
- serreodelices.py
- aromaticulture.py
- jardindupicvert.py
- http.py + plantearomatique.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- aquastore.py
- aromatiques.py
- gaujard.py
- gaujard.py + lesjardinssereins.py
- jabouin.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinssereins.py + formatting.py
- test_type_quantite.py + DEMARRAGE.md
- actualiser.yml
- test_refus_temporaire.py
- croux.py
- foudebassin.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- lafermedemargaux.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- etape.yml
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- promessedefleurs.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- etape.yml + actualiser.sh
- bakker.py
- hippuris.py
- mapepiniere.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- willemse.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- plantesavenue.py
- actualiser.yml
- README.md
- arboriverse.py
- pepinieredelarz.py
- actualiser.yml
- remplacement.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- etape.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 274 edges
2. `ClientPoli` - 210 edges
3. `prix_fr()` - 139 edges
4. `contenant()` - 122 edges
5. `InterditParRobots` - 118 edges
6. `taille_contenant()` - 90 edges
7. `repartis()` - 89 edges
8. `forme()` - 62 edges
9. `hauteur()` - 60 edges
10. `lot()` - 42 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `3. Écrire l'adaptateur` --references--> `latin_sur_fiche()`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/matching.py

## Import Cycles
- None detected.

## Communities (104 total, 16 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (21): _format(), _format(), _port(), _port(), _texte(), _format(), _format(), _port() (+13 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 5 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 6 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 7 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 8 - "run.py + extraire_lot.py"
Cohesion: 0.13
Nodes (10): ecrire_especes(), main(), num(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal() (+2 more)

### Community 9 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 10 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 11 - "jardintropic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _format(), _format_titre(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 12 - "pepiniereauguste.py"
Cohesion: 0.15
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 13 - "lots.py + DEMARRAGE.md"
Cohesion: 0.14
Nodes (11): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Actualisation automatique (prix, stocks), sans Claude (+3 more)

### Community 14 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 15 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 16 - "lagreentouch.py"
Cohesion: 0.16
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 17 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 18 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 19 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 20 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 21 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 22 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 23 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.16
Nodes (13): Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés) (+5 more)

### Community 24 - "arborescence.py"
Cohesion: 0.18
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 25 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 26 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 27 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 28 - "decrire_varietes.py + resume.py"
Cohesion: 0.19
Nodes (8): extraire(), lire_site(), main(), metres(), simple(), texte(), lire(), main()

### Community 29 - "actualiser.yml + bilan_run.py"
Cohesion: 0.14
Nodes (10): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, ecrire() (+2 more)

### Community 30 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 31 - "georgesdelbard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 32 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 33 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 34 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 35 - "plantearomatique.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 36 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 37 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 38 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 39 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 40 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 41 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 42 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 43 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 45 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 46 - "http.py + plantearomatique.py"
Cohesion: 0.19
Nodes (3): ClientPoli, pause_refus(), Robots

### Community 47 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 48 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 49 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 50 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 51 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 52 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 54 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.21
Nodes (7): lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte(), _groupe()

### Community 55 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 56 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 57 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 58 - "lesjardinssereins.py + formatting.py"
Cohesion: 0.26
Nodes (5): Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 59 - "test_type_quantite.py + DEMARRAGE.md"
Cohesion: 0.20
Nodes (6): quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 60 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 61 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 63 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 64 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 65 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 66 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 67 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 69 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 70 - "etape.yml"
Cohesion: 0.18
Nodes (11): required, type, required, type, date, etape, matrice, default (+3 more)

### Community 71 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 72 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 74 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 76 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 79 - "etape.yml + actualiser.sh"
Cohesion: 0.27
Nodes (8): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 81 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 87 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 88 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 89 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 90 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 91 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 93 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 95 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 96 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 97 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 98 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 99 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 100 - "etape.yml"
Cohesion: 0.40
Nodes (5): required, on, workflow_call, BDD_EXPORT_URL, secrets

### Community 101 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 102 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 492 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `lesjardinssereins.py + formatting.py` to `formatting.py`, `lejardindesgazelles.py + jardinerie.py`, `pepinierejardinforet.py`, `botanic.py`, `jardintropic.py`, `pepiniereauguste.py`, `aatreeshop.py`, `asimine.py`, `lagreentouch.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `clorofila.py`, `pepinieresrouxel.py`, `zfarm.py`, `arborescence.py`, `gammvert.py`, `heijnen.py`, `leaderplant.py`, `aucoindufruit.py`, `georgesdelbard.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `plantearomatique.py`, `plantesshopping.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `planfor.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `lejardindeau.py`, `lejardindepascal.py`, `test_type_quantite.py + DEMARRAGE.md`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `promessedefleurs.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `bakker.py`, `hippuris.py`, `mapepiniere.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `SKILL.md`, `plantesavenue.py`, `arboriverse.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.210) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 69 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06583865217641309 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser_mac.yml`, `lots.py + DEMARRAGE.md`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`?**
  _High betweenness centrality (0.115) - this node is a cross-community bridge._
- **Are the 68 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 68 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._