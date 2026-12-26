# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 173 files · ~173,252 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2674 nodes · 7223 edges · 160 communities (114 shown, 46 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1e35856`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- truffaut.py
- promessedefleurs.py + formatting.py
- lagreentouch.py + arborescence.py
- extraire_lot.py
- arborescence.py + lejardindesgazelles.py
- test_chutes.py + chutes.py
- http.py + test_refus_temporaire.py
- attitudejardin.py + pentyfruits.py
- planfor.py + test_recherches.py
- etape.yml
- bakker.py + willemse.py
- actualiser_mac.yml
- test_doublons_prix_b.py
- test_pepinieredelajarine.py + test_plantesavenue.py
- run.py + chutes.py
- test_naudet.py + lots.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_jardintropic.py
- test_couleurs.py
- test_doublons_prix_a.py + doublons_prix.py
- import_releve.js
- bdd.py + test_synonymes.py
- corriger_offres.py
- test_lagreentouch.py
- plantandstories.py
- pepinierejardinforet.py
- aatreeshop.py
- lagreentouch.py
- test_planfor.py + bdd.py
- test_plantandstories.py
- botanic.py
- lejardindepascal.py + doublons-prix-a.md
- test_arborescence.py
- arboriverse.py + lesjardinssereins.py
- clorofila.py
- georgesdelbard.py + lejardindeau.py
- test_doublons_prix.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- test_promessedefleurs.py
- alsagarden.py
- jardintropic.py
- naudet.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- test_tronc_age.py + formatting.py
- matching.py
- test_rangements.py
- lafermedemargaux.py
- truffaut.py + promessedefleurs.py
- asimine.py
- aucoindufruit.py
- gammvert.py
- jardintropic.py
- baisses.py + DEMARRAGE.md
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- lamaisondubananier.py
- plantearomatique.py
- test_offres_mal_classees.py
- jabouin.py
- leaderplant.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- aromaticulture.py
- fermedesaintemarthe.py
- jardindupicvert.py
- jardinecologique.py
- rosesandreeve.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- gaujard.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- zfarm.py
- DEMARRAGE.md + verdict_essai.py
- decrire_varietes.py
- actualiser.yml
- actualiser.yml
- etape.yml + actualiser.sh
- construire-map.py
- test_porte_greffe.py
- test_rangements.py
- aquastore.py
- attitudejardin.py
- croux.py
- heijnen.py
- heijnen.py
- promofleur.py
- COORDINATION.md
- matching.py + DEMARRAGE.md
- matching.py + DEMARRAGE.md
- PASSATION.md
- test_clorofila.py
- test_lapepinieredufruitier.py
- aromatiques.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- mapepiniere.py
- meillandrichardier.py
- ripaud.py
- senteursduquercy.py
- DEMARRAGE.md + lot.sh
- corriger_offres.py
- actualiser.yml
- chateldesvivaces.py
- hippuris.py
- rouepepinieres.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- matching.py
- test_attitudejardin.py
- pentyfruits.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rayondeserre.py
- COORDINATION.md
- matching.py
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- lejardindeau.py
- plantesavenue.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- verifier_couleurs.py
- test_attitudejardin.py
- test_aucoindufruit.py
- test_nom_autre_fiche.py
- pepinieres_huchet.py
- doublons-prix-dp-b.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_couleurs.py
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
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `quantite_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (160 total, 46 thin omitted)

### Community 0 - "truffaut.py"
Cohesion: 0.08
Nodes (7): _texte(), _prix(), _port(), _texte(), ClientPoli, InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 1 - "promessedefleurs.py + formatting.py"
Cohesion: 0.08
Nodes (22): _format(), _port(), forme_pv(), _port(), _prix(), _lot_naudet(), _format(), _format() (+14 more)

### Community 2 - "lagreentouch.py + arborescence.py"
Cohesion: 0.05
Nodes (40): _var(), contenant_arbo(), _litres(), taille_arbo(), _texte(), _texte(), _texte(), _prix() (+32 more)

### Community 3 - "extraire_lot.py"
Cohesion: 0.06
Nodes (13): Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), ecrire_especes(), main(), num(), main() (+5 more)

### Community 4 - "arborescence.py + lejardindesgazelles.py"
Cohesion: 0.05
Nodes (13): Adaptateur, _deplier(), FicheIllisible, page_entiere(), Adaptateur, _latin(), _texte(), Adaptateur (+5 more)

### Community 5 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 6 - "http.py + test_refus_temporaire.py"
Cohesion: 0.06
Nodes (23): jeton_robot(), pause_refus(), Robots, _vise_notre_robot(), charger(), lister(), test_enchainement(), test_etape_sans_reste() (+15 more)

### Community 7 - "attitudejardin.py + pentyfruits.py"
Cohesion: 0.05
Nodes (24): _format(), _format(), _hauteur(), _contenant(), _hauteur(), _sans_supplement(), _texte(), _format() (+16 more)

### Community 8 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (12): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), _lignes(), Varietes (+4 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "bakker.py + willemse.py"
Cohesion: 0.08
Nodes (11): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), quantite_de(), type_produit_de() (+3 more)

### Community 11 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 12 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 13 - "test_pepinieredelajarine.py + test_plantesavenue.py"
Cohesion: 0.11
Nodes (17): Plante, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes, lire() (+9 more)

### Community 14 - "run.py + chutes.py"
Cohesion: 0.09
Nodes (14): acceptee_depuis(), precedents(), ecrire_tsv(), Actualisation automatique (prix, stocks), sans Claude, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres), _adaptateurs() (+6 more)

### Community 15 - "test_naudet.py + lots.py"
Cohesion: 0.10
Nodes (8): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), Naudet, releve()

### Community 16 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 17 - "test_jardintropic.py"
Cohesion: 0.11
Nodes (9): Fiche, fiche(), Kits, Lots, Melanges, option(), plante(), Tailles (+1 more)

### Community 18 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 19 - "test_doublons_prix_a.py + doublons_prix.py"
Cohesion: 0.12
Nodes (11): _cle(), garder_moins_chere(), _nombre(), raison(), relire(), Aatreeshop, deux_prix(), page() (+3 more)

### Community 20 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 21 - "bdd.py + test_synonymes.py"
Cohesion: 0.12
Nodes (10): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+2 more)

### Community 22 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 23 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 24 - "plantandstories.py"
Cohesion: 0.12
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 25 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 26 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 27 - "lagreentouch.py"
Cohesion: 0.11
Nodes (9): Adaptateur, _assortiment(), _decor(), _format_titre(), _nb(), _nb_fiche(), _port(), _producteur() (+1 more)

### Community 28 - "test_planfor.py + bdd.py"
Cohesion: 0.16
Nodes (7): Variete, Especes, Formats, Groupes, lignes(), releve(), Varietes

### Community 29 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 30 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 31 - "lejardindepascal.py + doublons-prix-a.md"
Cohesion: 0.11
Nodes (11): Adaptateur, forme_jdp(), hauteur_forme(), _sans_zeros(), _texte(), Causes, En bref, Les deux colonnes : où en est-on (+3 more)

### Community 32 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 33 - "arboriverse.py + lesjardinssereins.py"
Cohesion: 0.16
Nodes (7): Adaptateur, Adaptateur, offre(), frais_port(), _frais_port(), Offre, Export

### Community 34 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 35 - "georgesdelbard.py + lejardindeau.py"
Cohesion: 0.13
Nodes (10): lire_fiche(), _port(), _skus(), _texte(), _lire_format(), _produit_ld(), _texte(), option_grisee() (+2 more)

### Community 36 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 37 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 38 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 39 - "test_promessedefleurs.py"
Cohesion: 0.22
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 40 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 41 - "jardintropic.py"
Cohesion: 0.12
Nodes (9): _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _repare() (+1 more)

### Community 42 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 43 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 44 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 45 - "test_tronc_age.py + formatting.py"
Cohesion: 0.16
Nodes (8): age_de(), circonference_de(), _segments(), Circonférence et âge, retirer_doublons_arrivee(), cles(), Colonnes, Lecture

### Community 46 - "matching.py"
Cohesion: 0.16
Nodes (10): autre_genre(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange(), nom_d_une_autre_fiche() (+2 more)

### Community 48 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 50 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 51 - "aucoindufruit.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), latin_corrige(), _objet()

### Community 52 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 53 - "jardintropic.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _est_bulbe(), _taille_adresse()

### Community 54 - "baisses.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 55 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 56 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 57 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 58 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 59 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 62 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 63 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 64 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 65 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 66 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 67 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 69 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 70 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 71 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 72 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 73 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 74 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 75 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 76 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 80 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 81 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 82 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 83 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 84 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 85 - "decrire_varietes.py"
Cohesion: 0.27
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 86 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 88 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 90 - "test_porte_greffe.py"
Cohesion: 0.24
Nodes (4): aatreeshop(), Aatreeshop, Margaux, margaux()

### Community 92 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 95 - "heijnen.py"
Cohesion: 0.24
Nodes (6): _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _prop()

### Community 96 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 98 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 99 - "matching.py + DEMARRAGE.md"
Cohesion: 0.24
Nodes (7): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 100 - "matching.py + DEMARRAGE.md"
Cohesion: 0.25
Nodes (7): autre_espece(), _autre_espece_latin(), especes_bdd(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Offres mal identifiées (variété notée par une couleur ou une forme), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 101 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 102 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 103 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 109 - "meillandrichardier.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _groupe(), _texte()

### Community 112 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 113 - "corriger_offres.py"
Cohesion: 0.24
Nodes (4): corriger_releve(), lignes_arrivee(), lire(), plantes_relevees()

### Community 114 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 116 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 118 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 119 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 120 - "matching.py"
Cohesion: 0.28
Nodes (5): hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 121 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 126 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 127 - "matching.py"
Cohesion: 0.25
Nodes (4): _distance(), _espece_d_une_autre_fiche(), latin_approche(), noms_latins()

### Community 128 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 129 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 138 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 139 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 140 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 141 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 142 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 143 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 149 - "doublons-prix-dp-b.md"
Cohesion: 0.40
Nodes (4): Choix faits, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 150 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 151 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 152 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 856 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + lesjardinssereins.py` to `truffaut.py`, `promessedefleurs.py + formatting.py`, `lagreentouch.py + arborescence.py`, `extraire_lot.py`, `arborescence.py + lejardindesgazelles.py`, `test_chutes.py + chutes.py`, `attitudejardin.py + pentyfruits.py`, `planfor.py + test_recherches.py`, `bakker.py + willemse.py`, `run.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `test_doublons_prix_a.py + doublons_prix.py`, `plantandstories.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `lejardindepascal.py + doublons-prix-a.md`, `clorofila.py`, `georgesdelbard.py + lejardindeau.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `jardintropic.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `test_tronc_age.py + formatting.py`, `lafermedemargaux.py`, `truffaut.py + promessedefleurs.py`, `asimine.py`, `aucoindufruit.py`, `gammvert.py`, `jardintropic.py`, `test_tronc_age.py`, `lamaisondubananier.py`, `plantearomatique.py`, `jabouin.py`, `leaderplant.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `fermedesaintemarthe.py`, `jardindupicvert.py`, `jardinecologique.py`, `rosesandreeve.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `attitudejardin.py`, `croux.py`, `heijnen.py`, `heijnen.py`, `promofleur.py`, `aromatiques.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `meillandrichardier.py`, `ripaud.py`, `senteursduquercy.py`, `chateldesvivaces.py`, `hippuris.py`, `rouepepinieres.py`, `SKILL.md`, `pentyfruits.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `pepinieredelarz.py`, `pepinieres_huchet.py`?**
  _High betweenness centrality (0.147) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `truffaut.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08142650999793857 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser.yml + bilan_run.py`, `actualiser_mac.yml`, `DEMARRAGE.md + verdict_essai.py`, `run.py + chutes.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `promessedefleurs.py + formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07746478873239436 - nodes in this community are weakly interconnected._