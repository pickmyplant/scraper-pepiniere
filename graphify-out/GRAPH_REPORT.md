# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 112 files · ~118,256 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1765 nodes · 5228 edges · 112 communities (89 shown, 23 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 395 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5ed67fc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- run.py
- formatting.py + pepinieredesfruitiers.py
- etape.yml
- matching.py + DEMARRAGE.md
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- lagreentouch.py
- http.py + test_refus_temporaire.py
- formatting.py + pepinieredelajarine.py
- jabouin.py + asimine.py
- notions.py
- test_lagreentouch.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- pepinierejardinforet.py
- bdd.py + extraire_lot.py
- corriger_offres.py
- test_type_quantite.py + formatting.py
- promessedefleurs.py + planfor.py
- alsagarden.py
- clorofila.py
- gammvert.py
- aatreeshop.py
- zfarm.py
- naudet.py
- rosesandreeve.py
- decrire_varietes.py + DEMARRAGE.md
- lots.py + export.py
- asimine.py
- lapepinieredufruitier.py
- leaderplant.py
- etape.yml
- jardinecologique.py
- plantearomatique.py
- verdiagarden.py
- baisses.py
- arborescence.py
- lamaisondubananier.py
- pepinieresrouxel.py
- plantesshopping.py
- test_autre_espece.py
- test_jardintropic.py
- attitudejardin.py
- fermedesaintemarthe.py
- gaujard.py
- jardindupicvert.py
- mapepiniere.py
- meillandrichardier.py
- plantandstories.py
- santonine.py
- serreodelices.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- aromaticulture.py
- aromatiques.py
- georgesdelbard.py
- lejardindepascal.py
- vegetaleo.py
- test_plantesavenue.py + bdd.py
- actualiser.yml
- heijnen.py
- lafermedemargaux.py
- lejardindeau.py
- lesjardinsdhautiere.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- PASSATION.md
- test_jardintropic.py
- chateldesvivaces.py
- croux.py
- jardinnelumbo.py
- pentyfruits.py
- planfor.py
- promofleur.py
- rouepepinieres.py
- DEMARRAGE.md + lot.sh
- etape.yml + actualiser.sh
- aucoindufruit.py
- hippuris.py
- pepinieredelajarine.py
- pepinieres_huchet.py
- senteursduquercy.py
- truffaut.py + http.py
- SKILL.md
- pepinieredesfruitiers.py
- plantesavenue.py
- rayondeserre.py
- willemse.py
- COORDINATION.md
- actualiser.yml
- README.md
- arboriverse.py
- bakker.py
- foudebassin.py
- DEMARRAGE.md
- actualiser.yml
- lesjardinssereins.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_jardintropic.py
- gaujard.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 278 edges
2. `ClientPoli` - 213 edges
3. `prix_fr()` - 142 edges
4. `contenant()` - 128 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `hauteur()` - 65 edges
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

## Communities (112 total, 23 thin omitted)

### Community 0 - "run.py"
Cohesion: 0.06
Nodes (32): _texte(), _texte(), _texte(), _objet(), _texte(), _texte(), _texte(), _skus() (+24 more)

### Community 1 - "formatting.py + pepinieredesfruitiers.py"
Cohesion: 0.13
Nodes (13): _port(), _port(), _prop(), _format(), _texte(), _forme(), _port(), forme() (+5 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "matching.py + DEMARRAGE.md"
Cohesion: 0.08
Nodes (23): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+15 more)

### Community 4 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 5 - "lejardindesgazelles.py + jardinerie.py"
Cohesion: 0.09
Nodes (10): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+2 more)

### Community 6 - "jardintropic.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 7 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 8 - "http.py + test_refus_temporaire.py"
Cohesion: 0.10
Nodes (16): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes() (+8 more)

### Community 9 - "formatting.py + pepinieredelajarine.py"
Cohesion: 0.08
Nodes (12): _format(), _format(), _format(), _format(), _format(), _contenant(), _hauteur(), _format() (+4 more)

### Community 10 - "jabouin.py + asimine.py"
Cohesion: 0.09
Nodes (15): _hauteur(), hauteur_taille(), _format(), _contenant(), _hauteur(), Adaptateur, _cle(), _grille() (+7 more)

### Community 11 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 12 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 13 - "botanic.py"
Cohesion: 0.13
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.13
Nodes (6): Adaptateur, facturation(), _prix(), _texte(), test_facturation(), test_scion_fort_et_preforme()

### Community 15 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 16 - "bdd.py + extraire_lot.py"
Cohesion: 0.15
Nodes (13): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Variete, Faire un lot (5 étapes) (+5 more)

### Community 17 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 18 - "test_type_quantite.py + formatting.py"
Cohesion: 0.11
Nodes (7): frais_port(), _frais_port(), type_produit_de(), Export, Quantite, TypeProduit, test_conditionnement_et_hauteur()

### Community 19 - "promessedefleurs.py + planfor.py"
Cohesion: 0.13
Nodes (7): _decoller(), _texte(), Adaptateur, _fiches_validees(), noter_references(), quantite_de(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 20 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 21 - "clorofila.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 22 - "gammvert.py"
Cohesion: 0.18
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 23 - "aatreeshop.py"
Cohesion: 0.16
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 24 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 25 - "naudet.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _format_naudet(), _txt()

### Community 26 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 27 - "decrire_varietes.py + DEMARRAGE.md"
Cohesion: 0.20
Nodes (10): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme), extraire(), lire_site(), main(), metres() (+2 more)

### Community 28 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 29 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 30 - "lapepinieredufruitier.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 31 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 32 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 33 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 34 - "plantearomatique.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 35 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 36 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 37 - "arborescence.py"
Cohesion: 0.19
Nodes (5): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo()

### Community 38 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 39 - "pepinieresrouxel.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 40 - "plantesshopping.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _port(), _prix()

### Community 41 - "test_autre_espece.py"
Cohesion: 0.21
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 42 - "test_jardintropic.py"
Cohesion: 0.31
Nodes (4): Fiche, fiche(), Kits, plante()

### Community 43 - "attitudejardin.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _contenant(), _hauteur(), _prix()

### Community 44 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 45 - "gaujard.py"
Cohesion: 0.19
Nodes (4): Adaptateur, lire_fiche(), _prix(), _texte()

### Community 46 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 48 - "meillandrichardier.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 49 - "plantandstories.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb()

### Community 50 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 51 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 52 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 53 - "remplacement.py + resume.py"
Cohesion: 0.22
Nodes (6): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), main(), plages(), valeurs(), lire(), main()

### Community 54 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 56 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 57 - "georgesdelbard.py"
Cohesion: 0.21
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 58 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 59 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 60 - "test_plantesavenue.py + bdd.py"
Cohesion: 0.29
Nodes (9): Plante, lire(), test_age_et_label_en_notes(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+1 more)

### Community 61 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 62 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 63 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 64 - "lejardindeau.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _lire_format(), _produit_ld()

### Community 66 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 67 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 68 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 69 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 70 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 71 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 74 - "pentyfruits.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _contenant(), _en_tete()

### Community 77 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 78 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 79 - "etape.yml + actualiser.sh"
Cohesion: 0.24
Nodes (7): env, BRANCHE, name, echec_non_lance(), lancer_lot(), actualiser.sh script, publier_releves.sh script

### Community 81 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 86 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 88 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 91 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 92 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 93 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 97 - "DEMARRAGE.md"
Cohesion: 0.38
Nodes (6): Actualisation automatique (prix, stocks), sans Claude, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 98 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 101 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 102 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 103 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 104 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 105 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 106 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 107 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 108 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 528 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `formatting.py + pepinieredesfruitiers.py` to `run.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `lagreentouch.py`, `formatting.py + pepinieredelajarine.py`, `jabouin.py + asimine.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `test_type_quantite.py + formatting.py`, `promessedefleurs.py + planfor.py`, `alsagarden.py`, `clorofila.py`, `gammvert.py`, `aatreeshop.py`, `zfarm.py`, `naudet.py`, `rosesandreeve.py`, `asimine.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `jardinecologique.py`, `plantearomatique.py`, `verdiagarden.py`, `arborescence.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gaujard.py`, `jardindupicvert.py`, `mapepiniere.py`, `meillandrichardier.py`, `plantandstories.py`, `santonine.py`, `serreodelices.py`, `aquastore.py`, `aromaticulture.py`, `aromatiques.py`, `georgesdelbard.py`, `lejardindepascal.py`, `vegetaleo.py`, `heijnen.py`, `lafermedemargaux.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `jardinnelumbo.py`, `pentyfruits.py`, `planfor.py`, `promofleur.py`, `rouepepinieres.py`, `aucoindufruit.py`, `hippuris.py`, `pepinieredelajarine.py`, `pepinieres_huchet.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `SKILL.md`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `rayondeserre.py`, `willemse.py`, `arboriverse.py`, `bakker.py`, `foudebassin.py`, `lesjardinssereins.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.195) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05528717122920022 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `run.py` to `formatting.py + pepinieredesfruitiers.py`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `lagreentouch.py`, `http.py + test_refus_temporaire.py`, `formatting.py + pepinieredelajarine.py`, `jabouin.py + asimine.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `promessedefleurs.py + planfor.py`, `alsagarden.py`, `clorofila.py`, `gammvert.py`, `aatreeshop.py`, `zfarm.py`, `naudet.py`, `rosesandreeve.py`, `decrire_varietes.py + DEMARRAGE.md`, `asimine.py`, `lapepinieredufruitier.py`, `leaderplant.py`, `jardinecologique.py`, `plantearomatique.py`, `verdiagarden.py`, `arborescence.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantesshopping.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `gaujard.py`, `jardindupicvert.py`, `mapepiniere.py`, `meillandrichardier.py`, `plantandstories.py`, `santonine.py`, `serreodelices.py`, `aquastore.py`, `aromaticulture.py`, `aromatiques.py`, `georgesdelbard.py`, `lejardindepascal.py`, `vegetaleo.py`, `heijnen.py`, `lafermedemargaux.py`, `lejardindeau.py`, `lesjardinsdhautiere.py`, `ripaud.py`, `chateldesvivaces.py`, `croux.py`, `jardinnelumbo.py`, `pentyfruits.py`, `planfor.py`, `promofleur.py`, `rouepepinieres.py`, `aucoindufruit.py`, `hippuris.py`, `pepinieredelajarine.py`, `pepinieres_huchet.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `SKILL.md`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `rayondeserre.py`, `willemse.py`, `arboriverse.py`, `bakker.py`, `foudebassin.py`, `lesjardinssereins.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + pepinieredesfruitiers.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13350340136054423 - nodes in this community are weakly interconnected._