# Graph Report - scraper-pepiniere  (2026-12-23)

## Corpus Check
- 140 files · ~149,369 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 2, .gs 1)

## Summary
- 2414 nodes · 6657 edges · 154 communities (118 shown, 36 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 427 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a5d81a2`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- http.py
- formatting.py + plantesavenue.py
- lots.py + corriger_offres.py
- test_chutes.py + chutes.py
- test_planfor.py + test_pepinieredelajarine.py
- etape.yml
- run.py + chutes.py
- actualiser_mac.yml
- pepiniereauguste.py + test_pepiniereauguste.py
- verifier_couleurs.py
- aatreeshop.py + gaujard.py
- bdd.py + extraire_lot.py
- jardintropic.py
- lagreentouch.py
- test_couleurs.py
- matching.py
- notions.py
- corriger_offres.py
- import_releve.js
- test_lagreentouch.py
- arboriverse.py + pepinieredelarz.py
- pepinierejardinforet.py
- lapepinieredufruitier.py
- plantandstories.py
- test_plantandstories.py
- botanic.py
- promessedefleurs.py
- test_arborescence.py
- arborescence.py
- clorofila.py
- naudet.py
- asimine.py
- pepinieredelajarine.py
- couleurs.py
- test_formes_deux_prix.py
- alsagarden.py
- planfor.py
- COORDINATION.md
- test_promessedefleurs.py
- lejardindesgazelles.py
- gammvert.py
- heijnen.py
- leaderplant.py
- plantearomatique.py
- matching.py + DEMARRAGE.md
- actualiser.yml + bilan_run.py
- etape.yml
- test_tronc_age.py
- test_willemse_bakker.py
- jardinecologique.py
- lafermedemargaux.py
- lamaisondubananier.py
- meillandrichardier.py
- rosesandreeve.py
- baisses.py
- http.py + test_robots.py
- DEMARRAGE.md + etape.yml
- fermedesaintemarthe.py
- georgesdelbard.py
- pepinieresrouxel.py
- serreodelices.py
- formatting.py + DEMARRAGE.md
- test_chutes.py
- test_plantesavenue.py
- aromaticulture.py
- jardindupicvert.py
- pentyfruits.py
- santonine.py
- verdiagarden.py
- zfarm.py
- actualiser.yml
- test_autre_espece.py
- test_est_ecarte.py
- aquastore.py
- aromatiques.py
- aucoindufruit.py
- gaujard.py
- jabouin.py
- jardinerie.py
- lejardindeau.py
- lejardindepascal.py
- lesjardinsdhautiere.py
- test_refus_temporaire.py
- test_jardintropic.py
- test_rangements.py
- attitudejardin.py
- bakker.py
- foudebassin.py
- jardinnelumbo.py
- promofleur.py
- ripaud.py
- willemse.py
- decrire_varietes.py
- PASSATION.md
- test_clorofila.py
- test_jardintropic.py
- chateldesvivaces.py
- croux.py
- pepinieres_huchet.py
- rouepepinieres.py
- senteursduquercy.py
- vegetaleo.py
- matching.py + SKILL.md
- formatting.py + test_tronc_age.py
- test_zfarm.py + test_type_quantite.py
- http.py
- DEMARRAGE.md + lot.sh
- test_naudet.py
- test_rangements.py
- hippuris.py
- mapepiniere.py
- rayondeserre.py
- truffaut.py + http.py
- DEMARRAGE.md + verdict_essai.py
- actualiser.yml
- test_attitudejardin.py
- test_lapepinieredufruitier.py
- aatreeshop.py
- pepinieredesfruitiers.py
- plantesavenue.py
- plantesshopping.py
- SKILL.md
- COULEURS.md
- actualiser.yml
- README.md
- test_latin_approche.py
- test_noms_entiers.py
- plantesshopping.py
- test_autre_genre.py
- truffaut.py + botanic.py
- test_huchet.py + pepinieres_huchet.py
- actualiser.yml
- remplacement.py
- test_import_releve.py
- test_porte_greffe.py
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
- attitudejardin.py
- test_jardintropic.py
- lagreentouch.py
- CLAUDE.md

## God Nodes (most connected - your core abstractions)
1. `Offre` - 288 edges
2. `ClientPoli` - 215 edges
3. `prix_fr()` - 145 edges
4. `contenant()` - 129 edges
5. `InterditParRobots` - 122 edges
6. `taille_contenant()` - 92 edges
7. `repartis()` - 89 edges
8. `Plante` - 77 edges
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

## Communities (154 total, 36 thin omitted)

### Community 0 - "http.py"
Cohesion: 0.09
Nodes (4): _texte(), _texte(), ClientPoli, InterditParRobots

### Community 1 - "formatting.py + plantesavenue.py"
Cohesion: 0.07
Nodes (28): _format(), _contenant(), _sans_supplement(), _format(), _port(), _port(), contenant_pv(), forme_pv() (+20 more)

### Community 2 - "lots.py + corriger_offres.py"
Cohesion: 0.07
Nodes (11): completer(), _fr(), n_lot(), _nombre(), regrouper_lots(), reparer(), corriger_releve(), lignes_arrivee() (+3 more)

### Community 3 - "test_chutes.py + chutes.py"
Cohesion: 0.06
Nodes (15): compter(), ecartees_expres(), est_offre(), page(), voulue(), hors_plante(), melange_ecarte(), Regle (+7 more)

### Community 4 - "test_planfor.py + test_pepinieredelajarine.py"
Cohesion: 0.11
Nodes (13): Plante, Variete, BonnePlante, Formats, ligne(), releve(), Varietes, Especes (+5 more)

### Community 5 - "etape.yml"
Cohesion: 0.05
Nodes (42): BDD_EXPORT_URL, DATE_RELEVE, ESSAI, ETAPE, GH_TOKEN, LOTS_CHOISIS, MATRICE, TEMPS_MAX_S (+34 more)

### Community 6 - "run.py + chutes.py"
Cohesion: 0.07
Nodes (12): acceptee_depuis(), Chute, juger(), precedents(), ecrire_tsv(), _adaptateurs(), ecrire_fiche_releve(), erreurs_texte() (+4 more)

### Community 7 - "actualiser_mac.yml"
Cohesion: 0.05
Nodes (37): env, BDD_EXPORT_URL, BRANCHE, CHOIX, ESSAI, REPRENDRE, default, description (+29 more)

### Community 8 - "pepiniereauguste.py + test_pepiniereauguste.py"
Cohesion: 0.09
Nodes (12): Adaptateur, distinguer_greffes(), facturation(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte() (+4 more)

### Community 9 - "verifier_couleurs.py"
Cohesion: 0.10
Nodes (17): candidats(), client(), espece_de(), fiche_rhs(), fiches_par_espece(), index_rhs(), lire(), main() (+9 more)

### Community 10 - "aatreeshop.py + gaujard.py"
Cohesion: 0.08
Nodes (20): contenant(), declinaisons(), distinguer_greffes(), hauteur_de(), latin_de_page(), lot_de(), porte_greffe(), _prix() (+12 more)

### Community 11 - "bdd.py + extraire_lot.py"
Cohesion: 0.11
Nodes (16): _appliquer_equivalences(), lire_equivalences(), lire_equivalences_latin(), lire_plantes(), lire_varietes(), _liste(), Faire un lot (5 étapes), Faire un lot : extraire_lot.py puis lot.sh <ID> <CSV>, identifiant à importer (+8 more)

### Community 12 - "jardintropic.py"
Cohesion: 0.08
Nodes (11): Adaptateur, _est_bulbe(), _format(), _format_option(), _format_titre(), kit_jardintropic(), lot_jardintropic(), _nettoie_latin() (+3 more)

### Community 13 - "lagreentouch.py"
Cohesion: 0.08
Nodes (13): Adaptateur, _assortiment(), _contenant(), _decor(), _format_titre(), _hauteur(), _lire_page(), _nb() (+5 more)

### Community 14 - "test_couleurs.py"
Cohesion: 0.13
Nodes (5): Base, Decisions, FormesEtRestes, ligne(), Releve

### Community 15 - "matching.py"
Cohesion: 0.11
Nodes (15): autre_espece(), _autre_espece_latin(), autre_genre(), candidat_nom_commun(), contient(), _distance(), equivalence_utilisee(), _espece_d_une_autre_fiche() (+7 more)

### Community 16 - "notions.py"
Cohesion: 0.11
Nodes (7): nom_du_groupe(), charger(), empreinte(), _formes(), ident(), signer(), _simple()

### Community 17 - "corriger_offres.py"
Cohesion: 0.17
Nodes (4): Analyse, cle(), norm(), k()

### Community 18 - "import_releve.js"
Cohesion: 0.08
Nodes (9): assert, charger(), ctx, essais, Feuille, FICHIERS, fs, path (+1 more)

### Community 19 - "test_lagreentouch.py"
Cohesion: 0.13
Nodes (7): adaptateur(), analyse(), Assortiments, CachePot, Lots, Page, produit()

### Community 20 - "arboriverse.py + pepinieredelarz.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _texte(), Adaptateur, Adaptateur, _prix(), _texte(), Offre

### Community 21 - "pepinierejardinforet.py"
Cohesion: 0.14
Nodes (7): Adaptateur, _graphie(), _latin(), _prix(), _sans_greffe(), _sep(), _texte()

### Community 22 - "lapepinieredufruitier.py"
Cohesion: 0.12
Nodes (7): Adaptateur, distinguer_greffes(), _format(), _hauteur(), _nom_greffe(), _prix(), _texte()

### Community 23 - "plantandstories.py"
Cohesion: 0.10
Nodes (11): Adaptateur, _autre_fiche(), _contenant(), _format_titre(), _hauteur(), _hauteur_variete(), _hybrides_bdd(), _lire_option() (+3 more)

### Community 24 - "test_plantandstories.py"
Cohesion: 0.14
Nodes (6): analyse(), Assortiments, AutreFiche, lignes(), Options, plante()

### Community 25 - "botanic.py"
Cohesion: 0.12
Nodes (7): Adaptateur, _attribut(), _contenant(), fournisseur(), _hauteur(), _slug(), _texte()

### Community 26 - "promessedefleurs.py"
Cohesion: 0.11
Nodes (8): Adaptateur, offre(), contenant_pdf(), est_collection(), _fiches_validees(), groupe_de_varietes(), lire_collection(), tronc()

### Community 27 - "test_arborescence.py"
Cohesion: 0.14
Nodes (5): FauxHttp, Formats, get(), page(), releve()

### Community 28 - "arborescence.py"
Cohesion: 0.12
Nodes (8): Adaptateur, contenant_arbo(), _deplier(), FicheIllisible, _litres(), page_entiere(), taille_arbo(), _texte()

### Community 29 - "clorofila.py"
Cohesion: 0.14
Nodes (6): Adaptateur, autre_espece_nommee(), _fiches_validees(), _nom_attr(), _slug(), _texte()

### Community 30 - "naudet.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _contenant_page(), _degressifs(), _format_naudet(), _lot_naudet(), _txt()

### Community 31 - "asimine.py"
Cohesion: 0.16
Nodes (5): Adaptateur, _format(), _hauteur(), _prix(), _texte()

### Community 32 - "pepinieredelajarine.py"
Cohesion: 0.15
Nodes (6): Adaptateur, _apres_nom(), _greffe_multiple(), _morceaux(), _nom(), _texte()

### Community 33 - "couleurs.py"
Cohesion: 0.16
Nodes (9): _cle(), couleur_de(), couleur_vendue(), latin(), Liste, mot_couleur(), motif_accord(), norm() (+1 more)

### Community 34 - "test_formes_deux_prix.py"
Cohesion: 0.17
Nodes (16): _jardinerie(), lignes(), _meilland(), neuf(), _pascal(), _picvert(), test_jardinerie(), test_meilland() (+8 more)

### Community 35 - "alsagarden.py"
Cohesion: 0.16
Nodes (6): Adaptateur, _attribut(), _declinaison(), _prix(), _texte(), _titre_court()

### Community 36 - "planfor.py"
Cohesion: 0.14
Nodes (6): Adaptateur, _contenant(), _decoller(), _especes_citees(), _latin_juste(), _texte()

### Community 37 - "COORDINATION.md"
Cohesion: 0.12
Nodes (17): Archive, Coordination des conversations Claude sur le scraper (depuis le 15/12/2026), Découvertes : Arborescence, Découvertes : Botanic, Découvertes : Clorofila, Découvertes : La Maison du Bananier, Découvertes : Mes Arbustes (abandonné), Découvertes (onglet Découvertes, novembre 2026) (+9 more)

### Community 38 - "test_promessedefleurs.py"
Cohesion: 0.23
Nodes (5): Formats, Groupes, page(), plante(), releve()

### Community 39 - "lejardindesgazelles.py"
Cohesion: 0.18
Nodes (5): Adaptateur, _fmt_contenant(), _hauteur(), _slug(), _texte()

### Community 40 - "gammvert.py"
Cohesion: 0.19
Nodes (6): Adaptateur, parcourir(), _contenant(), _hauteur(), _slug(), _texte()

### Community 41 - "heijnen.py"
Cohesion: 0.17
Nodes (7): Adaptateur, _contenant(), _hauteur(), _jsonld(), _n(), _prop(), _slug()

### Community 42 - "leaderplant.py"
Cohesion: 0.17
Nodes (5): Adaptateur, ligne(), _hauteur(), _port(), _texte()

### Community 43 - "plantearomatique.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _donnees(), _texte()

### Community 44 - "matching.py + DEMARRAGE.md"
Cohesion: 0.18
Nodes (11): _apres(), cultivar_cite(), _tokens(), variete_du_titre(), variete_fiches(), Corriger les variétés de l'onglet Offres (sans écrire dans Offres), Règles ajoutées le 19/11/2026 (contrôle des offres des 10 plantes les plus vendues), Corriger les variétés d'Offres : corriger_offres.py puis decrire_varietes.py, sans écrire dans Offres (+3 more)

### Community 45 - "actualiser.yml + bilan_run.py"
Cohesion: 0.13
Nodes (12): env, BRANCHE, name, on, schedule, permissions, actions, contents (+4 more)

### Community 46 - "etape.yml"
Cohesion: 0.12
Nodes (16): required, required, type, required, type, date, etape, matrice (+8 more)

### Community 47 - "test_tronc_age.py"
Cohesion: 0.24
Nodes (4): Chaine, lignes(), offre(), ScriptImport

### Community 48 - "test_willemse_bakker.py"
Cohesion: 0.25
Nodes (7): DeuxSites, f(), f(), f(), f(), f(), releve()

### Community 49 - "jardinecologique.py"
Cohesion: 0.19
Nodes (5): Adaptateur, _contenant(), _pot(), _prix(), _texte()

### Community 50 - "lafermedemargaux.py"
Cohesion: 0.20
Nodes (6): Adaptateur, distinguer_greffes(), _nom_greffe(), _porte_greffe(), _texte(), _variete()

### Community 51 - "lamaisondubananier.py"
Cohesion: 0.21
Nodes (5): Adaptateur, noter(), _fiches_validees(), _sans_ancre(), _texte()

### Community 52 - "meillandrichardier.py"
Cohesion: 0.21
Nodes (4): Adaptateur, contenant_mr(), _groupe(), _texte()

### Community 53 - "rosesandreeve.py"
Cohesion: 0.21
Nodes (5): Adaptateur, _formats(), _produit(), _rosa(), _texte()

### Community 54 - "baisses.py"
Cohesion: 0.24
Nodes (9): _ajoute(), cle(), cle_offre(), _fr(), _nombre(), _ordre(), precedents(), suspectes() (+1 more)

### Community 55 - "http.py + test_robots.py"
Cohesion: 0.23
Nodes (8): jeton_robot(), Robots, _vise_notre_robot(), test_autre_robot_ne_nous_bloque_pas(), test_groupe_etoile(), test_groupe_specifique_nous_bloque(), test_jeton(), test_obot_ne_nous_vise_pas()

### Community 56 - "DEMARRAGE.md + etape.yml"
Cohesion: 0.18
Nodes (12): Actualisation automatique (prix, stocks), sans Claude, env, BRANCHE, name, Actualisation automatique des prix le 1er et le 15 du mois (GitHub Actions, étapes de 5 h 30), Fraîcheur des prix : relevé toutes les 1 à 2 semaines, 30 jours au plus, Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs, Page Comparateur /admin/comparateur/ : offres, fraîcheur des prix, relevés, conflits par pépinière (+4 more)

### Community 57 - "fermedesaintemarthe.py"
Cohesion: 0.20
Nodes (4): Adaptateur, _latin(), _nettoyer_titre(), _texte()

### Community 58 - "georgesdelbard.py"
Cohesion: 0.18
Nodes (4): Adaptateur, lire_fiche(), _skus(), _texte()

### Community 59 - "pepinieresrouxel.py"
Cohesion: 0.20
Nodes (3): Adaptateur, _nom_site(), _texte()

### Community 60 - "serreodelices.py"
Cohesion: 0.21
Nodes (4): Adaptateur, _attribut(), _prix(), _texte()

### Community 61 - "formatting.py + DEMARRAGE.md"
Cohesion: 0.16
Nodes (8): frais_port(), _frais_port(), quantite_de(), État, Onglet Livraison : frais de port par pépinière (PMP.port), Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros), Quantité et type de produit des offres (colonnes S et T d'Offres, 20/12/2026), Quantite

### Community 62 - "test_chutes.py"
Cohesion: 0.23
Nodes (3): offre(), Relevé, releve()

### Community 63 - "test_plantesavenue.py"
Cohesion: 0.22
Nodes (10): lire(), test_age_et_label_en_notes(), test_espece_voisine_refusee(), test_formes_conduites(), test_graines(), test_hauteur_sans_unite(), test_inchanges(), test_lot_de_pots() (+2 more)

### Community 65 - "jardindupicvert.py"
Cohesion: 0.22
Nodes (3): Adaptateur, _slug(), _texte()

### Community 66 - "pentyfruits.py"
Cohesion: 0.23
Nodes (4): Adaptateur, _contenant(), _en_tete(), _texte()

### Community 67 - "santonine.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 68 - "verdiagarden.py"
Cohesion: 0.24
Nodes (5): Adaptateur, _cm(), _hauteur_titre(), _nom_seul(), _texte()

### Community 69 - "zfarm.py"
Cohesion: 0.23
Nodes (6): Adaptateur, bareme(), conditionnement(), hauteur_de(), _prix_api(), _texte()

### Community 70 - "actualiser.yml"
Cohesion: 0.18
Nodes (13): steps, CHOIX, ESSAI, steps, continue-on-error, env, id, run (+5 more)

### Community 71 - "test_autre_espece.py"
Cohesion: 0.23
Nodes (3): AutreEspece, HorsPlante, plante()

### Community 73 - "aquastore.py"
Cohesion: 0.26
Nodes (4): Adaptateur, _num(), _texte(), _var()

### Community 74 - "aromatiques.py"
Cohesion: 0.26
Nodes (3): Adaptateur, _format(), _texte()

### Community 75 - "aucoindufruit.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _charge_next(), _objet(), _texte()

### Community 77 - "jabouin.py"
Cohesion: 0.23
Nodes (6): Adaptateur, _cle(), _grille(), _num(), _texte(), _variete()

### Community 78 - "jardinerie.py"
Cohesion: 0.27
Nodes (4): Adaptateur, _latin(), _prix(), _texte()

### Community 79 - "lejardindeau.py"
Cohesion: 0.24
Nodes (4): Adaptateur, _lire_format(), _produit_ld(), _texte()

### Community 80 - "lejardindepascal.py"
Cohesion: 0.23
Nodes (4): Adaptateur, option_grisee(), _prix(), _texte()

### Community 82 - "test_refus_temporaire.py"
Cohesion: 0.32
Nodes (7): client(), Rep, test_403_arret_immediat(), test_pause_puis_succes(), test_refus_persistant_est_temporaire(), test_retry_after_plafonne(), test_retry_after_plus_long()

### Community 83 - "test_jardintropic.py"
Cohesion: 0.38
Nodes (4): Fiche, fiche(), Melanges, plante()

### Community 85 - "attitudejardin.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _prix(), _texte()

### Community 86 - "bakker.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 87 - "foudebassin.py"
Cohesion: 0.25
Nodes (3): Adaptateur, _format(), _texte()

### Community 88 - "jardinnelumbo.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _prix(), _texte()

### Community 90 - "ripaud.py"
Cohesion: 0.27
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 91 - "willemse.py"
Cohesion: 0.29
Nodes (3): Adaptateur, groupe_de_varietes(), _texte()

### Community 92 - "decrire_varietes.py"
Cohesion: 0.29
Nodes (6): extraire(), lire_site(), main(), metres(), simple(), texte()

### Community 93 - "PASSATION.md"
Cohesion: 0.18
Nodes (10): Ce qu'on sait du site Promesse de Fleurs, Données d'entrée, Décisions prises avec l'utilisatrice, Format de sortie (onglet Offres, 16 colonnes, dans cet ordre), Où en est le projet (05/11/2026), Passation : comparateur de prix BDD Plante, Pour éviter les conflits entre les deux comptes, Prompt à coller dans le second compte (+2 more)

### Community 94 - "test_clorofila.py"
Cohesion: 0.36
Nodes (3): AutreEspece, nommee(), plante()

### Community 95 - "test_jardintropic.py"
Cohesion: 0.27
Nodes (3): option(), Tailles, titre()

### Community 96 - "chateldesvivaces.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 98 - "pepinieres_huchet.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _nombre(), _texte()

### Community 99 - "rouepepinieres.py"
Cohesion: 0.29
Nodes (3): Adaptateur, _prix(), _texte()

### Community 101 - "vegetaleo.py"
Cohesion: 0.24
Nodes (3): Adaptateur, _latin(), _texte()

### Community 102 - "matching.py + SKILL.md"
Cohesion: 0.24
Nodes (6): 3. Écrire l'adaptateur, hors_plante(), latin_sur_fiche(), recu_d_une_autre_plante(), regles_hors_plante(), _texte_regle()

### Community 103 - "formatting.py + test_tronc_age.py"
Cohesion: 0.27
Nodes (4): age_de(), circonference_de(), _segments(), Lecture

### Community 104 - "test_zfarm.py + test_type_quantite.py"
Cohesion: 0.24
Nodes (3): type_produit_de(), TypeProduit, test_conditionnement_et_hauteur()

### Community 106 - "DEMARRAGE.md + lot.sh"
Cohesion: 0.22
Nodes (6): Branche commune, Démarrage rapide (à lire en premier, à la place de PASSATION.md et du README), Règles essentielles, Scraper des pépinières : dépôt scraper-pepiniere, branche commune claude/vibrant-keller-jibr76, lot.sh script, publier.sh script

### Community 109 - "hippuris.py"
Cohesion: 0.39
Nodes (3): Adaptateur, nom_corrige(), _texte()

### Community 113 - "DEMARRAGE.md + verdict_essai.py"
Cohesion: 0.28
Nodes (5): Nouvelle pépinière, Mise en service progressive d'un adaptateur : essai, rodage, auto, Un adaptateur par pépinière : adapters/<nom>.py avec NOM, PREFIXE et Adaptateur.releve, publier_releves.sh script, verdict()

### Community 114 - "actualiser.yml"
Cohesion: 0.22
Nodes (9): default, description, type, essai, pepinieres, workflow_dispatch, default, description (+1 more)

### Community 115 - "test_attitudejardin.py"
Cohesion: 0.44
Nodes (3): analyse(), fructif(), FruitsGarantis

### Community 116 - "test_lapepinieredufruitier.py"
Cohesion: 0.28
Nodes (3): Groupes, PorteGreffe, releve()

### Community 119 - "plantesavenue.py"
Cohesion: 0.39
Nodes (3): Adaptateur, _prix(), _texte()

### Community 121 - "SKILL.md"
Cohesion: 0.25
Nodes (8): 1. Vérifier que la pépinière est nouvelle, 2. Étudier le site (sans coder) puis faire le rapport, 4. Choisir les plantes de l'essai et tester, 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet), 6. Publier et lancer l'essai, 7. Lire l'essai, 8. Rodage puis validation, Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

### Community 122 - "COULEURS.md"
Cohesion: 0.25
Nodes (7): Clés de rapprochement du scraper (faites), Colonne « Couleur » (W), après U « Circonférence du tronc » et V « Âge », Couleurs notées comme variétés (22/12/2026), Historique des prix du site (à faire, dépôt `pickmyplant`, `scripts/export.mjs`, `clesOffres`), Outils, Règle (décision du propriétaire, plante par plante), À faire après la mise en service : noms coupés

### Community 123 - "actualiser.yml"
Cohesion: 0.39
Nodes (8): with, with, with, with, with, date, etape, matrice

### Community 124 - "README.md"
Cohesion: 0.25
Nodes (7): Entrée, Lancer, Organisation, Règles appliquées, scraper-pepiniere, Écriture dans la Google Sheet (bouton d'import), Équivalences de variétés

### Community 127 - "plantesshopping.py"
Cohesion: 0.38
Nodes (3): _port(), _prix(), _texte()

### Community 130 - "test_huchet.py + pepinieres_huchet.py"
Cohesion: 0.47
Nodes (3): note_format_sans_contenant(), test_autre_format(), test_bonsai_plateau()

### Community 131 - "actualiser.yml"
Cohesion: 0.33
Nodes (6): jobs, lister, outputs, runs-on, date, github

### Community 132 - "remplacement.py"
Cohesion: 0.47
Nodes (3): main(), plages(), valeurs()

### Community 135 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape2

### Community 136 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape3

### Community 137 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape4

### Community 138 - "actualiser.yml"
Cohesion: 0.40
Nodes (5): if, needs, secrets, uses, etape5

### Community 139 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): if, needs, runs-on, bilan

### Community 140 - "actualiser.yml"
Cohesion: 0.50
Nodes (4): needs, secrets, uses, etape1

## Knowledge Gaps
- **1 isolated node(s):** `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 763 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Offre` connect `arboriverse.py + pepinieredelarz.py` to `http.py`, `formatting.py + plantesavenue.py`, `lots.py + corriger_offres.py`, `test_chutes.py + chutes.py`, `run.py + chutes.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `aatreeshop.py + gaujard.py`, `jardintropic.py`, `lagreentouch.py`, `pepinierejardinforet.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `asimine.py`, `pepinieredelajarine.py`, `alsagarden.py`, `planfor.py`, `lejardindesgazelles.py`, `gammvert.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `test_tronc_age.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `meillandrichardier.py`, `rosesandreeve.py`, `fermedesaintemarthe.py`, `georgesdelbard.py`, `pepinieresrouxel.py`, `serreodelices.py`, `formatting.py + DEMARRAGE.md`, `test_chutes.py`, `aromaticulture.py`, `jardindupicvert.py`, `pentyfruits.py`, `santonine.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `aucoindufruit.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `attitudejardin.py`, `bakker.py`, `foudebassin.py`, `jardinnelumbo.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `matching.py + SKILL.md`, `hippuris.py`, `mapepiniere.py`, `rayondeserre.py`, `truffaut.py + http.py`, `aatreeshop.py`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `plantesshopping.py`, `plantesshopping.py`, `truffaut.py + botanic.py`, `attitudejardin.py`, `lamaisondubananier.py`?**
  _High betweenness centrality (0.175) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `Offre` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`Offre` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Pépinières écartées : Mes Arbustes (Cloudflare), Biotop (tarifs 2024, catalogue de gros)` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `http.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08543096872616324 - nodes in this community are weakly interconnected._
- **Why does `ClientPoli` connect `http.py` to `formatting.py + plantesavenue.py`, `truffaut.py + botanic.py`, `pepiniereauguste.py + test_pepiniereauguste.py`, `verifier_couleurs.py`, `jardintropic.py`, `lagreentouch.py`, `attitudejardin.py`, `lamaisondubananier.py`, `arboriverse.py + pepinieredelarz.py`, `pepinierejardinforet.py`, `lapepinieredufruitier.py`, `plantandstories.py`, `botanic.py`, `promessedefleurs.py`, `arborescence.py`, `clorofila.py`, `naudet.py`, `asimine.py`, `pepinieredelajarine.py`, `alsagarden.py`, `planfor.py`, `lejardindesgazelles.py`, `gammvert.py`, `heijnen.py`, `leaderplant.py`, `plantearomatique.py`, `jardinecologique.py`, `lafermedemargaux.py`, `lamaisondubananier.py`, `meillandrichardier.py`, `rosesandreeve.py`, `fermedesaintemarthe.py`, `georgesdelbard.py`, `pepinieresrouxel.py`, `serreodelices.py`, `aromaticulture.py`, `jardindupicvert.py`, `pentyfruits.py`, `santonine.py`, `verdiagarden.py`, `zfarm.py`, `aquastore.py`, `aromatiques.py`, `aucoindufruit.py`, `gaujard.py`, `jabouin.py`, `jardinerie.py`, `lejardindeau.py`, `lejardindepascal.py`, `lesjardinsdhautiere.py`, `attitudejardin.py`, `bakker.py`, `foudebassin.py`, `jardinnelumbo.py`, `promofleur.py`, `ripaud.py`, `willemse.py`, `decrire_varietes.py`, `chateldesvivaces.py`, `croux.py`, `pepinieres_huchet.py`, `rouepepinieres.py`, `senteursduquercy.py`, `vegetaleo.py`, `matching.py + SKILL.md`, `http.py`, `hippuris.py`, `mapepiniere.py`, `rayondeserre.py`, `truffaut.py + http.py`, `aatreeshop.py`, `pepinieredesfruitiers.py`, `plantesavenue.py`, `plantesshopping.py`, `plantesshopping.py`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ClientPoli` (e.g. with `Adaptateur` and `Adaptateur`) actually correct?**
  _`ClientPoli` has 69 INFERRED edges - model-reasoned connections that need verification._
- **Should `formatting.py + plantesavenue.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06639427987742594 - nodes in this community are weakly interconnected._