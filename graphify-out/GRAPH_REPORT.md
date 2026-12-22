# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 113 files · ~118,363 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1773 nodes · 5278 edges · 111 communities (97 shown, 14 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1fcb3f3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- matching.py + DEMARRAGE.md
- etape.yml
- actualiser_mac.yml
- jardintropic.py
- notions.py
- test_refus_temporaire.py + http.py
- bdd.py + extraire_lot.py
- pepinierejardinforet.py
- corriger_offres.py
- pepiniereauguste.py + test_pepiniereauguste.py
- alsagarden.py
- botanic.py
- clorofila.py
- gaujard.py + pepiniereauguste.py
- asimine.py
- heijnen.py + formatting.py
- lapepinieredufruitier.py
- promessedefleurs.py
- test_jardintropic.py
- test_clorofila.py + test_autre_espece.py
- pepinieresrouxel.py
- test_promessedefleurs.py
- aatreeshop.py
- lagreentouch.py
- lots.py + export.py
- test_type_quantite.py + formatting.py
- gammvert.py
- leaderplant.py
- lejardindesgazelles.py
- plantearomatique.py
- etape.yml
- test_willemse_bakker.py
- arborescence.py
- aucoindufruit.py
- jardinecologique.py
- http.py + jardinerie.py
- lamaisondubananier.py
- plantesshopping.py
- rosesandreeve.py
- baisses.py
- DEMARRAGE.md + etape.yml
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- planfor.py
- plantandstories.py
- serreodelices.py
- arboriverse.py + lesjardinssereins.py
- aromaticulture.py
- georgesdelbard.py
- jardindupicvert.py
- santonine.py
- verdiagarden.py
- zfarm.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- remplacement.py + resume.py
- aquastore.py
- aromatiques.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- naudet.py
- decrire_varietes.py
- actualiser.yml
- bakker.py
- croux.py
- foudebassin.py
- jardinerie.py
- jardinnelumbo.py
- lafermedemargaux.py
- lesjardinsdhautiere.py
- mapepiniere.py
- meillandrichardier.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- truffaut.py + http.py
- vegetaleo.py
- willemse.py
- COORDINATION.md
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- test_zfarm.py + test_type_quantite.py
- DEMARRAGE.md + lot.sh
- hippuris.py
- pepinieredelajarine.py
- rayondeserre.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- test_autre_espece.py
- test_jardintropic.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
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
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py
- `3. Écrire l'adaptateur` --references--> `latin_sur_fiche()`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/matching.py

## Import Cycles
- None detected.

## Communities (111 total, 14 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.05
Nodes (29): _format(), _format(), _attribut(), _port(), _port(), _skus(), _format(), _format() (+21 more)

### Community 1 - "matching.py + DEMARRAGE.md"
Cohesion: 0.07
Nodes (27): _apres(), autre_espece(), candidat_nom_commun(), contient(), cultivar_cite(), _distance(), equivalence_utilisee(), especes_bdd() (+19 more)

### Community 2 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 3 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 4 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 5 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 6 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 7 - "bdd.py + extraire_lot.py"
Cohesion: 0.14
Nodes (13): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Faire un lot (5 étapes) (+5 more)

### Community 8 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 9 - "corriger_offres.py"
Cohesion: 0.17
Nodes (5): Analyse, cle(), corriger_releve(), lire(), norm()

### Community 10 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.14
Nodes (5): Adaptateur, facturation(), _prix(), _texte(), test_facturation()

### Community 11 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 12 - "botanic.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 13 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 14 - "gaujard.py + pepiniereauguste.py"
Cohesion: 0.12
Nodes (12): lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte(), _format_naudet(), _format() (+4 more)

### Community 15 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 16 - "heijnen.py + formatting.py"
Cohesion: 0.17
Nodes (8): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug(), noter_references()

### Community 17 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 18 - "promessedefleurs.py"
Cohesion: 0.14
Nodes (7): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), lire_collection(), tronc()

### Community 19 - "test_jardintropic.py"
Cohesion: 0.15
Nodes (5): Kits, Lots, option(), Tailles, titre()

### Community 20 - "test_clorofila.py + test_autre_espece.py"
Cohesion: 0.18
Nodes (5): Variete, HorsPlante, AutreEspece, nommee(), plante()

### Community 21 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 22 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 23 - "aatreeshop.py"
Cohesion: 0.16
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 24 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 25 - "lots.py + export.py"
Cohesion: 0.19
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 26 - "test_type_quantite.py + formatting.py"
Cohesion: 0.15
Nodes (9): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Export (+1 more)

### Community 27 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 28 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 29 - "lejardindesgazelles.py"
Cohesion: 0.20
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 30 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 31 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 32 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 33 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 34 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 35 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 36 - "http.py + jardinerie.py"
Cohesion: 0.16
Nodes (3): Bloque, ClientPoli, pause_refus()

### Community 37 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 38 - "plantesshopping.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _latin(), _port(), _prix(), _texte()

### Community 39 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 40 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 41 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 42 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 43 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 44 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 45 - "planfor.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _decoller(), _texte()

### Community 46 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 47 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 48 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.28
Nodes (4): Adaptateur, _texte(), Adaptateur, Offre

### Community 50 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 51 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 52 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 53 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 54 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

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

### Community 61 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 62 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 64 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 65 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 66 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 68 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 69 - "jardinerie.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 70 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 71 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 74 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 75 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 77 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 79 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 80 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 81 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 82 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 83 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 85 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 86 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 88 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 89 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 90 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 93 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 94 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 96 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 97 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 99 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 100 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 101 - "pepinieredelarz.py"
Cohesion: 0.38
Nodes (3): Adaptateur, _prix(), _texte()

### Community 102 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 103 - "actualiser.yml"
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

### Community 108 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 109 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 525 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `formatting.py + run.py`, `jardintropic.py`, `pepinierejardinforet.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `alsagarden.py`, `botanic.py`, `clorofila.py`, `asimine.py`, `heijnen.py + formatting.py`, `lapepinieredufruitier.py`, `promessedefleurs.py`, `pepinieresrouxel.py`, `aatreeshop.py`, `lagreentouch.py`, `test_type_quantite.py + formatting.py`, `gammvert.py`, `leaderplant.py`, `lejardindesgazelles.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `lamaisondubananier.py`, `plantesshopping.py`, `rosesandreeve.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `planfor.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `santonine.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `naudet.py`, `bakker.py`, `croux.py`, `foudebassin.py`, `jardinerie.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `lesjardinsdhautiere.py`, `mapepiniere.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `truffaut.py + http.py`, `vegetaleo.py`, `willemse.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `hippuris.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.212) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05491000227842333 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `DEMARRAGE.md + verdict_essai.py`, `actualiser.yml + bilan_run.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `matching.py + DEMARRAGE.md` be split into smaller, more focused modules?**
  _Cohesion score 0.07399577167019028 - nodes in this community are weakly interconnected._