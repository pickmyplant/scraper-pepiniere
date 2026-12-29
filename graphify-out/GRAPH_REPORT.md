# Graph Report - scraper-pepiniere  (2026-12-29)

## Corpus Check
- 177 files · ~174,876 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2722 nodes · 7309 edges · 174 communities (115 shown, 59 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 443 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5522099`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + plantesavenue.py
- pepinieres_huchet.py + formatting.py
- bdd.py + corriger_offres.py
- aatreeshop.py + arborescence.py
- lagreentouch.py + heijnen.py
- test_tronc_age.py + baisses.py
- test_planfor.py + test_pepinieredelajarine.py
- test_chutes.py + chutes.py
- promessedefleurs.py + willemse.py
- planfor.py + test_recherches.py
- etape.yml
- matching.py
- run.py + chutes.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- test_doublons_prix_b.py
- lots.py + test_jardintropic.py
- test_couleurs.py
- test_doublons_prix_a.py + doublons_prix.py
- import_releve.js
- vegetaleo.py + arboriverse.py
- corriger_offres.py
- lagreentouch.py
- jardintropic.py
- pepinierejardinforet.py
- test_plantandstories.py
- lejardindepascal.py + doublons-prix-a.md
- test_synonymes.py + bdd.py
- test_arborescence.py
- clorofila.py
- test_refus_temporaire.py + test_etapes.py
- test_doublons_prix.py
- lapepinieredufruitier.py
- plantandstories.py
- truffaut.py + plantesavenue.py
- test_formes_deux_prix.py
- test_lagreentouch.py
- alsagarden.py
- ripaud.py + chateldesvivaces.py
- naudet.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- DEMARRAGE.md + verdict_essai.py
- test_promessedefleurs.py
- test_rangements.py
- asimine.py
- aucoindufruit.py
- heijnen.py
- leaderplant.py
- etape.yml
- notions.py
- test_willemse_bakker.py
- lejardindesgazelles.py + gammvert.py
- meillandrichardier.py + http.py
- plantearomatique.py
- verdiagarden.py
- http.py + test_robots.py
- actualiser.yml + bilan_run.py
- test_offres_mal_classees.py
- test_rangements.py
- arborescence.py
- gammvert.py
- lafermedemargaux.py
- serreodelices.py
- couleurs.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- attitudejardin.py
- botanic.py
- fermedesaintemarthe.py
- jardinecologique.py
- lamaisondubananier.py
- lejardindesgazelles.py
- plantesshopping.py
- rosesandreeve.py
- actualiser.yml
- verifier_couleurs.py
- test_est_ecarte.py
- botanic.py
- gaujard.py
- jardindupicvert.py
- lesjardinsdhautiere.py
- santonine.py
- zfarm.py
- actualiser.yml
- actualiser.yml
- etape.yml + actualiser.sh
- construire-map.py
- test_jardintropic.py
- aquastore.py
- jardinerie.py
- jardintropic.py
- promofleur.py
- COORDINATION.md
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- croux.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- senteursduquercy.py
- http.py
- DEMARRAGE.md
- actualiser.yml
- test_naudet.py
- test_nom_tronque.py
- hippuris.py
- mapepiniere.py
- pepinieredesfruitiers.py
- planfor.py + truffaut.py
- rouepepinieres.py
- SKILL.md
- couleurs.py + verifier_couleurs.py
- matching.py + DEMARRAGE.md
- test_attitudejardin.py
- test_autre_espece.py
- test_lapepinieredufruitier.py
- aatreeshop.py
- georgesdelbard.py
- pentyfruits.py
- pepinieres_huchet.py
- rayondeserre.py
- COORDINATION.md
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- bakker.py
- lejardindeau.py
- lejardindeau.py
- matching.py
- test_autre_genre.py
- test_formes_seules.py
- test_lagreentouch.py
- test_noms_mal_ranges.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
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
- test_synonymes_partages.py
- test_arborescence.py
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
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (174 total, 59 thin omitted)

### Community 0 - "formatting.py + plantesavenue.py"
Cohesion: 0.08
Nodes (24): _format(), _format(), groupe_de_varietes(), _port(), contenant_pv(), forme_pv(), _texte(), _lot_naudet() (+16 more)

### Community 1 - "pepinieres_huchet.py + formatting.py"
Cohesion: 0.08
Nodes (15): _var(), _texte(), _prix(), _texte(), _variete(), _texte(), _texte(), _nombre() (+7 more)

### Community 2 - "bdd.py + corriger_offres.py"
Cohesion: 0.06
Nodes (12): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), _liste(), _lignes(), corriger_releve(), lignes_arrivee() (+4 more)

### Community 3 - "aatreeshop.py + arborescence.py"
Cohesion: 0.05
Nodes (37): contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), porte_greffe(), _prix() (+29 more)

### Community 4 - "lagreentouch.py + heijnen.py"
Cohesion: 0.05
Nodes (27): _texte(), _texte(), _texte(), _texte(), _contenant(), _hauteur(), _jsonld(), _prop() (+19 more)

### Community 5 - "test_tronc_age.py + baisses.py"
Cohesion: 0.07
Nodes (23): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+15 more)

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (15): Plante, Variete, HorsPlante, CitronPasLime, BonnePlante, Formats, ligne(), releve() (+7 more)

### Community 7 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (15): compter(), ecartees_expres(), est_offre(), page(), voulue(), hors_plante(), melange_ecarte(), Regle (+7 more)

### Community 8 - "promessedefleurs.py + willemse.py"
Cohesion: 0.06
Nodes (14): Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc(), Adaptateur, _texte() (+6 more)

### Community 9 - "planfor.py + test_recherches.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), Varietes, Base (+3 more)

### Community 10 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 11 - "matching.py"
Cohesion: 0.08
Nodes (21): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+13 more)

### Community 12 - "run.py + chutes.py"
Cohesion: 0.08
Nodes (16): acceptee_depuis(), Chute, juger(), precedents(), Actualisation automatique (prix, stocks), sans Claude, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière, Vente par lot (colonne Q « Lot » d'Offres) (+8 more)

### Community 13 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 14 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 15 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 16 - "lots.py + test_jardintropic.py"
Cohesion: 0.09
Nodes (9): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), AdresseCoupee (+1 more)

### Community 17 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 18 - "test_doublons_prix_a.py + doublons_prix.py"
Cohesion: 0.12
Nodes (10): _cle(), garder_moins_chere(), _nombre(), raison(), Aatreeshop, deux_prix(), page(), Pascal (+2 more)

### Community 19 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 20 - "vegetaleo.py + arboriverse.py"
Cohesion: 0.13
Nodes (6): Adaptateur, Adaptateur, Adaptateur, Adaptateur, _latin(), Offre

### Community 21 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 22 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _moins_chere_par_decor(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 23 - "jardintropic.py"
Cohesion: 0.11
Nodes (7): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _taille_adresse()

### Community 24 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 25 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 26 - "lejardindepascal.py + doublons-prix-a.md"
Cohesion: 0.11
Nodes (11): Adaptateur, forme_jdp(), hauteur_forme(), _sans_zeros(), _texte(), Causes, En bref, Les deux colonnes : où en est-on (+3 more)

### Community 27 - "test_synonymes.py + bdd.py"
Cohesion: 0.13
Nodes (8): _couper(), lire_synonymes(), lire_varietes(), ecrire_especes(), main(), num(), plante(), Synonymes

### Community 28 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 29 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 30 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 31 - "test_doublons_prix.py"
Cohesion: 0.18
Nodes (4): gardes(), offre(), Regle, Releve

### Community 32 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 33 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 34 - "truffaut.py + plantesavenue.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _texte(), Adaptateur, Refus

### Community 35 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 36 - "test_lagreentouch.py"
Cohesion: 0.15
Nodes (5): adaptateur(), CachePot, Lots, Page, produit()

### Community 37 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 38 - "ripaud.py + chateldesvivaces.py"
Cohesion: 0.15
Nodes (4): Adaptateur, _texte(), Adaptateur, _texte()

### Community 39 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 40 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 41 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 42 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.14
Nodes (10): Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Nouvelle pépinière, Règles ajoutées le 29/12/2026 (qualité des offres du grand relevé), État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026) (+2 more)

### Community 43 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 45 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 46 - "aucoindufruit.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _charge_next(), hauteur_taille(), latin_corrige(), _objet()

### Community 47 - "heijnen.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _charpentes(), _fiche(), _n(), _slug()

### Community 48 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 49 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 50 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 51 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 52 - "lejardindesgazelles.py + gammvert.py"
Cohesion: 0.14
Nodes (5): _contenant(), _fmt_contenant(), _hauteur(), _texte(), _texte()

### Community 53 - "meillandrichardier.py + http.py"
Cohesion: 0.19
Nodes (5): Adaptateur, contenant_mr(), _groupe(), _texte(), ClientPoli

### Community 55 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 56 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 57 - "actualiser.yml + bilan_run.py"
Cohesion: 0.15
Nodes (10): Règles essentielles, env, BRANCHE, name, permissions, actions, contents, ecrire() (+2 more)

### Community 60 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 61 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 62 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 63 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 64 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 65 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 66 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 67 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 69 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 70 - "botanic.py"
Cohesion: 0.23
Nodes (5): _attribut(), _contenant(), fournisseur(), _hauteur(), _texte()

### Community 71 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 72 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 73 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 75 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 76 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 77 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 78 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 84 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 85 - "zfarm.py"
Cohesion: 0.26
Nodes (5): Adaptateur, bareme(), conditionnement(), _prix_api(), _texte()

### Community 86 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 87 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 88 - "etape.yml + actualiser.sh"
Cohesion: 0.21
Nodes (9): env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, echec_non_lance(), lancer_lot(), actualiser.sh script (+1 more)

### Community 90 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 91 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 92 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 93 - "jardintropic.py"
Cohesion: 0.24
Nodes (5): _format(), _format_option(), _format_titre(), _repare(), _txt()

### Community 95 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 96 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 97 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 98 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 99 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 107 - "DEMARRAGE.md"
Cohesion: 0.31
Nodes (8): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Faire un lot (5 étapes), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme), Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme)

### Community 108 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 110 - "test_nom_tronque.py"
Cohesion: 0.27
Nodes (3): NomTronque, Obtenteur, plante()

### Community 111 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 114 - "planfor.py + truffaut.py"
Cohesion: 0.22
Nodes (4): _contenant(), _texte(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 116 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 117 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 118 - "matching.py + DEMARRAGE.md"
Cohesion: 0.28
Nodes (6): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 119 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 121 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 123 - "georgesdelbard.py"
Cohesion: 0.32
Nodes (4): lire_fiche(), _port(), _skus(), _texte()

### Community 127 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 128 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 129 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 134 - "lejardindeau.py"
Cohesion: 0.43
Nodes (3): _lire_format(), _produit_ld(), _texte()

### Community 136 - "matching.py"
Cohesion: 0.33
Nodes (4): hors_plante(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 144 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 145 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.33
Nodes (4): Branche commune, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 146 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 147 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 148 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 149 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 150 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 151 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 156 - "doublons-prix-dp-b.md"
Cohesion: 0.40
Nodes (4): Choix faits, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 157 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 158 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 159 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 877 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **59 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `vegetaleo.py + arboriverse.py` to `formatting.py + plantesavenue.py`, `pepinieres_huchet.py + formatting.py`, `bdd.py + corriger_offres.py`, `aatreeshop.py + arborescence.py`, `lagreentouch.py + heijnen.py`, `test_tronc_age.py + baisses.py`, `test_chutes.py + chutes.py`, `promessedefleurs.py + willemse.py`, `planfor.py + test_recherches.py`, `run.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `test_doublons_prix_a.py + doublons_prix.py`, `lagreentouch.py`, `jardintropic.py`, `pepinierejardinforet.py`, `lejardindepascal.py + doublons-prix-a.md`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `truffaut.py + plantesavenue.py`, `alsagarden.py`, `ripaud.py + chateldesvivaces.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `asimine.py`, `aucoindufruit.py`, `heijnen.py`, `leaderplant.py`, `lejardindesgazelles.py + gammvert.py`, `meillandrichardier.py + http.py`, `plantearomatique.py`, `verdiagarden.py`, `arborescence.py`, `gammvert.py`, `lafermedemargaux.py`, `serreodelices.py`, `test_chutes.py`, `aromaticulture.py`, `attitudejardin.py`, `botanic.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lamaisondubananier.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `rosesandreeve.py`, `botanic.py`, `gaujard.py`, `jardindupicvert.py`, `lesjardinsdhautiere.py`, `santonine.py`, `zfarm.py`, `aquastore.py`, `jardinerie.py`, `jardintropic.py`, `promofleur.py`, `aromatiques.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `senteursduquercy.py`, `hippuris.py`, `mapepiniere.py`, `pepinieredesfruitiers.py`, `planfor.py + truffaut.py`, `rouepepinieres.py`, `SKILL.md`, `aatreeshop.py`, `georgesdelbard.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `bakker.py`, `lejardindeau.py`, `lejardindeau.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelarz.py`?**
  _High betweenness centrality (0.151) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07753164556962025 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `etape.yml + actualiser.sh` to `actualiser.yml + bilan_run.py`, `DEMARRAGE.md + verdict_essai.py`, `run.py + chutes.py`, `actualiser_mac.yml`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `pepinieres_huchet.py + formatting.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0763963963963964 - nodes in this community are weakly interconnected._