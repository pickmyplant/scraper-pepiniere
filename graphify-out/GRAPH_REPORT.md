# Graph Report - scraper-pepiniere  (2026-12-26)

## Corpus Check
- 171 files · ~172,570 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2654 nodes · 7184 edges · 163 communities (112 shown, 51 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 440 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ab4f32e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- bilan_run.py
- run.py
- arborescence.py + lagreentouch.py
- formatting.py + jardintropic.py
- zfarm.py + bakker.py
- test_chutes.py + chutes.py
- test_pepinieredelajarine.py + test_doublons_prix_a.py
- etape.yml
- test_couleurs.py
- actualiser_mac.yml
- test_doublons_prix_b.py
- test_recherches.py + planfor.py
- pepiniereauguste.py + test_pepiniereauguste.py
- test_doublons_prix.py + doublons_prix.py
- matching.py
- meillandrichardier.py + heijnen.py
- georgesdelbard.py + lejardindeau.py
- jardintropic.py
- import_releve.js
- lots.py + export.py
- bdd.py + test_synonymes.py
- corriger_offres.py
- test_lagreentouch.py
- aromaticulture.py + jardindupicvert.py
- pepinierejardinforet.py
- test_planfor.py + test_recherches.py
- aatreeshop.py
- lagreentouch.py
- test_plantandstories.py
- botanic.py
- lejardindepascal.py + doublons-prix-a.md
- promessedefleurs.py
- test_refus_temporaire.py + test_etapes.py
- test_arborescence.py
- clorofila.py
- hippuris.py + lesjardinssereins.py
- lapepinieredufruitier.py
- plantandstories.py
- DEMARRAGE.md + lot.sh
- test_formes_deux_prix.py
- alsagarden.py
- aucoindufruit.py + truffaut.py
- naudet.py
- pepinieredelajarine.py
- DEMARRAGE.md + etape.yml
- actualiser.yml
- test_promessedefleurs.py
- test_rangements.py
- baisses.py + formatting.py
- test_jardintropic.py
- asimine.py
- gammvert.py
- planfor.py + truffaut.py
- etape.yml
- notions.py
- test_tronc_age.py
- test_willemse_bakker.py
- pepinieresrouxel.py
- plantearomatique.py
- verdiagarden.py
- http.py + test_robots.py
- test_offres_mal_classees.py
- arborescence.py
- jabouin.py
- lafermedemargaux.py
- leaderplant.py
- couleurs.py
- test_tronc_age.py + formatting.py
- verifier_couleurs.py
- test_chutes.py
- test_plantesavenue.py
- attitudejardin.py
- fermedesaintemarthe.py
- jardinecologique.py
- lamaisondubananier.py
- lejardindesgazelles.py
- plantesshopping.py
- rosesandreeve.py
- serreodelices.py
- actualiser.yml
- verifier_couleurs.py
- test_autre_espece.py
- test_est_ecarte.py
- gaujard.py
- lesjardinsdhautiere.py
- santonine.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- construire-map.py
- test_naudet.py
- test_rangements.py
- aquastore.py
- croux.py
- heijnen.py
- jardinerie.py
- promofleur.py
- COORDINATION.md
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- test_lapepinieredufruitier.py
- aromatiques.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- mapepiniere.py
- ripaud.py
- senteursduquercy.py
- vegetaleo.py
- matching.py + SKILL.md
- http.py
- actualiser.yml
- chateldesvivaces.py
- pepinieredesfruitiers.py
- rouepepinieres.py
- couleurs.py + verifier_couleurs.py
- matching.py + DEMARRAGE.md
- test_attitudejardin.py
- pentyfruits.py
- pepinieres_huchet.py
- rayondeserre.py
- SKILL.md
- COORDINATION.md
- COULEURS.md
- README.md
- test_deux_fiches.py
- test_latin_approche.py
- test_noms_entiers.py
- aucoindufruit.py
- lejardindeau.py
- plantesavenue.py
- test_noms_mal_ranges.py
- arboriverse.py
- pepinieredelarz.py
- test_huchet.py + pepinieres_huchet.py
- doublons-prix-dp-b.md
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- corriger_offres.py
- remplacement.py
- verifier_couleurs.py
- test_import_releve.py
- test_porte_greffe.py
- lejardindepascal.py
- actualiser.yml
- actualiser.yml
- asimine.py
- lapepinieredufruitier.py
- pepiniereauguste.py
- actualiser.yml
- test_attitudejardin.py
- test_jardintropic.py
- test_porte_greffe.py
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

## Communities (163 total, 51 thin omitted)

### Community 0 - "bilan_run.py"
Cohesion: 0.08
Nodes (10): _var(), _texte(), _var(), _fr(), _nombre(), ClientPoli, InterditParRobots, ecrire() (+2 more)

### Community 1 - "run.py"
Cohesion: 0.06
Nodes (17): acceptee_depuis(), precedents(), ecrire_tsv(), _lignes(), lire(), ecrire_especes(), main(), num() (+9 more)

### Community 2 - "arborescence.py + lagreentouch.py"
Cohesion: 0.04
Nodes (45): contenant_arbo(), _litres(), taille_arbo(), _texte(), _format(), _contenant(), _hauteur(), _texte() (+37 more)

### Community 3 - "formatting.py + jardintropic.py"
Cohesion: 0.07
Nodes (24): _format(), _texte(), _format(), _port(), contenant_pv(), forme_pv(), _format(), _format_option() (+16 more)

### Community 4 - "zfarm.py + bakker.py"
Cohesion: 0.06
Nodes (19): Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, groupe_de_varietes(), _texte(), Adaptateur, bareme() (+11 more)

### Community 5 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (17): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), voulue(), hors_plante() (+9 more)

### Community 6 - "test_pepinieredelajarine.py + test_doublons_prix_a.py"
Cohesion: 0.09
Nodes (15): Plante, AutreGenre, plante(), Aatreeshop, deux_prix(), page(), Pascal, pascal() (+7 more)

### Community 7 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 8 - "test_couleurs.py"
Cohesion: 0.09
Nodes (7): Base, Decisions, FormesEtRestes, ligne(), ListeVersionnee, Releve, Vocabulaire

### Community 9 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 10 - "test_doublons_prix_b.py"
Cohesion: 0.12
Nodes (10): adaptateur(), get(), fiche(), fichier(), JardinTropic, Libelles, Pages, plante() (+2 more)

### Community 11 - "test_recherches.py + planfor.py"
Cohesion: 0.09
Nodes (7): Adaptateur, _variete_utile(), _fichiers(), Varietes, Base, Choix, Planfor

### Community 12 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 13 - "test_doublons_prix.py + doublons_prix.py"
Cohesion: 0.11
Nodes (9): _cle(), garder_moins_chere(), _nombre(), raison(), relire(), gardes(), offre(), Regle (+1 more)

### Community 14 - "matching.py"
Cohesion: 0.10
Nodes (16): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+8 more)

### Community 15 - "meillandrichardier.py + heijnen.py"
Cohesion: 0.11
Nodes (11): _charpentes(), _contenant(), _fiche(), _hauteur(), _jsonld(), _prop(), Adaptateur, contenant_mr() (+3 more)

### Community 16 - "georgesdelbard.py + lejardindeau.py"
Cohesion: 0.10
Nodes (14): lire_fiche(), _port(), _skus(), _texte(), _moins_chere_par_decor(), _port(), _lire_format(), _produit_ld() (+6 more)

### Community 17 - "jardintropic.py"
Cohesion: 0.10
Nodes (9): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _precision(), _repare(), _taille_adresse() (+1 more)

### Community 18 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 19 - "lots.py + export.py"
Cohesion: 0.13
Nodes (6): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer()

### Community 20 - "bdd.py + test_synonymes.py"
Cohesion: 0.12
Nodes (10): _appliquer_equivalences(), _couper(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_synonymes(), lire_varietes(), _liste() (+2 more)

### Community 21 - "corriger_offres.py"
Cohesion: 0.18
Nodes (3): Analyse, cle(), norm()

### Community 22 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 23 - "aromaticulture.py + jardindupicvert.py"
Cohesion: 0.12
Nodes (4): Adaptateur, _texte(), Adaptateur, _slug()

### Community 24 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 25 - "test_planfor.py + test_recherches.py"
Cohesion: 0.13
Nodes (8): Variete, Especes, Formats, Groupes, lignes(), releve(), Varietes, plante()

### Community 26 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 27 - "lagreentouch.py"
Cohesion: 0.11
Nodes (9): Adaptateur, _assortiment(), _decor(), _format_titre(), _nb(), _nb_fiche(), _port(), _producteur() (+1 more)

### Community 28 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 29 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 30 - "lejardindepascal.py + doublons-prix-a.md"
Cohesion: 0.11
Nodes (11): Adaptateur, forme_jdp(), hauteur_forme(), _sans_zeros(), _texte(), Causes, En bref, Les deux colonnes : où en est-on (+3 more)

### Community 31 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 32 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.16
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 33 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 34 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 35 - "hippuris.py + lesjardinssereins.py"
Cohesion: 0.16
Nodes (8): Adaptateur, nom_corrige(), _texte(), Adaptateur, frais_port(), _frais_port(), Offre, Export

### Community 36 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 37 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 38 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.15
Nodes (14): Branche commune, Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Faire un lot (5 étapes), Règles essentielles, Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres, Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer, Offres mal identifiées (variété notée par une couleur ou une forme) (+6 more)

### Community 39 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 40 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 41 - "aucoindufruit.py + truffaut.py"
Cohesion: 0.19
Nodes (3): Adaptateur, _charge_next(), Adaptateur

### Community 42 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 43 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 44 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.13
Nodes (13): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+5 more)

### Community 45 - "actualiser.yml"
Cohesion: 0.11
Nodes (18): env, BRANCHE, default, description, type, essai, pepinieres, name (+10 more)

### Community 46 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 48 - "baisses.py + formatting.py"
Cohesion: 0.21
Nodes (10): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+2 more)

### Community 49 - "test_jardintropic.py"
Cohesion: 0.24
Nodes (5): Fiche, fiche(), Kits, Melanges, plante()

### Community 50 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 51 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 52 - "planfor.py + truffaut.py"
Cohesion: 0.16
Nodes (8): _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte(), _port(), _texte(), Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 53 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 54 - "notions.py"
Cohesion: 0.22
Nodes (6): charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 55 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 56 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 57 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 59 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 60 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 62 - "arborescence.py"
Cohesion: 0.19
Nodes (4): Adaptateur, _deplier(), FicheIllisible, page_entiere()

### Community 63 - "jabouin.py"
Cohesion: 0.24
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 64 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 65 - "leaderplant.py"
Cohesion: 0.21
Nodes (4): Adaptateur, ligne(), _hauteur(), _texte()

### Community 66 - "couleurs.py"
Cohesion: 0.22
Nodes (7): couleur_de(), couleur_vendue(), latin(), mot_couleur(), motif_accord(), norm(), _radical()

### Community 67 - "test_tronc_age.py + formatting.py"
Cohesion: 0.16
Nodes (6): age_de(), _segments(), retirer_doublons_arrivee(), cles(), Colonnes, Lecture

### Community 68 - "verifier_couleurs.py"
Cohesion: 0.21
Nodes (8): candidats(), espece_de(), nom_court(), noms_plante(), norme(), verifier(), nom_fiche(), rattacher()

### Community 69 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 70 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 71 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 72 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 73 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 74 - "lamaisondubananier.py"
Cohesion: 0.19
Nodes (4): Adaptateur, noter(), _fiches_validees(), _sans_ancre()

### Community 76 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 77 - "rosesandreeve.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _formats(), _rosa(), _texte()

### Community 78 - "serreodelices.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _attribut(), _prix()

### Community 79 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 80 - "verifier_couleurs.py"
Cohesion: 0.22
Nodes (6): client(), fiche_rhs(), index_rhs(), lire(), plans_de_site(), _texte()

### Community 81 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 85 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 86 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.21
Nodes (8): Nouvelle pépinière, État, Mise en service progressive d'un adaptateur : essai, rodage, auto, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, verdict()

### Community 87 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 91 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 93 - "heijnen.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _n(), _slug()

### Community 94 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 96 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 97 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 98 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 99 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 100 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 101 - "test_lapepinieredufruitier.py"
Cohesion: 0.25
Nodes (3): Groupes, PorteGreffe, releve()

### Community 110 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 112 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 116 - "couleurs.py + verifier_couleurs.py"
Cohesion: 0.31
Nodes (4): _cle(), Liste, fiches_par_espece(), main()

### Community 117 - "matching.py + DEMARRAGE.md"
Cohesion: 0.28
Nodes (6): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Rattacher une offre à sa variété : nom de Fiches cité le plus tôt puis le plus long, cultivar entre guillemets

### Community 118 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 122 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 123 - "COORDINATION.md"
Cohesion: 0.36
Nodes (6): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Où se fait quoi, Règles reprises de l'onglet Règles, Éviter de travailler à deux sur le même site, Coordination des conversations : COORDINATION.md, Sheet de coordination archivée le 15/12/2026

### Community 124 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 125 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 129 - "aucoindufruit.py"
Cohesion: 0.29
Nodes (3): hauteur_taille(), _objet(), _texte()

### Community 135 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 136 - "doublons-prix-dp-b.md"
Cohesion: 0.33
Nodes (5): Choix faits, Circonférence et âge, Par pépinière, Restent (36 offres) : rien sur la page ne dit la différence, Un même produit à deux prix : lot dp-b (24/12/2026)

### Community 137 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape3

### Community 138 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape4

### Community 139 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape5

### Community 140 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape7

### Community 141 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): if, needs, secrets, uses, with, etape8

### Community 142 - "corriger_offres.py"
Cohesion: 0.33
Nodes (3): corriger_releve(), lignes_arrivee(), plantes_relevees()

### Community 143 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 148 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 149 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 153 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 845 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **51 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `hippuris.py + lesjardinssereins.py` to `bilan_run.py`, `aucoindufruit.py`, `arborescence.py + lagreentouch.py`, `formatting.py + jardintropic.py`, `zfarm.py + bakker.py`, `arboriverse.py`, `lejardindeau.py`, `pepinieredelarz.py`, `plantesavenue.py`, `run.py`, `test_chutes.py + chutes.py`, `test_recherches.py + planfor.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `meillandrichardier.py + heijnen.py`, `georgesdelbard.py + lejardindeau.py`, `jardintropic.py`, `lejardindepascal.py`, `lots.py + export.py`, `aromaticulture.py + jardindupicvert.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `lagreentouch.py`, `botanic.py`, `lejardindepascal.py + doublons-prix-a.md`, `promessedefleurs.py`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `alsagarden.py`, `aucoindufruit.py + truffaut.py`, `naudet.py`, `pepinieredelajarine.py`, `asimine.py`, `gammvert.py`, `planfor.py + truffaut.py`, `test_tronc_age.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `verdiagarden.py`, `arborescence.py`, `jabouin.py`, `lafermedemargaux.py`, `leaderplant.py`, `test_chutes.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `jardinecologique.py`, `lamaisondubananier.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `rosesandreeve.py`, `serreodelices.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `santonine.py`, `aquastore.py`, `croux.py`, `heijnen.py`, `jardinerie.py`, `promofleur.py`, `aromatiques.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `ripaud.py`, `senteursduquercy.py`, `vegetaleo.py`, `matching.py + SKILL.md`, `chateldesvivaces.py`, `pepinieredesfruitiers.py`, `rouepepinieres.py`, `pentyfruits.py`, `pepinieres_huchet.py`, `rayondeserre.py`?**
  _High betweenness centrality (0.129) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `bilan_run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08390022675736962 - nodes in this community are weakly interconnected._
- **Why does `Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30)` connect `DEMARRAGE.md + etape.yml` to `actualiser_mac.yml`, `actualiser.yml`, `DEMARRAGE.md + verdict_essai.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `run.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05582603050957481 - nodes in this community are weakly interconnected._