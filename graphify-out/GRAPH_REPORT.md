# Graph Report - scraper-pepiniere  (2026-12-22)

## Corpus Check
- 113 files · ~118,688 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 1775 nodes · 5281 edges · 107 communities (91 shown, 16 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 398 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `891d59b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + run.py
- lejardindesgazelles.py + plantesshopping.py
- etape.yml
- actualiser_mac.yml
- heijnen.py + planfor.py
- jardintropic.py
- bdd.py + test_clorofila.py
- matching.py
- notions.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_refus_temporaire.py + http.py
- pepinierejardinforet.py
- extraire_lot.py
- botanic.py
- corriger_offres.py
- alsagarden.py
- clorofila.py
- promessedefleurs.py
- aatreeshop.py
- asimine.py
- lapepinieredufruitier.py
- test_jardintropic.py
- test_promessedefleurs.py
- aromatiques.py + lesjardinssereins.py
- gaujard.py + lesjardinssereins.py
- pepinieresrouxel.py
- lots.py + export.py
- lagreentouch.py
- DEMARRAGE.md + etape.yml
- arboriverse.py + pepinieredelarz.py
- gammvert.py
- leaderplant.py
- plantearomatique.py
- matching.py + DEMARRAGE.md
- etape.yml
- test_willemse_bakker.py
- arborescence.py
- aucoindufruit.py
- jardinecologique.py
- rosesandreeve.py
- verdiagarden.py
- baisses.py
- attitudejardin.py
- fermedesaintemarthe.py
- jabouin.py
- plantandstories.py
- serreodelices.py
- aromaticulture.py
- georgesdelbard.py
- jardindupicvert.py
- lamaisondubananier.py
- santonine.py
- zfarm.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- aquastore.py
- gaujard.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- naudet.py
- decrire_varietes.py
- actualiser.yml
- bakker.py
- croux.py
- test_zfarm.py + test_type_quantite.py
- jardinnelumbo.py
- lafermedemargaux.py
- mapepiniere.py
- meillandrichardier.py
- pentyfruits.py
- promofleur.py
- ripaud.py
- vegetaleo.py
- willemse.py
- DEMARRAGE.md + verdict_essai.py
- COORDINATION.md
- PASSATION.md
- chateldesvivaces.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- truffaut.py + http.py
- DEMARRAGE.md + lot.sh
- foudebassin.py
- hippuris.py
- pepinieredelajarine.py
- rayondeserre.py
- SKILL.md
- test_autre_espece.py
- test_jardintropic.py
- plantesavenue.py
- COORDINATION.md
- actualiser.yml
- README.md
- test_type_quantite.py + formatting.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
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
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `ClientPoli`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/http.py

## Import Cycles
- None detected.

## Communities (107 total, 16 thin omitted)

### Community 0 - "formatting.py + run.py"
Cohesion: 0.06
Nodes (30): _format(), _format(), _port(), _port(), _skus(), _texte(), _format(), _format() (+22 more)

### Community 1 - "lejardindesgazelles.py + plantesshopping.py"
Cohesion: 0.05
Nodes (16): Adaptateur, _latin(), _prix(), _texte(), Adaptateur, _fmt_contenant(), _hauteur(), _slug() (+8 more)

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

### Community 6 - "bdd.py + test_clorofila.py"
Cohesion: 0.12
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Plante, Variete (+4 more)

### Community 7 - "matching.py"
Cohesion: 0.11
Nodes (16): autre_espece(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), especes_bdd(), est_candidat(), est_melange() (+8 more)

### Community 8 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 9 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.11
Nodes (7): Adaptateur, facturation(), _format(), _hauteur(), _prix(), _texte(), test_facturation()

### Community 10 - "test_refus_temporaire.py + http.py"
Cohesion: 0.13
Nodes (15): jeton_robot(), Robots, _vise_notre_robot(), client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire() (+7 more)

### Community 11 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 12 - "extraire_lot.py"
Cohesion: 0.14
Nodes (12): frais_port(), _frais_port(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire(), ecrire_especes() (+4 more)

### Community 13 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 14 - "corriger_offres.py"
Cohesion: 0.19
Nodes (4): Analyse, cle(), corriger_releve(), norm()

### Community 15 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 16 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 17 - "promessedefleurs.py"
Cohesion: 0.12
Nodes (7): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc()

### Community 18 - "aatreeshop.py"
Cohesion: 0.18
Nodes (9): Adaptateur, contenant(), declinaisons(), hauteur_de(), latin_de_page(), lot_de(), _n(), _prix() (+1 more)

### Community 19 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 20 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 21 - "test_jardintropic.py"
Cohesion: 0.15
Nodes (5): Kits, Lots, option(), Tailles, titre()

### Community 22 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 23 - "aromatiques.py + lesjardinssereins.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _texte(), Adaptateur, Offre, Export

### Community 24 - "gaujard.py + lesjardinssereins.py"
Cohesion: 0.13
Nodes (11): _format(), _format(), lire_fiche(), _prix(), _texte(), _sans_zeros(), _lire(), _texte() (+3 more)

### Community 25 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 26 - "lots.py + export.py"
Cohesion: 0.17
Nodes (7): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 27 - "lagreentouch.py"
Cohesion: 0.14
Nodes (8): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _port(), _producteur(), _texte()

### Community 28 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 29 - "arboriverse.py + pepinieredelarz.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _texte(), Adaptateur, _prix(), _texte(), ClientPoli

### Community 30 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 31 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 32 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 33 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 34 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 35 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 36 - "arborescence.py"
Cohesion: 0.17
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), _litres(), taille_arbo(), _texte()

### Community 37 - "aucoindufruit.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), _objet(), _texte()

### Community 38 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 39 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 40 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 41 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 42 - "attitudejardin.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _contenant(), _hauteur(), _prix(), _texte()

### Community 43 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 44 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 45 - "plantandstories.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _format_titre(), _hauteur(), _nb(), _texte()

### Community 46 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 48 - "georgesdelbard.py"
Cohesion: 0.23
Nodes (3): Adaptateur, lire_fiche(), _texte()

### Community 49 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 50 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 51 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 52 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 53 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 54 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 55 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 57 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 58 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 61 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 62 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 63 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 65 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.22
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 66 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 67 - "lafermedemargaux.py"
Cohesion: 0.31
Nodes (4): Adaptateur, _porte_greffe(), _texte(), _variete()

### Community 69 - "meillandrichardier.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 70 - "pentyfruits.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 72 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 73 - "vegetaleo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _latin(), _texte()

### Community 74 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 75 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.24
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 76 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 77 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 78 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 80 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 81 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 84 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 86 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 89 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 91 - "test_jardintropic.py"
Cohesion: 0.58
Nodes (3): Fiche, fiche(), plante()

### Community 92 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 93 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 94 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 95 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 97 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 98 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 99 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 100 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 101 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 102 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 103 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 104 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 105 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 526 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `aromatiques.py + lesjardinssereins.py` to `formatting.py + run.py`, `lejardindesgazelles.py + plantesshopping.py`, `heijnen.py + planfor.py`, `jardintropic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinierejardinforet.py`, `botanic.py`, `alsagarden.py`, `clorofila.py`, `promessedefleurs.py`, `aatreeshop.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieresrouxel.py`, `lagreentouch.py`, `arboriverse.py + pepinieredelarz.py`, `gammvert.py`, `leaderplant.py`, `plantearomatique.py`, `arborescence.py`, `aucoindufruit.py`, `jardinecologique.py`, `rosesandreeve.py`, `verdiagarden.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jabouin.py`, `plantandstories.py`, `serreodelices.py`, `aromaticulture.py`, `georgesdelbard.py`, `jardindupicvert.py`, `lamaisondubananier.py`, `santonine.py`, `zfarm.py`, `aquastore.py`, `gaujard.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `naudet.py`, `bakker.py`, `croux.py`, `jardinnelumbo.py`, `lafermedemargaux.py`, `mapepiniere.py`, `meillandrichardier.py`, `pentyfruits.py`, `promofleur.py`, `ripaud.py`, `vegetaleo.py`, `willemse.py`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `truffaut.py + http.py`, `foudebassin.py`, `hippuris.py`, `pepinieredelajarine.py`, `rayondeserre.py`, `SKILL.md`, `plantesavenue.py`, `test_type_quantite.py + formatting.py`?**
  _High betweenness centrality (0.212) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05546265328874025 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `DEMARRAGE.md + verdict_essai.py`, `actualiser_mac.yml`, `actualiser.yml + bilan_run.py`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lejardindesgazelles.py + plantesshopping.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053109713487071976 - nodes in this community are weakly interconnected._