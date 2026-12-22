# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 112 files · ~116,939 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1750 nodes · 5221 edges · 110 communities (94 shown, 16 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 393 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52f470d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- heijnen.py + planfor.py
- jardintropic.py
- notions.py
- bdd.py + extraire_lot.py
- test_autre_espece.py + test_clorofila.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- corriger_offres.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- alsagarden.py
- clorofila.py
- aatreeshop.py
- COORDINATION.md
- gaujard.py + pepiniereauguste.py
- lagreentouch.py
- zfarm.py
- lots.py + export.py
- test_promessedefleurs.py
- lejardindesgazelles.py
- arboriverse.py + lesjardinssereins.py
- asimine.py
- gammvert.py
- lapepinieredufruitier.py
- leaderplant.py
- plantearomatique.py
- etape.yml
- arborescence.py
- aucoindufruit.py
- jardinecologique.py
- lamaisondubananier.py
- naudet.py
- pepinieresrouxel.py
- plantesshopping.py
- rosesandreeve.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- plantandstories.py
- promessedefleurs.py
- serreodelices.py
- test_jardintropic.py
- aromaticulture.py
- georgesdelbard.py
- test_type_quantite.py + test_zfarm.py
- jardindupicvert.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- aromatiques.py
- gaujard.py
- jabouin.py
- http.py + jardinerie.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- truffaut.py + http.py
- actualiser.yml
- croux.py
- foudebassin.py
- jardinerie.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- meillandrichardier.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- DEMARRAGE.md + lot.sh
- decrire_varietes.py
- PASSATION.md
- test_jardintropic.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- etape.yml + actualiser.sh
- bakker.py
- hippuris.py
- lejardindeau.py
- pepinieredelajarine.py
- promessedefleurs.py
- rayondeserre.py
- willemse.py
- plantesavenue.py
- SKILL.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- DEMARRAGE.md
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 280 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 142 edges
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

## Communities (110 total, 16 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.05
Nodes (31): _format(), _format(), _hauteur(), _format(), _port(), _port(), _skus(), _format() (+23 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (28): 3. Écrire l'adaptateur, _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee() (+20 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "heijnen.py + planfor.py"
Cohesion: 0.09
Nodes (11): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), Adaptateur (+3 more)

### Community 5 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 6 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 7 - "bdd.py + extraire_lot.py"
Cohesion: 0.13
Nodes (14): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+6 more)

### Community 8 - "test_autre_espece.py + test_clorofila.py"
Cohesion: 0.13
Nodes (8): Plante, Variete, AutreEspece, HorsPlante, plante(), AutreEspece, nommee(), plante()

### Community 9 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 10 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 11 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 12 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 13 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 14 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 15 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 16 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 17 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 18 - "gaujard.py + pepiniereauguste.py"
Cohesion: 0.14
Nodes (10): lire_fiche(), _prix(), _texte(), _hauteur(), _sans_zeros(), _lire(), _texte(), _format() (+2 more)

### Community 19 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 20 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 21 - "lots.py + export.py"
Cohesion: 0.18
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 22 - "test_promessedefleurs.py"
Cohesion: 0.27
Nodes (5): Collections, Formats, page(), plante(), releve()

### Community 23 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 24 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.23
Nodes (5): Adaptateur, _texte(), Adaptateur, Offre, Export

### Community 25 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 26 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 27 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 28 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 29 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 30 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 31 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 32 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 33 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 34 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 35 - "naudet.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 36 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 37 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 38 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 39 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 40 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 41 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 42 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 43 - "promessedefleurs.py"
Cohesion: 0.19
Nodes (4): Adaptateur, est_collection(), _fiches_validees(), tronc()

### Community 44 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 45 - "test_jardintropic.py"
Cohesion: 0.31
Nodes (4): Fiche, fiche(), Kits, plante()

### Community 47 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 48 - "test_type_quantite.py + test_zfarm.py"
Cohesion: 0.19
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 49 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 50 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 51 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 52 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 53 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 54 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 55 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 56 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 59 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 60 - "http.py + jardinerie.py"
Cohesion: 0.21
Nodes (3): Bloque, ClientPoli, pause_refus()

### Community 61 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 63 - "truffaut.py + http.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _port(), _texte()

### Community 64 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 66 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 67 - "jardinerie.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 68 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 69 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 71 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 72 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 74 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 75 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 76 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.20
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 77 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 78 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 79 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 80 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 82 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 83 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 87 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 90 - "promessedefleurs.py"
Cohesion: 0.22
Nodes (4): offre(), autres_genres(), contenant_pdf(), lire_collection()

### Community 93 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 95 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 96 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 97 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 99 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 100 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 102 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 103 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 106 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 107 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 519 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py + run.py`, `matching.py + DEMARRAGE.md`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `clorofila.py`, `aatreeshop.py`, `lagreentouch.py`, `zfarm.py`, `lejardindesgazelles.py`, `asimine.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `plantandstories.py`, `promessedefleurs.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `test_type_quantite.py + test_zfarm.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `truffaut.py + http.py`, `croux.py`, `foudebassin.py`, `jardinerie.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `lejardindeau.py`, `pepinieredelajarine.py`, `promessedefleurs.py`, `rayondeserre.py`, `willemse.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.172) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053266640340485276 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + jardinerie.py` to `formatting.py + run.py`, `matching.py + DEMARRAGE.md`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `clorofila.py`, `aatreeshop.py`, `lagreentouch.py`, `zfarm.py`, `lejardindesgazelles.py`, `arboriverse.py + lesjardinssereins.py`, `asimine.py`, `gammvert.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `lamaisondubananier.py`, `naudet.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `plantandstories.py`, `promessedefleurs.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `jabouin.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `truffaut.py + http.py`, `croux.py`, `foudebassin.py`, `jardinerie.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `decrire_varietes.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `lejardindeau.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.07171717171717172 - nodes in this community are weakly interconnected._