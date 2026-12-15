---
name: nouvel-adaptateur
description: Créer l'adaptateur d'une nouvelle pépinière pour le relevé « Actualiser les offres » (dépôt scraper-pepiniere), de l'étude du site jusqu'à la mise en service automatique — rapport, code, onglets Pépinières et Livraison de la BDD, essai sur GitHub, rodage, validation. À utiliser dès qu'on demande d'ajouter, d'étudier ou de brancher une pépinière, une jardinerie ou un site marchand au comparateur.
---

# Nouvel adaptateur de pépinière (parcours complet, 15/12/2026)

Un adaptateur n'entre dans le relevé complet qu'après trois paliers, notés en tête du fichier :
`MISE_EN_SERVICE = "essai"` → `"rodage"` → `"auto"` (absent = `auto`, cas des anciens adaptateurs).

| Palier | Ce que fait le relevé automatique (`actualiser.yml`, `outils/actualiser.sh`) | Passage au suivant |
|---|---|---|
| `essai` | Jamais dans le run du 1er/15. Seulement la case « Essai » (≈ 10 plantes de `data/essai/<nom>.txt`), relevé `<PREFIXE>-<date>-ESSAI` publié mais **non importé** | Le Claude, si l'essai est bon (étape 7) |
| `rodage` | Seulement le lot 1 (100 plantes), importé comme les autres | **L'utilisatrice**, sur le rapport du Claude (étape 8) |
| `auto` | Toute la BDD | — |

Règles de toujours : robots.txt respecté, une requête à la fois, arrêt sur 403/405/captcha sans contourner,
jamais d'écriture dans l'onglet Offres, rien de secret dans les commits (`DEMARRAGE.md`, « Règles essentielles »).

## 1. Vérifier que la pépinière est nouvelle
- `ls adapters/` et `grep -h '^PREFIXE' adapters/*.py | sort` (préfixe de 3 lettres libre).
- Écartées ou abandonnées : `DEMARRAGE.md`, « État » (Mes Arbustes, Biotop…) ; personne d'autre dessus : `COORDINATION.md`, « Éviter de travailler à deux sur le même site ».
- BDD Plante, onglet Pépinières : lire seulement la colonne A (`Pépinières!A:A`) pour voir si la ligne existe déjà.

## 2. Étudier le site (sans coder) puis faire le rapport
Requêtes à la main, espacées : `robots.txt`, sitemap, une fiche produit. Reconnaître la plateforme et la meilleure source :

| Plateforme (indice) | Source à essayer d'abord | Adaptateur de référence |
|---|---|---|
| WooCommerce (`/wp-content/`) | API Store `/wp-json/wc/store/v1/products?per_page=100` | `serreodelices.py`, `alsagarden.py` (déclinaisons : `lapepinieredufruitier.py`) |
| PrestaShop (`/modules/`, `id_product`) | sitemap produits + JSON-LD ou cartes de déclinaisons | `ripaud.py`, `senteursduquercy.py` |
| Shopify (`cdn.shopify.com`) | `/products.json?limit=250&page=n` | `vegetaleo.py`, `arboriverse.py` |
| Magento | sitemap + recherche | `meillandrichardier.py`, `leaderplant.py` |
| Wix | sitemap produits | `pepinieredesfruitiers.py` |
| Autre (JSON-LD Product) | recherche du site + JSON-LD | `planfor.py`, `aatreeshop.py` (LogiVert) |

Relever aussi, pour l'étape 5 :
- **Pépinières** : pays, type (Généraliste / Spécialisée (…) / Pépinière), pays livrés, contact (adresse du service client publiée).
- **Livraison** : la page des frais de port (seuils, prix, franco, express, port par plante, devise).
- **Affiliation** : Affilae (`publisher_programs_list`, paramètre `search` = nom du site) ; Awin (`awin_list_programmes`, `relationship` notjoined, `country_code` FR) n'a pas de recherche par nom (environ 750 programmes) : n'y chercher que si le site affiche un lien Awin, sinon noter « Awin non vérifié » ; Adtraction (`api.adtraction.com`) de même.

Rapport à l'utilisatrice, court, dans cet ordre :
1. Site, plateforme, taille du catalogue, plantes de la BDD qu'il vend (ordre de grandeur).
2. Source choisie et ce qu'elle donne (prix, stock, formats, variétés, nom latin), avec ce qui manque.
3. robots.txt et délai proposé (`DELAIS_PAR_SITE` de `config.py` si plus lent que 3-5 s ; Crawl-delay respecté).
4. Durée estimée d'un relevé complet (nombre de requêtes × délai) : au-delà de 5 h, parties parallèles (`PARTIES`).
5. Valeurs prévues pour Pépinières et Livraison, et programme d'affiliation trouvé (ou « aucun »).
6. Points à trancher.

**Attendre son feu vert.** Une question qu'elle ne tranche pas tout de suite : une ligne dans l'onglet Remarques de la BDD, « Qui fait le travail » = « Ugo (à trancher) ».

## 3. Écrire l'adaptateur
- Un seul fichier `adapters/<nom>.py` (rien à déclarer ailleurs), en partant de l'adaptateur de référence de la plateforme.
  En tête : docstring (site, méthode, particularités), `NOM = "..."` (**exactement** le nom de la colonne A de Pépinières),
  `MISE_EN_SERVICE = "essai"`, `PREFIXE = "XXX"`, classe `Adaptateur` avec `releve(plante, date) -> (offres, anomalies)`.
- Tout ce qui porte un nom (fichiers de cache `index_<préfixe>_…`, échantillons `data/plantes_<PREFIXE>-…`) prend le préfixe de l'adaptateur, jamais celui d'un autre site (Aromatiques.fr et Aromaticulture partageaient `ARO` et le même cache, 15/12/2026).
- Toujours passer par `core.http.ClientPoli` (robots.txt, délai, pauses 429/503), `core.matching` (`latin_sur_fiche`, `autre_espece`, variété) et `core.formatting.Offre`.
- Frais de port par offre seulement s'ils dépendent du produit (cas Truffaut) ; sinon ils vont dans Livraison (étape 5).
- Délai propre au site : `DELAIS_PAR_SITE` de `config.py`.

## 4. Choisir les plantes de l'essai et tester
- `data/essai/<nom>.txt` : 8 à 12 IDs de la BDD que le site vend vraiment (variés : avec et sans variété, plusieurs formats, une en rupture si possible), un par ligne, commentaire après `#`. Sans ce fichier, l'essai prend les 10 premières plantes, souvent absentes d'un site spécialisé.
- Test local si le réseau de la session atteint le site : `python outils/extraire_lot.py P001 P999999`, puis
  `python run.py --pepiniere <nom> --ids P0xx,P0yy --sortie /tmp/essai.tsv`. Regarder seulement les anomalies et 3 ou 4 lignes.
  Si le site n'est pas joignable d'ici, le dire : l'essai GitHub (étape 6) sert de test.

## 5. Onglets Pépinières et Livraison de la BDD (connecteur, un appel par onglet)
BDD Plante : `1-jgpIhnAYTMXQ6DMYipqoll3DNkgdMOpCRoqwdwnUqM`. Ajouter à la fin, sans relire les onglets.
- **Pépinières** (A à J) : Pépinière (= `NOM`), Pays, Site, Type, Livre en, Programme d'affiliation, Statut affiliation (« À vérifier », ou « Inscrite » si un programme est actif), Commission, Contact, Notes (une phrase sur la pépinière, source).
- **Livraison** (A à N, une ligne par tarif) : Pépinière, Pays livré, Commande à partir de, Plante à partir de (cm), Pot à partir de (L), Quantité à partir de, Poids par plante, Prix, Par plante en plus, Express en plus, Devise, Relevé le (JJ/MM/AAAA), Source (URL de la page des frais de port), Notes (« Relevé par Claude »).
  Aucun tarif publié : pas de ligne, et « Frais de port non publiés » dans la Note de Pépinières.
  Si les tarifs ne sont pas publiés, ou s'ils dépendent du poids ou du montant au point que les lignes ne sont qu'approchées, essayer d'abord un panier de visiteur (API panier du site, sans commander). Si ça ne suffit pas (site bloqué, panier sans tarif, contradiction entre pages) : une ligne dans **Remarques** pour qu'Ugo simule les paniers à la main. Date en A, rien en B ni en C (formule) ; D « Test de panier (frais de port) — … Pépinière : <NOM>. » avec ce qui est connu, ce qui manque et les paniers à tester (petite plante, arbuste 3 à 5 L, environ 60 €, au-dessus du seuil de gratuité ; plus selon le cas), et « Noter en F, pour chaque panier : contenu, mode de livraison, prix du port, date » ; E « Nouvelle » ; G « Claude Pickmyplant (frais de port, JJ/MM/AAAA) » ; I « Ugo (à vérifier) ». Exemples : lignes 497 à 516 (15/12/2026). Quand Ugo a noté ses résultats, le Claude les reporte dans Livraison et passe la remarque en « Intégrée ».
- **Journal** : une ligne (Date, « Claude Pickmyplant » ou l'agent, « Pépinières, Livraison », ID vide, Plante vide, colonnes, résumé avec la source, « Fait », « Demande d'Ugo »).

## 6. Publier et lancer l'essai
- `python3 outils/graphify/construire-map.py`, commit (adaptateur, `data/essai/<nom>.txt`, `config.py`, map), puis `outils/publier.sh`.
- L'utilisatrice lance l'essai : GitHub > Actions > « Actualiser les offres » > Run workflow, pépinière `<nom>`, case **Essai** cochée.
  Le résumé du run donne le verdict (« accepté depuis les serveurs de GitHub… » ou « REFUSÉ… »).
- Refusé depuis GitHub (403, 405, captcha) : ajouter `<nom>` à `MAC` dans `actualiser.yml` et à la liste par défaut de
  `actualiser_mac.yml` (les deux fichiers doivent aussi être recopiés sur `main`), puis essai par « Actualiser les offres (Mac) », case Essai.

## 7. Lire l'essai
Lire seulement `releves/<PREFIXE>-<date>-ESSAI.json` sur la branche commune, puis le TSV avec `python outils/resume.py releves/<ID>.tsv`.
Critères pour passer en rodage :
- résultat « Complet » (ou « Partiel » expliqué) ;
- au moins une offre pour la plupart des plantes de `data/essai/<nom>.txt` ;
- prix, stock et format justes sur 3 offres vérifiées à la main sur le site ;
- aucune offre rattachée à une autre espèce ; variétés reconnues quand le site les nomme.
Corriger l'adaptateur et relancer l'essai si besoin. Sinon : `MISE_EN_SERVICE = "rodage"`, map, commit, `outils/publier.sh`.

## 8. Rodage puis validation
- Le run suivant (ou un lancement à la main avec `<nom>`) ne relève que le lot 1 et l'importe.
- Rapport à l'utilisatrice : bilan du run (lots, erreurs, durée du lot), nombre d'offres, cas « À vérifier » du résumé, baisses ou prix étranges.
- **Sur son accord seulement** : `MISE_EN_SERVICE = "auto"`, map, commit, `outils/publier.sh`. Mettre à jour la ligne « Adaptateurs » de `DEMARRAGE.md` si le site a une particularité.
