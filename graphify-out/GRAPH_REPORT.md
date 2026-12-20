# Graph Report - scraper-pepiniere  (2026-12-20)

## Corpus Check
- 95 files · ~100,555 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1482 nodes · 4376 edges · 96 communities (82 shown, 14 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 341 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1b2c792`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- etape.yml
- actualiser_mac.yml
- bakker.py + willemse.py
- bdd.py + test_autre_espece.py
- matching.py
- notions.py
- pepinierejardinforet.py
- botanic.py
- jardintropic.py
- run.py + http.py
- aatreeshop.py + aucoindufruit.py
- alsagarden.py
- clorofila.py
- COORDINATION.md
- corriger_offres.py
- lagreentouch.py
- extraire_lot.py
- lots.py + export.py
- DEMARRAGE.md + etape.yml
- gaujard.py
- georgesdelbard.py
- heijnen.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- actualiser.yml + bilan_run.py
- etape.yml
- arborescence.py
- lamaisondubananier.py
- lejardindepascal.py
- naudet.py
- pepinieresrouxel.py
- plantesshopping.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- gammvert.py
- jabouin.py
- plantandstories.py
- rosesandreeve.py
- serreodelices.py
- http.py + aromaticulture.py
- aucoindufruit.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- aquastore.py
- aromaticulture.py
- aromatiques.py
- jardinerie.py
- lejardindeau.py
- decrire_varietes.py
- actualiser.yml
- test_refus_temporaire.py
- arboriverse.py + formatting.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- matching.py + DEMARRAGE.md
- remplacement.py + resume.py
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- planfor.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- DEMARRAGE.md
- hippuris.py
- meillandrichardier.py
- rayondeserre.py
- SKILL.md
- aatreeshop.py
- plantesavenue.py
- actualiser.yml
- README.md
- promessedefleurs.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 239 edges
2. `ClientPoli` - 183 edges
3. `prix_fr()` - 121 edges
4. `contenant()` - 103 edges
5. `InterditParRobots` - 99 edges
6. `repartis()` - 83 edges
7. `taille_contenant()` - 82 edges
8. `hauteur()` - 55 edges
9. `forme()` - 52 edges
10. `lot()` - 36 edges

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

## Communities (96 total, 14 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.07
Nodes (23): _format(), _format(), _port(), _contenant(), _format(), _format(), _pot(), _texte() (+15 more)

### Community 1 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 2 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 3 - "bakker.py + willemse.py"
Cohesion: 0.11
Nodes (8): Adaptateur, _texte(), Adaptateur, _texte(), quantite_de(), type_produit_de(), Quantite, TypeProduit

### Community 4 - "bdd.py + test_autre_espece.py"
Cohesion: 0.12
Nodes (11): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+3 more)

### Community 5 - "matching.py"
Cohesion: 0.11
Nodes (16): autre_espece(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), especes_bdd(), est_candidat(), est_melange() (+8 more)

### Community 6 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 7 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 8 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 9 - "jardintropic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _format(), _format_titre(), lot_jardintropic(), _nettoie_latin(), _repare(), _txt()

### Community 10 - "run.py + http.py"
Cohesion: 0.13
Nodes (9): ecrire_tsv(), Bloque, _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main() (+1 more)

### Community 11 - "aatreeshop.py + aucoindufruit.py"
Cohesion: 0.16
Nodes (11): contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _prix(), _texte(), hauteur_taille() (+3 more)

### Community 12 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 13 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 14 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 15 - "corriger_offres.py"
Cohesion: 0.23
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 16 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 17 - "extraire_lot.py"
Cohesion: 0.18
Nodes (6): frais_port(), _frais_port(), lire(), ecrire_especes(), main(), num()

### Community 18 - "lots.py + export.py"
Cohesion: 0.18
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 19 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 20 - "gaujard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _latin_genre_approche(), lire_fiche(), _prix(), _texte()

### Community 21 - "georgesdelbard.py"
Cohesion: 0.17
Nodes (5): Adaptateur, lire_fiche(), _port(), _skus(), _texte()

### Community 22 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 23 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 24 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 25 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 26 - "actualiser.yml + bilan_run.py"
Cohesion: 0.14
Nodes (10): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, ecrire() (+2 more)

### Community 27 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 28 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 29 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 30 - "lejardindepascal.py"
Cohesion: 0.19
Nodes (5): Adaptateur, option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 31 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 32 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 33 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 34 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 35 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 36 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 37 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 38 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 39 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 40 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 41 - "rosesandreeve.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 42 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 43 - "http.py + aromaticulture.py"
Cohesion: 0.19
Nodes (3): ClientPoli, pause_refus(), Robots

### Community 44 - "aucoindufruit.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 45 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 46 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 47 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 48 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (9): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve (+1 more)

### Community 49 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 50 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 52 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 53 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 54 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 55 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 56 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 57 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 58 - "arboriverse.py + formatting.py"
Cohesion: 0.33
Nodes (4): Adaptateur, _texte(), Offre, Export

### Community 60 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 61 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 62 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 64 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 66 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 67 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 68 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 69 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 70 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 73 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 76 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 77 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 80 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 82 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 83 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 84 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 86 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 87 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 88 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 89 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 90 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 91 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 92 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 93 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 457 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + formatting.py` to `formatting.py`, `bakker.py + willemse.py`, `pepinierejardinforet.py`, `botanic.py`, `jardintropic.py`, `aatreeshop.py + aucoindufruit.py`, `alsagarden.py`, `clorofila.py`, `lagreentouch.py`, `lots.py + export.py`, `gaujard.py`, `georgesdelbard.py`, `heijnen.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `lamaisondubananier.py`, `lejardindepascal.py`, `naudet.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gammvert.py`, `jabouin.py`, `plantandstories.py`, `rosesandreeve.py`, `serreodelices.py`, `aucoindufruit.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `aquastore.py`, `aromaticulture.py`, `aromatiques.py`, `jardinerie.py`, `lejardindeau.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `planfor.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `hippuris.py`, `meillandrichardier.py`, `rayondeserre.py`, `SKILL.md`, `aatreeshop.py`, `plantesavenue.py`, `promessedefleurs.py`?**
  _High betweenness centrality (0.182) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 60 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06644838212634822 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`?**
  _High betweenness centrality (0.141) - this node is a cross-community bridge._
- **Are the 59 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Should `etape.yml` be split into smaller, more focused modules?**
  _Cohesion score 0.053426248548199766 - nodes in this community are weakly interconnected._