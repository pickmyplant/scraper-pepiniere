# Graph Report - scraper-pepiniere  (2026-12-24)

## Corpus Check
- 141 files · ~150,335 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2432 nodes · 6690 edges · 156 communities (110 shown, 46 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 428 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f54c10c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- formatting.py + lejardindepascal.py
- lots.py + corriger_offres.py
- http.py + aquastore.py
- chutes.py + test_chutes.py
- lagreentouch.py + gaujard.py
- bakker.py + willemse.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- actualiser_mac.yml
- vegetaleo.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_couleurs.py
- plantesshopping.py + attitudejardin.py
- corriger_offres.py
- import_releve.js
- test_lagreentouch.py
- jardintropic.py
- aromaticulture.py + jardindupicvert.py
- lagreentouch.py
- pepinierejardinforet.py
- matching.py
- test_plantandstories.py
- promessedefleurs.py
- aatreeshop.py
- rayondeserre.py + arboriverse.py
- test_arborescence.py
- clorofila.py
- plantandstories.py
- arborescence.py
- lapepinieredufruitier.py
- test_formes_deux_prix.py
- alsagarden.py
- botanic.py
- naudet.py
- pepinieredelajarine.py
- pepinieresrouxel.py
- planfor.py
- truffaut.py + plantesshopping.py
- test_promessedefleurs.py
- test_rangements.py
- lafermedemargaux.py
- DEMARRAGE.md + etape.yml
- asimine.py
- DEMARRAGE.md + lot.sh
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- heijnen.py
- lamaisondubananier.py
- pepinieres_huchet.py + test_huchet.py
- plantearomatique.py
- baisses.py
- http.py + test_robots.py
- decrire_varietes.py + DEMARRAGE.md
- gammvert.py
- georgesdelbard.py
- leaderplant.py
- serreodelices.py
- bdd.py + test_latin_approche.py
- couleurs.py
- formatting.py + test_tronc_age.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- fermedesaintemarthe.py
- jardinecologique.py
- lejardindesgazelles.py
- meillandrichardier.py
- zfarm.py
- actualiser.yml + bilan_run.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- aucoindufruit.py
- gaujard.py
- lesjardinsdhautiere.py
- rosesandreeve.py
- santonine.py
- verdiagarden.py
- matching.py + DEMARRAGE.md
- matching.py
- actualiser.yml
- construire-map.py
- test_refus_temporaire.py
- test_jardintropic.py
- aquastore.py
- croux.py
- jabouin.py
- jardinerie.py
- promofleur.py
- COORDINATION.md
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- attitudejardin.py
- botanic.py + planfor.py
- chateldesvivaces.py
- foudebassin.py
- jardinnelumbo.py
- lejardindepascal.py
- mapepiniere.py
- ripaud.py
- rouepepinieres.py
- senteursduquercy.py
- vegetaleo.py
- http.py
- test_naudet.py
- test_rangements.py
- hippuris.py
- pepinieredesfruitiers.py
- extraire_lot.py
- DEMARRAGE.md + SKILL.md
- SKILL.md
- couleurs.py + verifier_couleurs.py
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- lejardindeau.py
- pentyfruits.py
- plantesavenue.py
- COORDINATION.md
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- asimine.py
- lapepinieredufruitier.py
- pepinieredelarz.py
- actualiser.yml
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- test_porte_greffe.py
- gammvert.py
- test_type_quantite.py + formatting.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_attitudejardin.py
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_porte_greffe.py
- test_jardintropic.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 80 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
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

## Communities (156 total, 46 thin omitted)

### Community 0 - "formatting.py + lejardindepascal.py"
Cohesion: 0.06
Nodes (30): _format(), _format(), _port(), contenant_pv(), forme_pv(), _texte(), _format(), _format_option() (+22 more)

### Community 1 - "lots.py + corriger_offres.py"
Cohesion: 0.06
Nodes (15): ecrire_tsv(), completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve() (+7 more)

### Community 2 - "http.py + aquastore.py"
Cohesion: 0.09
Nodes (13): _var(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte(), _texte() (+5 more)

### Community 3 - "chutes.py + test_chutes.py"
Cohesion: 0.05
Nodes (20): acceptee_depuis(), Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents() (+12 more)

### Community 4 - "lagreentouch.py + gaujard.py"
Cohesion: 0.06
Nodes (30): _texte(), _format(), lire_fiche(), _prix(), _texte(), _contenant(), _contenant(), _lire_page() (+22 more)

### Community 5 - "bakker.py + willemse.py"
Cohesion: 0.06
Nodes (15): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), type_produit_de(), hors_plante() (+7 more)

### Community 6 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.10
Nodes (14): Plante, Variete, CitronPasLime, BonnePlante, Formats, ligne(), releve(), Varietes (+6 more)

### Community 7 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 8 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 9 - "vegetaleo.py"
Cohesion: 0.09
Nodes (8): _objet(), _texte(), _texte(), _jsonld(), _prix(), _donnees(), _port(), _texte()

### Community 10 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 11 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 12 - "plantesshopping.py + attitudejardin.py"
Cohesion: 0.10
Nodes (14): _contenant(), _hauteur(), _sans_supplement(), _texte(), _port(), _texte(), _port(), _latin() (+6 more)

### Community 13 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 14 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 15 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 16 - "jardintropic.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _taille_adresse(), _txt()

### Community 17 - "aromaticulture.py + jardindupicvert.py"
Cohesion: 0.12
Nodes (4): Adaptateur, _texte(), Adaptateur, _slug()

### Community 18 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _hauteur(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 19 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 20 - "matching.py"
Cohesion: 0.12
Nodes (14): autre_genre(), candidat_nom_commun(), contient(), equivalence_utilisee(), est_candidat(), est_ecarte(), est_melange(), hors_plante() (+6 more)

### Community 21 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 22 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 23 - "aatreeshop.py"
Cohesion: 0.13
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 24 - "rayondeserre.py + arboriverse.py"
Cohesion: 0.16
Nodes (5): Adaptateur, Adaptateur, Adaptateur, Offre, Export

### Community 25 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 26 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 27 - "plantandstories.py"
Cohesion: 0.12
Nodes (9): Adaptateur, _autre_fiche(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb() (+1 more)

### Community 28 - "arborescence.py"
Cohesion: 0.13
Nodes (7): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo()

### Community 29 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 30 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 31 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 32 - "botanic.py"
Cohesion: 0.16
Nodes (5): Adaptateur, fournisseur(), _hauteur(), _slug(), _texte()

### Community 33 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 34 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 35 - "pepinieresrouxel.py"
Cohesion: 0.16
Nodes (4): Adaptateur, _nom_site(), _pot(), _texte()

### Community 36 - "planfor.py"
Cohesion: 0.15
Nodes (5): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste()

### Community 38 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 40 - "lafermedemargaux.py"
Cohesion: 0.21
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 41 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.15
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 42 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 43 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.16
Nodes (10): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Onglet Export lu par le scraper des pépinières (colonne G Variétés), Onglet Offres : une ligne par plante, pépinière et format (contenant + hauteur), Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76 (+2 more)

### Community 44 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 45 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 46 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 47 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 48 - "heijnen.py"
Cohesion: 0.19
Nodes (6): Adaptateur, _contenant(), _hauteur(), _n(), _prop(), _slug()

### Community 49 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 50 - "pepinieres_huchet.py + test_huchet.py"
Cohesion: 0.21
Nodes (4): Adaptateur, note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 52 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 53 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 54 - "decrire_varietes.py + DEMARRAGE.md"
Cohesion: 0.22
Nodes (9): Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Toute variété de l'onglet Offres a sa ligne de variété (nom ou synonyme), extraire(), lire_site(), main(), metres(), simple() (+1 more)

### Community 55 - "gammvert.py"
Cohesion: 0.23
Nodes (5): Adaptateur, parcourir(), _hauteur(), _slug(), _texte()

### Community 56 - "georgesdelbard.py"
Cohesion: 0.20
Nodes (3): Adaptateur, lire_fiche(), _skus()

### Community 57 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 58 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 59 - "bdd.py + test_latin_approche.py"
Cohesion: 0.21
Nodes (6): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste()

### Community 60 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 61 - "formatting.py + test_tronc_age.py"
Cohesion: 0.19
Nodes (6): age_de(), circonference_de(), frais_port(), _frais_port(), _segments(), Lecture

### Community 62 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 63 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 64 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 65 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 66 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 68 - "meillandrichardier.py"
Cohesion: 0.22
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 69 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 70 - "actualiser.yml + bilan_run.py"
Cohesion: 0.17
Nodes (9): env, BRANCHE, name, permissions, actions, contents, ecrire(), fusionner() (+1 more)

### Community 71 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 72 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 73 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 75 - "aucoindufruit.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _charge_next(), hauteur_taille()

### Community 78 - "rosesandreeve.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _formats(), _produit(), _texte()

### Community 79 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 80 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 81 - "matching.py + DEMARRAGE.md"
Cohesion: 0.23
Nodes (8): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Offres mal identifiées (variété notée par une couleur ou une forme), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 82 - "matching.py"
Cohesion: 0.18
Nodes (6): autre_espece(), _autre_espece_latin(), _distance(), _espece_d_une_autre_fiche(), especes_bdd(), latin_approche()

### Community 83 - "actualiser.yml"
Cohesion: 0.17
Nodes (12): default, description, type, essai, pepinieres, on, schedule, workflow_dispatch (+4 more)

### Community 85 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 86 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 87 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 89 - "jabouin.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cle(), _grille(), _num(), _variete()

### Community 90 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 92 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 93 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 94 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 95 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 98 - "botanic.py + planfor.py"
Cohesion: 0.20
Nodes (4): _attribut(), _contenant(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 99 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 102 - "lejardindepascal.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 105 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 111 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 113 - "extraire_lot.py"
Cohesion: 0.36
Nodes (3): ecrire_especes(), main(), num()

### Community 114 - "DEMARRAGE.md + SKILL.md"
Cohesion: 0.31
Nodes (7): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve

### Community 115 - "SKILL.md"
Cohesion: 0.22
Nodes (9): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 3. Écrire l'adaptateur, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation (+1 more)

### Community 116 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 117 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 118 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 121 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 122 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 123 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 124 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 125 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 133 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 134 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 140 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 141 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 142 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 143 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 144 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 145 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 770 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `rayondeserre.py + arboriverse.py` to `formatting.py + lejardindepascal.py`, `lots.py + corriger_offres.py`, `http.py + aquastore.py`, `chutes.py + test_chutes.py`, `lagreentouch.py + gaujard.py`, `bakker.py + willemse.py`, `vegetaleo.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `plantesshopping.py + attitudejardin.py`, `jardintropic.py`, `aromaticulture.py + jardindupicvert.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `promessedefleurs.py`, `aatreeshop.py`, `clorofila.py`, `plantandstories.py`, `arborescence.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `botanic.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `planfor.py`, `truffaut.py + plantesshopping.py`, `lafermedemargaux.py`, `asimine.py`, `test_tronc_age.py`, `heijnen.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `gammvert.py`, `georgesdelbard.py`, `leaderplant.py`, `serreodelices.py`, `formatting.py + test_tronc_age.py`, `test_chutes.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `meillandrichardier.py`, `zfarm.py`, `aucoindufruit.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `santonine.py`, `verdiagarden.py`, `aquastore.py`, `croux.py`, `jabouin.py`, `jardinerie.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `botanic.py + planfor.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `ripaud.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `SKILL.md`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`, `asimine.py`, `lapepinieredufruitier.py`, `pepinieredelarz.py`, `gammvert.py`?**
  _High betweenness centrality (0.172) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `formatting.py + lejardindepascal.py` be split into smaller, more focused modules?**
  _Cohesion score 0.058333333333333334 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py + aquastore.py` to `formatting.py + lejardindepascal.py`, `asimine.py`, `lapepinieredufruitier.py`, `lagreentouch.py + gaujard.py`, `bakker.py + willemse.py`, `pepinieredelarz.py`, `vegetaleo.py`, `gammvert.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `plantesshopping.py + attitudejardin.py`, `jardintropic.py`, `aromaticulture.py + jardindupicvert.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `promessedefleurs.py`, `aatreeshop.py`, `rayondeserre.py + arboriverse.py`, `clorofila.py`, `plantandstories.py`, `arborescence.py`, `lapepinieredufruitier.py`, `alsagarden.py`, `botanic.py`, `naudet.py`, `pepinieredelajarine.py`, `pepinieresrouxel.py`, `planfor.py`, `truffaut.py + plantesshopping.py`, `lafermedemargaux.py`, `asimine.py`, `heijnen.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + test_huchet.py`, `plantearomatique.py`, `decrire_varietes.py + DEMARRAGE.md`, `gammvert.py`, `georgesdelbard.py`, `leaderplant.py`, `serreodelices.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `meillandrichardier.py`, `zfarm.py`, `verifier_couleurs.py`, `aucoindufruit.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `rosesandreeve.py`, `santonine.py`, `verdiagarden.py`, `aquastore.py`, `croux.py`, `jabouin.py`, `jardinerie.py`, `promofleur.py`, `aromatiques.py`, `attitudejardin.py`, `botanic.py + planfor.py`, `chateldesvivaces.py`, `foudebassin.py`, `jardinnelumbo.py`, `lejardindepascal.py`, `mapepiniere.py`, `ripaud.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `http.py`, `hippuris.py`, `pepinieredesfruitiers.py`, `SKILL.md`, `lejardindeau.py`, `pentyfruits.py`, `plantesavenue.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `lots.py + corriger_offres.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06254272043745727 - nodes in this community are weakly interconnected._