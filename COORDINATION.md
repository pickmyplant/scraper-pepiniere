# Coordination des conversations Claude sur le scraper (depuis le 15/12/2026)

La Sheet « Coordination Claude – Comparateur pépinières (Sheet) » est **archivée** le 15/12/2026 (décision de
l'utilisatrice) : ne plus la lire ni y écrire. Ce qui servait encore est ici, donc dans la map Graphify
(`graphify section "<titre>"`). Le bouton d'import (`outils/import_releve.gs`) n'y écrit plus rien.

## Où se fait quoi

| Besoin | Avant (Sheet de coordination) | Maintenant |
|---|---|---|
| Règles de travail | onglet Règles | ce fichier et `DEMARRAGE.md` (« Règles essentielles ») |
| Savoir si un site est déjà fait ou en cours | onglet Réservations | `ls adapters/` et l'historique de la branche commune (section suivante) |
| Identifiant de relevé libre | onglet Réservations | `ls releves/ \| grep '^<PREFIXE>-<date>'` sur la branche commune |
| Découverte sur un site | onglet Découvertes | docstring de `adapters/<nom>.py` (et section « Découvertes » ci-dessous pour les anciennes) |
| Question à trancher par l'utilisatrice | onglet Questions | BDD Plante, onglet Remarques : une ligne, colonne I « Qui fait le travail » = « Ugo (à trancher) », jamais en colonne C |
| Trace d'un passage | onglet Journal | commits du dépôt ; onglet Journal de la BDD seulement quand on écrit dans la BDD |

## Éviter de travailler à deux sur le même site
Il n'y a plus deux Claude en parallèle sur des lots de plantes : chaque conversation prend une pépinière entière.
Avant de commencer, sur la branche commune :
`git log origin/claude/vibrant-keller-jibr76 --since=3.days --oneline -- adapters/<nom>.py` et `ls releves/ | grep '^<PREFIXE>-' | tail -3`.
Un commit de moins de 3 jours sur ce site par une autre conversation : demander à l'utilisatrice avant de toucher au site.

## Règles reprises de l'onglet Règles
1. Une seule session à la fois par pépinière. Délais : 3 à 5 s par défaut, ou ce que la pépinière permet (`DELAIS_PAR_SITE` de `config.py`, Planfor : 1 à 2 s sur accord) ; toujours le Crawl-delay de robots.txt.
2. Offres n'est rempli que par le bouton de la BDD : relevé lancé avec `--releve <ID>`, commit et push, puis Relevés > Importer un relevé (ou import automatique de `releves/a_importer.txt`). Jamais de recopie par le connecteur.
3. Question à trancher : une ligne dans Remarques de la BDD (voir le tableau), sans décider seul.
4. Plante non trouvée sur une pépinière : une ligne « Non trouvé » dans le relevé (Statut « À vérifier »), écrite par `run.py` (décision du 05/11/2026).
5. Mise à jour d'un relevé (même pépinière, mêmes plantes) : le bouton d'import remplace les anciennes lignes ; l'historique reste dans les TSV de `releves/`.
6. Économiser les tokens : map Graphify d'abord, seulement les onglets et colonnes utiles, relire un relevé avec `outils/resume.py`.

## Découvertes (onglet Découvertes, novembre 2026)
Les découvertes plus récentes sont dans la docstring de chaque adaptateur.

### Découvertes : tous les sites
- Noms latins : tolérance d'une ou deux lettres sur l'espèce (cattleianum / cattleyanum) avec note ; équivalences validées dans `data/equivalences_latin.csv` (Citrus fortunella = Citrus japonica).

### Découvertes : Promesse de Fleurs
- Recherche interdite par robots.txt : fiches trouvées par le sitemap public (titres d'image « Nom commun – Nom latin », ~31 700 URL).
- JSON-LD ProductGroup complet : un format par variante, prix, stock, prix dégressifs.
- Coloris vendus comme variétés (laurier-rose Rose, Blanc…) : gardés tels quels.
- Erreurs 503 ponctuelles : relevé à 6-9 s depuis le 14/12/2026.

### Découvertes : Mes Arbustes (abandonné)
- 403 et défi Cloudflare (cf-mitigated: challenge) sur tout le site, Crawl-delay 10. Aucun contournement. Piste : flux produits ou affiliation.

### Découvertes : Planfor
- robots.txt Allow: / sans Crawl-delay, pas de sitemap ; recherche GET autorisée (`index.php?action=formulaire_recherche&motclef=…`).
- La recherche gère mal deux mots : un seul mot (« Erythrina »). Ordre : genre + espèce, synonymes, genre seul, nom commun, variétés non génériques.
- JSON-LD Product, une offre par format ; une fiche peut regrouper plusieurs variétés (lire la variété offre par offre).
- Fiche sans données produit ni bouton panier = indisponible : ligne Rupture si le nom latin correspond.
- Promotions « Offre exceptionnelle -X % » sans prix d'origine ; vend surtout du plein air (peu de plantes tropicales).

### Découvertes : Arborescence
- robots.txt permissif ; sitemap `/sitemap-products.xml` (~6 800 fiches, « NOM LATIN (NOM COMMUN) ») ; pas de JSON-LD : formats et prix (DH) dans `window.__variants__` ; une page regroupe plusieurs fiches du sitemap ; stock non affiché.

### Découvertes : Clorofila
- WooCommerce derrière Cloudflare ; sitemap `/product-sitemap.xml` (~500 fiches, slug souvent en français seul) ; JSON-LD Product (nom latin dans la description) et `data-product_variations` (hauteur, prix MAD, stock) ; API Store : 403 ; contenant jamais indiqué.

### Découvertes : La Maison du Bananier
- PrestaShop sans JSON-LD ; recherche interdite ; sitemap de mars 2025 (fiches en 404) complété par les listes de catégories (`?page=N`) ; index mis en cache 7 jours ; prix et stock dans le tableau « Taille de pot / Prix / Qté disponible » ; le reCAPTCHA v3 du formulaire de contact n'est pas un défi.

### Découvertes : Truffaut
- Magento + marketplace Mirakl ; recherche interdite ; sitemap `/v6/sitemapindex.xml` (~327 000 URL, nom latin dans l'adresse) ; une fiche = un format, JSON-LD Product, prix barré `oldPrice` ; fiches de vendeurs marketplace écartées sauf Arborix et Bloomique (« Vendu et expédié par Truffaut » relevé, décision du 14/11/2026).

### Découvertes : Plantes Avenue
- PrestaShop ; recherche interdite ; sitemaps 1_fr_0 et 1_fr_1 (~9 800 fiches) ; Genre / Espèce / Variété dans le JSON `data-product`, formats et stock dans `#product_combinations`.

### Découvertes : Botanic
- Plante livrée par un fournisseur : données de la page produit, sans le panier (il réserve le stock) : `unic_product_shipping_ldd` (true = fournisseur), `unic_product_supplier_label`, `unic_product_shipping_ldd_fee`.
- Décision du 20/11/2026 : Pépinière = « Botanic - <fournisseur> », montant des frais dans Notes ; tarif Botanic de base dans l'onglet Livraison. Chaque nouveau fournisseur : une ligne dans Pépinières et dans Livraison de la BDD.

## Archive
- Sheet archivée : ID `1QfeIyLnsM3EMQf_cc1KmPNYQ1xJJzRG_kYJr5ZfIFIM` (Réservations et Journal du 04/11 au 15/12/2026, environ 40 questions de novembre restées « Ouvertes » sur les relevés manuels).
- Plus ancien : Google Doc « Coordination Claude – Comparateur pépinières », ID `1xBP17AeTDRVC86GzNqxWDZ6n0m06w4lxILCR9_l09Q8`.
