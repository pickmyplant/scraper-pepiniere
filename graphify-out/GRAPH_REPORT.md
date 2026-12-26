# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 175 files · ~173,843 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2695 nodes · 7260 edges · 159 communities (110 shown, 49 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bf8455e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- attitudejardin.py
- lots.py + corriger_offres.py
- promessedefleurs.py + bakker.py
- test_tronc_age.py + baisses.py
- jardintropic.py + jabouin.py
- run.py + chutes.py
- test_chutes.py + chutes.py
- matching.py
- etape.yml
- test_doublons_prix_b.py
- test_pepinieredelajarine.py + test_doublons_prix_a.py
- pepiniereauguste.py + test_pepiniereauguste.py
- pepinieredelajarine.py + doublons-prix-a.md
- bdd.py + test_synonymes.py
- actualiser_mac.yml
- chateldesvivaces.py + plantesshopping.py
- botanic.py + jardindupicvert.py
- lagreentouch.py
- aucoindufruit.py + georgesdelbard.py
- test_couleurs.py
- test_planfor.py + test_autre_espece.py
- corriger_offres.py
- import_releve.js
- santonine.py + jardinnelumbo.py
- pepinierejardinforet.py
- lapepinieredufruitier.py
- plantandstories.py
- aatreeshop.py
- test_plantandstories.py
- arborescence.py
- clorofila.py
- heijnen.py
- naudet.py
- plantesavenue.py + pepinieredesfruitiers.py
- asimine.py
- planfor.py
- test_arborescence.py
- alsagarden.py
- lejardindepascal.py
- pepinieresrouxel.py
- test_refus_temporaire.py + test_etapes.py
- test_doublons_prix.py
- croux.py + lejardindesgazelles.py
- lejardindeau.py + lesjardinssereins.py
- test_formes_deux_prix.py
- test_lagreentouch.py
- senteursduquercy.py + santonine.py
- lamaisondubananier.py
- plantearomatique.py
- zfarm.py
- test_promessedefleurs.py
- test_rangements.py
- jardinecologique.py
- lafermedemargaux.py
- plantesshopping.py + truffaut.py
- rosesandreeve.py
- test_recherches.py
- gammvert.py
- leaderplant.py
- serreodelices.py
- decrire_varietes.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_willemse_bakker.py
- aromaticulture.py
- meillandrichardier.py
- verdiagarden.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- aquastore.py
- aromatiques.py
- jardindupicvert.py
- jardinerie.py
- lejardindesgazelles.py
- couleurs.py
- DEMARRAGE.md + lot.sh
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- fermedesaintemarthe.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_est_ecarte.py
- botanic.py
- gaujard.py
- lesjardinsdhautiere.py
- COORDINATION.md
- actualiser.yml
- actualiser.yml
- construire-map.py
- test_jardintropic.py
- test_rangements.py
- attitudejardin.py
- georgesdelbard.py
- hippuris.py
- recherches.py + planfor.py
- promofleur.py
- ripaud.py
- matching.py + DEMARRAGE.md
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- mapepiniere.py
- rouepepinieres.py
- vegetaleo.py
- http.py
- actualiser.yml
- etape.yml + actualiser.sh
- test_naudet.py
- pepinieredesfruitiers.py
- rayondeserre.py
- DEMARRAGE.md + verdict_essai.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_autre_espece.py
- test_lapepinieredufruitier.py
- foudebassin.py
- pepinieres_huchet.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_nom_tronque.py
- test_noms_entiers.py
- arboriverse.py
- test_autre_genre.py
- test_lagreentouch.py
- test_noms_mal_ranges.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- resume.py + DEMARRAGE.md
- verifier_couleurs.py
- test_import_releve.py
- test_nom_autre_fiche.py
- test_porte_greffe.py
- doublons-prix-dp-b.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_aucoindufruit.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 289 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `Plante` - 97 edges
7. `taille_contenant()` - 92 edges
8. `repartis()` - 89 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Causes` --references--> `hauteur_forme()`  [INFERRED]
  docs/doublons-prix-a.md → adapters/lejardindepascal.py
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (159 total, 49 thin omitted)

### Community 0 - "attitudejardin.py"
Cohesion: 0.06
Nodes (24): _contenant(), _hauteur(), _sans_supplement(), _texte(), _texte(), _texte(), _prix(), _texte() (+16 more)

### Community 1 - "lots.py + corriger_offres.py"
Cohesion: 0.06
Nodes (10): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+2 more)

### Community 2 - "promessedefleurs.py + bakker.py"
Cohesion: 0.05
Nodes (21): Adaptateur, _format(), groupe_de_varietes(), _texte(), Adaptateur, offre(), contenant_pdf(), est_collection() (+13 more)

### Community 3 - "test_tronc_age.py + baisses.py"
Cohesion: 0.07
Nodes (25): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+17 more)

### Community 4 - "jardintropic.py + jabouin.py"
Cohesion: 0.07
Nodes (22): _format(), lire_fiche(), _prix(), _texte(), _cle(), _grille(), _num(), _texte() (+14 more)

### Community 5 - "run.py + chutes.py"
Cohesion: 0.05
Nodes (21): acceptee_depuis(), Chute, juger(), precedents(), _cle(), garder_moins_chere(), _nombre(), raison() (+13 more)

### Community 6 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (15): compter(), ecartees_expres(), est_offre(), page(), voulue(), hors_plante(), melange_ecarte(), Regle (+7 more)

### Community 7 - "matching.py"
Cohesion: 0.09
Nodes (24): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+16 more)

### Community 8 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 9 - "test_doublons_prix_b.py"
Cohesion: 0.11
Nodes (11): adaptateur(), get(), Colonnes, fiche(), fichier(), JardinTropic, Libelles, Pages (+3 more)

### Community 10 - "test_pepinieredelajarine.py + test_doublons_prix_a.py"
Cohesion: 0.11
Nodes (13): Plante, Aatreeshop, deux_prix(), page(), Pascal, pascal(), VraiesPages, CitronPasLime (+5 more)

### Community 11 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 12 - "pepinieredelajarine.py + doublons-prix-a.md"
Cohesion: 0.07
Nodes (15): Adaptateur, _apres_nom(), _format(), _greffe_multiple(), _morceaux(), _nom(), _texte(), Causes (+7 more)

### Community 13 - "bdd.py + test_synonymes.py"
Cohesion: 0.09
Nodes (14): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+6 more)

### Community 14 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 15 - "chateldesvivaces.py + plantesshopping.py"
Cohesion: 0.10
Nodes (13): Adaptateur, _port(), _prix(), _texte(), _lire_format(), _produit_ld(), _texte(), _latin() (+5 more)

### Community 16 - "botanic.py + jardindupicvert.py"
Cohesion: 0.09
Nodes (14): _format(), _attribut(), _contenant(), fournisseur(), _hauteur(), _texte(), contenant_pv(), forme_pv() (+6 more)

### Community 17 - "lagreentouch.py"
Cohesion: 0.09
Nodes (14): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _moins_chere_par_decor() (+6 more)

### Community 18 - "aucoindufruit.py + georgesdelbard.py"
Cohesion: 0.10
Nodes (12): Adaptateur, _charge_next(), hauteur_taille(), latin_corrige(), _objet(), _texte(), lire_fiche(), _skus() (+4 more)

### Community 19 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 20 - "test_planfor.py + test_autre_espece.py"
Cohesion: 0.13
Nodes (8): Variete, HorsPlante, Especes, Formats, Groupes, lignes(), releve(), Varietes

### Community 21 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), cles()

### Community 22 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 23 - "santonine.py + jardinnelumbo.py"
Cohesion: 0.13
Nodes (5): Adaptateur, Adaptateur, Adaptateur, Adaptateur, Offre

### Community 24 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 25 - "lapepinieredufruitier.py"
Cohesion: 0.13
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 26 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 27 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 28 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 29 - "arborescence.py"
Cohesion: 0.13
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 30 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 31 - "heijnen.py"
Cohesion: 0.15
Nodes (9): Adaptateur, _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _n(), _prop() (+1 more)

### Community 32 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 33 - "plantesavenue.py + pepinieredesfruitiers.py"
Cohesion: 0.14
Nodes (9): _format(), _texte(), Adaptateur, _contenant(), _forme(), _hauteur(), _prix(), _texte() (+1 more)

### Community 34 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 35 - "planfor.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _variete_utile()

### Community 36 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 37 - "alsagarden.py"
Cohesion: 0.17
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 38 - "lejardindepascal.py"
Cohesion: 0.16
Nodes (7): Adaptateur, forme_jdp(), hauteur_forme(), option_grisee(), _prix(), _sans_zeros(), _texte()

### Community 39 - "pepinieresrouxel.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 40 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 41 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 42 - "croux.py + lejardindesgazelles.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _texte(), _fmt_contenant(), _hauteur(), lot()

### Community 43 - "lejardindeau.py + lesjardinssereins.py"
Cohesion: 0.15
Nodes (4): Adaptateur, Adaptateur, Adaptateur, ClientPoli

### Community 44 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 45 - "test_lagreentouch.py"
Cohesion: 0.15
Nodes (5): adaptateur(), CachePot, Lots, Page, produit()

### Community 46 - "senteursduquercy.py + santonine.py"
Cohesion: 0.16
Nodes (6): _num(), _texte(), _var(), Adaptateur, _texte(), InterditParRobots

### Community 47 - "lamaisondubananier.py"
Cohesion: 0.18
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 48 - "plantearomatique.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 49 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 50 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 52 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 53 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 55 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 56 - "test_recherches.py"
Cohesion: 0.24
Nodes (4): Base, Choix, Planfor, plante()

### Community 57 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 58 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 59 - "serreodelices.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 60 - "decrire_varietes.py + DEMARRAGE.md"
Cohesion: 0.21
Nodes (10): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme), extraire(), lire_site(), main(), metres() (+2 more)

### Community 61 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 62 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 63 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 65 - "meillandrichardier.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 66 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 67 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 69 - "aquastore.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 70 - "aromatiques.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _format(), _texte()

### Community 71 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 72 - "jardinerie.py"
Cohesion: 0.25
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 73 - "lejardindesgazelles.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 74 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 75 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.18
Nodes (9): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script (+1 more)

### Community 76 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 77 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 78 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 79 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 80 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 81 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 82 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 87 - "COORDINATION.md"
Cohesion: 0.17
Nodes (12): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+4 more)

### Community 88 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 89 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 91 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 95 - "hippuris.py"
Cohesion: 0.33
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 99 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 100 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 101 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 102 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 107 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 108 - "etape.yml + actualiser.sh"
Cohesion: 0.27
Nodes (8): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script

### Community 112 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 113 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 114 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 115 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 117 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 120 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 121 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 122 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 125 - "test_nom_tronque.py"
Cohesion: 0.29
Nodes (3): NomTronque, Obtenteur, plante()

### Community 131 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 132 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 133 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 134 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 135 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 136 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 137 - "resume.py + DEMARRAGE.md"
Cohesion: 0.40
Nodes (3): Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), lire(), main()

### Community 142 - "doublons-prix-dp-b.md"
Cohesion: 0.40
Nodes (4): Choix faits, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 143 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 144 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 145 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 863 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `santonine.py + jardinnelumbo.py` to `attitudejardin.py`, `lots.py + corriger_offres.py`, `promessedefleurs.py + bakker.py`, `test_tronc_age.py + baisses.py`, `jardintropic.py + jabouin.py`, `run.py + chutes.py`, `test_chutes.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `pepinieredelajarine.py + doublons-prix-a.md`, `chateldesvivaces.py + plantesshopping.py`, `botanic.py + jardindupicvert.py`, `lagreentouch.py`, `aucoindufruit.py + georgesdelbard.py`, `pepinierejardinforet.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `aatreeshop.py`, `arborescence.py`, `clorofila.py`, `heijnen.py`, `naudet.py`, `plantesavenue.py + pepinieredesfruitiers.py`, `asimine.py`, `planfor.py`, `alsagarden.py`, `lejardindepascal.py`, `pepinieresrouxel.py`, `croux.py + lejardindesgazelles.py`, `lejardindeau.py + lesjardinssereins.py`, `senteursduquercy.py + santonine.py`, `lamaisondubananier.py`, `plantearomatique.py`, `zfarm.py`, `jardinecologique.py`, `lafermedemargaux.py`, `plantesshopping.py + truffaut.py`, `rosesandreeve.py`, `gammvert.py`, `leaderplant.py`, `serreodelices.py`, `aromaticulture.py`, `meillandrichardier.py`, `verdiagarden.py`, `aquastore.py`, `aromatiques.py`, `jardindupicvert.py`, `jardinerie.py`, `lejardindesgazelles.py`, `test_chutes.py`, `fermedesaintemarthe.py`, `botanic.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `attitudejardin.py`, `georgesdelbard.py`, `hippuris.py`, `promofleur.py`, `ripaud.py`, `mapepiniere.py`, `rouepepinieres.py`, `vegetaleo.py`, `pepinieredesfruitiers.py`, `rayondeserre.py`, `SKILL.md`, `foudebassin.py`, `pepinieres_huchet.py`, `arboriverse.py`?**
  _High betweenness centrality (0.127) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `attitudejardin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06322624743677376 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`, `run.py + chutes.py`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lots.py + corriger_offres.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06315789473684211 - nodes in this community are weakly interconnected._