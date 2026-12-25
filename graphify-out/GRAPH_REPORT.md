# Graph Report - scraper-pepiniere  (2026-12-25)

## Corpus Check
- 145 files · ~152,675 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2516 nodes · 6864 edges · 159 communities (109 shown, 50 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 432 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5dd054e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- lagreentouch.py
- formatting.py + lejardindepascal.py
- lejardindeau.py + gaujard.py
- lots.py + corriger_offres.py
- corriger_offres.py + notions.py
- test_planfor.py + test_pepinieredelajarine.py
- verifier_couleurs.py + couleurs.py
- planfor.py + test_recherches.py
- test_chutes.py + chutes.py
- etape.yml
- bdd.py + extraire_lot.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- run.py + export.py
- jabouin.py + arboriverse.py
- test_couleurs.py
- matching.py
- import_releve.js
- jardintropic.py
- lagreentouch.py
- pepinierejardinforet.py
- aatreeshop.py
- test_plantandstories.py
- botanic.py
- jardindupicvert.py + truffaut.py
- decrire_varietes.py + verifier_couleurs.py
- test_arborescence.py
- meillandrichardier.py + truffaut.py
- clorofila.py
- test_refus_temporaire.py + test_etapes.py
- test_lagreentouch.py
- lapepinieredufruitier.py
- plantandstories.py
- test_formes_deux_prix.py
- alsagarden.py
- arborescence.py
- naudet.py
- pepinieredelajarine.py
- promessedefleurs.py
- zfarm.py
- test_promessedefleurs.py
- test_rangements.py
- asimine.py
- gammvert.py
- leaderplant.py
- matching.py + DEMARRAGE.md
- actualiser.yml + bilan_run.py
- etape.yml
- test_tronc_age.py
- test_willemse_bakker.py
- lamaisondubananier.py
- pepinieres_huchet.py + formatting.py
- pepinieresrouxel.py
- plantearomatique.py
- baisses.py
- http.py + test_robots.py
- DEMARRAGE.md + etape.yml
- test_attitudejardin.py
- test_offres_mal_classees.py
- aucoindufruit.py
- lafermedemargaux.py
- serreodelices.py
- formatting.py + DEMARRAGE.md
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- attitudejardin.py
- fermedesaintemarthe.py
- heijnen.py
- jardinecologique.py
- lejardindesgazelles.py
- plantesshopping.py
- actualiser.yml
- test_est_ecarte.py
- gaujard.py
- lesjardinsdhautiere.py
- santonine.py
- vegetaleo.py
- verdiagarden.py
- actualiser.yml
- test_filet_melanges.py + run.py
- test_jardintropic.py
- aquastore.py
- bakker.py
- jardinerie.py
- promofleur.py
- willemse.py
- COORDINATION.md
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- aromatiques.py
- croux.py
- foudebassin.py
- georgesdelbard.py
- jardinnelumbo.py
- mapepiniere.py
- ripaud.py
- rosesandreeve.py
- senteursduquercy.py
- matching.py + SKILL.md
- formatting.py + test_tronc_age.py
- test_zfarm.py + test_type_quantite.py
- http.py
- DEMARRAGE.md + lot.sh
- actualiser.yml
- test_naudet.py
- test_rangements.py
- chateldesvivaces.py
- hippuris.py
- lejardindepascal.py
- rouepepinieres.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- test_autre_espece.py
- test_lapepinieredufruitier.py
- georgesdelbard.py
- jardintropic.py
- pentyfruits.py
- pepinieredesfruitiers.py
- pepinieres_huchet.py
- rayondeserre.py
- SKILL.md
- COORDINATION.md
- COULEURS.md
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- lejardindeau.py
- plantesavenue.py
- test_autre_genre.py
- test_noms_mal_ranges.py
- asimine.py
- lapepinieredufruitier.py
- lejardindesgazelles.py
- pepiniereauguste.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- actualiser.yml
- remplacement.py
- test_porte_greffe.py
- test_porte_greffe_seul.py
- lesjardinssereins.py
- actualiser.yml
- actualiser.yml
- actualiser.yml
- test_couleurs.py
- test_couleurs.py
- test_jardintropic.py
- test_lagreentouch.py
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
8. `Plante` - 82 edges
9. `hauteur()` - 65 edges
10. `forme()` - 62 edges

## Surprising Connections (you probably didn't know these)
- `Garde-fou : prix en baisse de plus de moitié relu par un second adaptateur` --references--> `verifier()`  [EXTRACTED]
  DEMARRAGE.md → core/baisses.py
- `État` --references--> `type_produit_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `circonference_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `État` --references--> `age_de()`  [INFERRED]
  DEMARRAGE.md → core/formatting.py
- `3. Écrire l'adaptateur` --references--> `Offre`  [INFERRED]
  .claude/skills/nouvel-adaptateur/SKILL.md → core/formatting.py

## Import Cycles
- None detected.

## Communities (159 total, 50 thin omitted)

### Community 0 - "lagreentouch.py"
Cohesion: 0.06
Nodes (26): _var(), _litres(), _texte(), _texte(), _texte(), _texte(), _texte(), _prix() (+18 more)

### Community 1 - "formatting.py + lejardindepascal.py"
Cohesion: 0.08
Nodes (20): _port(), forme_pv(), forme_jdp(), hauteur_forme(), _sans_zeros(), _lot_naudet(), _format(), _texte() (+12 more)

### Community 2 - "lejardindeau.py + gaujard.py"
Cohesion: 0.05
Nodes (36): _format(), _texte(), _format(), _contenant(), _hauteur(), _texte(), _format(), _prix() (+28 more)

### Community 3 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (10): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+2 more)

### Community 4 - "corriger_offres.py + notions.py"
Cohesion: 0.07
Nodes (11): Analyse, cle(), norm(), k(), nom_du_groupe(), charger(), empreinte(), _formes() (+3 more)

### Community 5 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.09
Nodes (15): Plante, Variete, HorsPlante, CitronPasLime, BonnePlante, Formats, ligne(), releve() (+7 more)

### Community 6 - "verifier_couleurs.py + couleurs.py"
Cohesion: 0.07
Nodes (22): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+14 more)

### Community 7 - "planfor.py + test_recherches.py"
Cohesion: 0.07
Nodes (12): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _variete_utile(), _fichiers(), Varietes (+4 more)

### Community 8 - "test_chutes.py + chutes.py"
Cohesion: 0.07
Nodes (12): Chute, compter(), ecartees_expres(), est_offre(), juger(), page(), precedents(), voulue() (+4 more)

### Community 9 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 10 - "bdd.py + extraire_lot.py"
Cohesion: 0.09
Nodes (17): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), _lignes(), Faire un lot (5 étapes) (+9 more)

### Community 11 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 12 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.10
Nodes (10): Adaptateur, distinguer_greffes(), facturation(), _nom_greffe(), _prix(), _texte(), _formes(), test_facturation() (+2 more)

### Community 13 - "run.py + export.py"
Cohesion: 0.08
Nodes (10): acceptee_depuis(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte(), garde_chute(), journal(), main() (+2 more)

### Community 14 - "jabouin.py + arboriverse.py"
Cohesion: 0.11
Nodes (10): Adaptateur, Adaptateur, _cle(), _grille(), _texte(), Adaptateur, Adaptateur, _prix() (+2 more)

### Community 15 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 16 - "matching.py"
Cohesion: 0.11
Nodes (15): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+7 more)

### Community 17 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 18 - "jardintropic.py"
Cohesion: 0.10
Nodes (8): Adaptateur, _est_bulbe(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin(), _repare(), _taille_adresse(), _txt()

### Community 19 - "lagreentouch.py"
Cohesion: 0.10
Nodes (10): Adaptateur, _assortiment(), _decor(), _format_titre(), _moins_chere_par_decor(), _nb(), _nb_fiche(), _port() (+2 more)

### Community 20 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 21 - "aatreeshop.py"
Cohesion: 0.15
Nodes (11): Adaptateur, contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), _n() (+3 more)

### Community 22 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 23 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 24 - "jardindupicvert.py + truffaut.py"
Cohesion: 0.15
Nodes (3): Adaptateur, _slug(), Adaptateur

### Community 25 - "decrire_varietes.py + verifier_couleurs.py"
Cohesion: 0.13
Nodes (10): extraire(), lire_site(), main(), metres(), simple(), texte(), client(), fiche_rhs() (+2 more)

### Community 26 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 27 - "meillandrichardier.py + truffaut.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_mr(), _groupe(), _texte(), _port(), _texte(), InterditParRobots, Découvertes par pépinière (robots.txt, sitemap, données produit, blocages)

### Community 28 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 29 - "test_refus_temporaire.py + test_etapes.py"
Cohesion: 0.17
Nodes (13): charger(), lister(), test_enchainement(), test_etape_sans_reste(), test_reste_au_dela_du_100e_fichier(), test_reste_une_seule_fois_par_partie(), client(), Rep (+5 more)

### Community 30 - "test_lagreentouch.py"
Cohesion: 0.16
Nodes (6): adaptateur(), analyse(), CachePot, Lots, Page, produit()

### Community 31 - "lapepinieredufruitier.py"
Cohesion: 0.16
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _prix(), _texte()

### Community 32 - "plantandstories.py"
Cohesion: 0.13
Nodes (8): Adaptateur, _autre_fiche(), _format_titre(), _hauteur_variete(), _hybrides_bdd(), _lire_option(), _nb(), _option_assortiment()

### Community 33 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 34 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 35 - "arborescence.py"
Cohesion: 0.13
Nodes (6): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, page_entiere(), taille_arbo()

### Community 36 - "naudet.py"
Cohesion: 0.17
Nodes (5): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _txt()

### Community 37 - "pepinieredelajarine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom()

### Community 38 - "promessedefleurs.py"
Cohesion: 0.13
Nodes (6): Adaptateur, offre(), est_collection(), _fiches_validees(), groupe_de_varietes(), tronc()

### Community 39 - "zfarm.py"
Cohesion: 0.20
Nodes (8): Adaptateur, bareme(), conditionnement(), hauteur_de(), _nombre(), _prix_api(), prix_fiche(), _texte()

### Community 40 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 42 - "asimine.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _prix(), _texte()

### Community 43 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 44 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 45 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 46 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (12): env, BRANCHE, name, on, schedule, permissions, actions, contents (+4 more)

### Community 47 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 48 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 49 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 50 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 51 - "pepinieres_huchet.py + formatting.py"
Cohesion: 0.15
Nodes (5): _nombre(), _texte(), _nombre(), _fr(), _nombre()

### Community 52 - "pepinieresrouxel.py"
Cohesion: 0.21
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 54 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 55 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 56 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 57 - "test_attitudejardin.py"
Cohesion: 0.23
Nodes (4): analyse(), fructif(), FruitsGarantis, Groupes

### Community 59 - "aucoindufruit.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _charge_next(), hauteur_taille(), _objet()

### Community 60 - "lafermedemargaux.py"
Cohesion: 0.22
Nodes (5): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte()

### Community 61 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 62 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (8): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 63 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 64 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 66 - "attitudejardin.py"
Cohesion: 0.23
Nodes (3): Adaptateur, _prix(), _sans_supplement()

### Community 67 - "fermedesaintemarthe.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _nettoyer_titre()

### Community 68 - "heijnen.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _n(), _prop(), _slug()

### Community 69 - "jardinecologique.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _pot(), _prix(), _texte()

### Community 71 - "plantesshopping.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _latin(), _port()

### Community 72 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 76 - "santonine.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _num(), _texte()

### Community 77 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _port()

### Community 78 - "verdiagarden.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _cm(), _hauteur_titre(), _nom_seul()

### Community 79 - "actualiser.yml"
Cohesion: 0.21
Nodes (12): with, with, if, needs, secrets, uses, with, with (+4 more)

### Community 80 - "test_filet_melanges.py + run.py"
Cohesion: 0.32
Nodes (4): hors_plante(), melange_ecarte(), Filet, offre()

### Community 81 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 82 - "aquastore.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _num(), _texte()

### Community 83 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 84 - "jardinerie.py"
Cohesion: 0.31
Nodes (3): Adaptateur, _latin(), _texte()

### Community 86 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 87 - "COORDINATION.md"
Cohesion: 0.18
Nodes (11): Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026), Découvertes : Planfor, Découvertes : Plantes Avenue (+3 more)

### Community 88 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 89 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 90 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 98 - "rosesandreeve.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _formats(), _texte()

### Community 100 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 101 - "formatting.py + test_tronc_age.py"
Cohesion: 0.27
Nodes (4): age_de(), circonference_de(), _segments(), Lecture

### Community 102 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 104 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 105 - "actualiser.yml"
Cohesion: 0.20
Nodes (10): if, needs, runs-on, jobs, bilan, lister, outputs, runs-on (+2 more)

### Community 109 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 112 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 113 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 115 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 116 - "georgesdelbard.py"
Cohesion: 0.32
Nodes (4): lire_fiche(), _port(), _skus(), _texte()

### Community 117 - "jardintropic.py"
Cohesion: 0.32
Nodes (3): _format(), _format_option(), _format_titre()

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

### Community 134 - "lejardindesgazelles.py"
Cohesion: 0.40
Nodes (3): _fmt_contenant(), _hauteur(), _texte()

### Community 136 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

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

### Community 142 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 146 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 147 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape9

### Community 148 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 803 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `jabouin.py + arboriverse.py` to `lagreentouch.py`, `formatting.py + lejardindepascal.py`, `lejardindeau.py + gaujard.py`, `lots.py + corriger_offres.py`, `planfor.py + test_recherches.py`, `test_chutes.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `run.py + export.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `botanic.py`, `jardindupicvert.py + truffaut.py`, `meillandrichardier.py + truffaut.py`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `alsagarden.py`, `arborescence.py`, `naudet.py`, `pepinieredelajarine.py`, `promessedefleurs.py`, `zfarm.py`, `asimine.py`, `gammvert.py`, `leaderplant.py`, `test_tronc_age.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + formatting.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `aucoindufruit.py`, `lafermedemargaux.py`, `serreodelices.py`, `formatting.py + DEMARRAGE.md`, `test_chutes.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `test_filet_melanges.py + run.py`, `aquastore.py`, `bakker.py`, `jardinerie.py`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `ripaud.py`, `rosesandreeve.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `rouepepinieres.py`, `georgesdelbard.py`, `jardintropic.py`, `pentyfruits.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `asimine.py`, `lapepinieredufruitier.py`, `lejardindesgazelles.py`, `pepiniereauguste.py`, `test_porte_greffe_seul.py`, `lesjardinssereins.py`?**
  _High betweenness centrality (0.157) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `lagreentouch.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06321934945788157 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `lagreentouch.py` to `formatting.py + lejardindepascal.py`, `lejardindeau.py + gaujard.py`, `planfor.py + test_recherches.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `jabouin.py + arboriverse.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `aatreeshop.py`, `botanic.py`, `jardindupicvert.py + truffaut.py`, `decrire_varietes.py + verifier_couleurs.py`, `meillandrichardier.py + truffaut.py`, `clorofila.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `alsagarden.py`, `arborescence.py`, `naudet.py`, `pepinieredelajarine.py`, `promessedefleurs.py`, `zfarm.py`, `asimine.py`, `gammvert.py`, `leaderplant.py`, `lamaisondubananier.py`, `pepinieres_huchet.py + formatting.py`, `pepinieresrouxel.py`, `plantearomatique.py`, `aucoindufruit.py`, `lafermedemargaux.py`, `serreodelices.py`, `aromaticulture.py`, `attitudejardin.py`, `fermedesaintemarthe.py`, `heijnen.py`, `jardinecologique.py`, `lejardindesgazelles.py`, `plantesshopping.py`, `gaujard.py`, `lesjardinsdhautiere.py`, `santonine.py`, `vegetaleo.py`, `verdiagarden.py`, `aquastore.py`, `bakker.py`, `jardinerie.py`, `promofleur.py`, `willemse.py`, `aromatiques.py`, `croux.py`, `foudebassin.py`, `georgesdelbard.py`, `jardinnelumbo.py`, `mapepiniere.py`, `ripaud.py`, `rosesandreeve.py`, `senteursduquercy.py`, `matching.py + SKILL.md`, `http.py`, `chateldesvivaces.py`, `hippuris.py`, `lejardindepascal.py`, `rouepepinieres.py`, `georgesdelbard.py`, `jardintropic.py`, `pentyfruits.py`, `pepinieredesfruitiers.py`, `pepinieres_huchet.py`, `rayondeserre.py`, `lejardindeau.py`, `plantesavenue.py`, `asimine.py`, `lapepinieredufruitier.py`, `lejardindesgazelles.py`, `pepiniereauguste.py`, `lesjardinssereins.py`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + lejardindepascal.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07737874861162532 - nodes in this community are weakly interconnected._