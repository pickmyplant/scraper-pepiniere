# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 113 files · ~117,794 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1765 nodes · 5263 edges · 113 communities (94 shown, 19 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 397 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0504030`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- lejardindesgazelles.py + jardinerie.py
- jardintropic.py
- lots.py + test_jardintropic.py
- notions.py
- bdd.py + extraire_lot.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- corriger_offres.py
- botanic.py
- pepiniereauguste.py + test_pepiniereauguste.py
- clorofila.py
- promessedefleurs.py
- aatreeshop.py
- asimine.py
- lapepinieredufruitier.py
- alsagarden.py
- gaujard.py + lesjardinssereins.py
- zfarm.py
- test_type_quantite.py + test_zfarm.py
- gammvert.py
- heijnen.py
- lagreentouch.py
- leaderplant.py
- etape.yml
- run.py
- test_promessedefleurs.py
- arborescence.py
- jardinecologique.py
- lamaisondubananier.py
- pepinieredelarz.py + http.py
- pepinieresrouxel.py
- plantearomatique.py
- rosesandreeve.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- serreodelices.py
- test_autre_espece.py + bdd.py
- aromaticulture.py
- georgesdelbard.py
- jardindupicvert.py
- lafermedemargaux.py
- plantesshopping.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- test_willemse_bakker.py
- aquastore.py
- aromatiques.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- naudet.py
- decrire_varietes.py
- actualiser.yml
- etape.yml + actualiser.sh
- aucoindufruit.py
- croux.py
- foudebassin.py
- jardinnelumbo.py
- mapepiniere.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- remplacement.py + resume.py
- PASSATION.md
- test_jardintropic.py
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- test_clorofila.py
- bakker.py
- hippuris.py
- lesjardinssereins.py + formatting.py
- meillandrichardier.py
- pepinieredelajarine.py
- rayondeserre.py
- willemse.py
- test_jardintropic.py
- plantesavenue.py
- SKILL.md
- COORDINATION.md
- actualiser.yml
- README.md
- arboriverse.py
- truffaut.py + http.py
- DEMARRAGE.md
- actualiser.yml
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- bilan_run.py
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

## Communities (113 total, 19 thin omitted)

### Community 0 - "formatting.py"
Cohesion: 0.06
Nodes (29): _format(), _objet(), _format(), _port(), _port(), _skus(), _contenant(), _texte() (+21 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (28): 3. Écrire l'adaptateur, _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee() (+20 more)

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

### Community 6 - "lots.py + test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Plante, ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer() (+1 more)

### Community 7 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 8 - "bdd.py + extraire_lot.py"
Cohesion: 0.13
Nodes (14): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), frais_port(), _frais_port() (+6 more)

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

### Community 14 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 15 - "promessedefleurs.py"
Cohesion: 0.12
Nodes (7): Adaptateur, offre(), autres_genres(), contenant_pdf(), est_collection(), _fiches_validees(), tronc()

### Community 16 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 17 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 18 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 19 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 20 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.13
Nodes (10): hauteur_taille(), lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte(), _format_naudet() (+2 more)

### Community 21 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 22 - "test_type_quantite.py + test_zfarm.py"
Cohesion: 0.15
Nodes (5): quantite_de(), type_produit_de(), Quantite, TypeProduit, test_conditionnement_et_hauteur()

### Community 23 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 24 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 25 - "lagreentouch.py"
Cohesion: 0.16
Nodes (7): Adaptateur, _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 26 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 27 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 28 - "run.py"
Cohesion: 0.17
Nodes (7): _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), hors_plante(), journal(), main(), nature_erreur()

### Community 29 - "test_promessedefleurs.py"
Cohesion: 0.30
Nodes (5): Collections, Formats, page(), plante(), releve()

### Community 30 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 31 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 32 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 33 - "pepinieredelarz.py + http.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _prix(), _texte(), ClientPoli, pause_refus()

### Community 34 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 36 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 37 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 38 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 39 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 40 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 41 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 42 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 43 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 44 - "test_autre_espece.py + bdd.py"
Cohesion: 0.22
Nodes (4): Variete, AutreEspece, HorsPlante, plante()

### Community 46 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 47 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 48 - "lafermedemargaux.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 49 - "plantesshopping.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _port(), _prix(), _texte()

### Community 50 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 51 - "vegetaleo.py"
Cohesion: 0.22
Nodes (4): Adaptateur, _latin(), _port(), _texte()

### Community 52 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 53 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 54 - "test_willemse_bakker.py"
Cohesion: 0.29
Nodes (6): DeuxSites, f(), f(), f(), f(), releve()

### Community 55 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 56 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 58 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 59 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 62 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 63 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 64 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 65 - "aucoindufruit.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _charge_next(), _texte()

### Community 67 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 68 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 70 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 72 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 73 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 74 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 75 - "remplacement.py + resume.py"
Cohesion: 0.27
Nodes (5): main(), plages(), valeurs(), lire(), main()

### Community 76 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 77 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 78 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 80 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 81 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 83 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 84 - "test_clorofila.py"
Cohesion: 0.40
Nodes (3): AutreEspece, nommee(), plante()

### Community 86 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 87 - "lesjardinssereins.py + formatting.py"
Cohesion: 0.39
Nodes (3): Adaptateur, Offre, Export

### Community 92 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 93 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 94 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 95 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 96 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 97 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 100 - "DEMARRAGE.md"
Cohesion: 0.33
Nodes (5): Actualisation automatique (prix, stocks), sans Claude, Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres)

### Community 101 - "actualiser.yml"
Cohesion: 0.29
Nodes (6): env, BRANCHE, name, permissions, actions, contents

### Community 102 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 103 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 104 - "bilan_run.py"
Cohesion: 0.40
Nodes (3): ecrire(), fusionner(), resumer()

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

### Community 109 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 110 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 521 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `lesjardinssereins.py + formatting.py` to `formatting.py`, `matching.py + DEMARRAGE.md`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `clorofila.py`, `promessedefleurs.py`, `aatreeshop.py`, `asimine.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `zfarm.py`, `test_type_quantite.py + test_zfarm.py`, `gammvert.py`, `heijnen.py`, `lagreentouch.py`, `leaderplant.py`, `arborescence.py`, `jardinecologique.py`, `lamaisondubananier.py`, `pepinieredelarz.py + http.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `aucoindufruit.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `plantesavenue.py`, `arboriverse.py`, `truffaut.py + http.py`?**
  _High betweenness centrality (0.174) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05620587142326273 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `pepinieredelarz.py + http.py` to `formatting.py`, `matching.py + DEMARRAGE.md`, `lejardindesgazelles.py + jardinerie.py`, `jardintropic.py`, `pepinierejardinforet.py`, `botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `clorofila.py`, `promessedefleurs.py`, `aatreeshop.py`, `asimine.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `zfarm.py`, `gammvert.py`, `heijnen.py`, `lagreentouch.py`, `leaderplant.py`, `arborescence.py`, `jardinecologique.py`, `lamaisondubananier.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lafermedemargaux.py`, `plantesshopping.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `decrire_varietes.py`, `aucoindufruit.py`, `croux.py`, `foudebassin.py`, `jardinnelumbo.py`, `mapepiniere.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `bakker.py`, `hippuris.py`, `lesjardinssereins.py + formatting.py`, `meillandrichardier.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `willemse.py`, `plantesavenue.py`, `arboriverse.py`, `truffaut.py + http.py`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.07171717171717172 - nodes in this community are weakly interconnected._