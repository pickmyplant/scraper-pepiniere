"""Adaptateur Pépinière de l'Arz (https://www.pepinieredelarz.fr, WooCommerce ; Peillac, Morbihan) : cassissiers,
groseilliers, framboisiers et quelques fruitiers, tous vendus en racines nues de décembre à mars.

Étude du 20/12/2026 : robots.txt n'interdit que le panier (?add-to-cart=), les journaux et l'administration ;
l'API Store publique (/wp-json/wc/store/v1/products, 110 produits, 2 requêtes) donne titre, prix (centimes), stock,
rubrique. Aucune fiche HTML n'est ouverte. Produits tous « simples » (pas de déclinaisons) ; un seul prix.

Particularités :
- aucun nom latin sur le site : titre « Cassissier Bona » (nom commun + variété). La plante est reconnue par la
  rubrique (cassissiers = Ribes nigrum, etc., table RUBRIQUES) ;
- « Groseillier à maquereau sans épines Captivator » : la mention « sans épines » n'est pas la variété ;
- rubrique « nos-boutures » (boutures à 5 €, autre produit que le plant) et lots (Duo, Trio, Pack) écartés ;
- caseilliers (Josta, Rita, Anita : hybrides) non rattachés : pas de fiche BDD ;
- tous les plants sont en racines nues (page Livraison) : format « Racines nues » ;
- vente de décembre à mars seulement : hors saison les fiches passent « Épuisé » (relevé « Rupture »).
Pas de test de panier possible : les requêtes POST sont arrêtées par un défi anti-robot de l'hébergeur (o2switch).
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Pépinière de l'Arz"
MISE_EN_SERVICE = "rodage"
PREFIXE = "ARZ"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.pepinieredelarz.fr"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
# rubrique du site -> nom latin de l'espèce
RUBRIQUES = {
    "cassissiers": "Ribes nigrum", "groseilliers": "Ribes rubrum", "groseilliers_a_maquereau": "Ribes uva-crispa",
    "framboisiers": "Rubus idaeus", "pommiers": "Malus domestica", "pruniers": "Prunus domestica",
    "pechers": "Prunus persica", "figuiers": "Ficus carica", "noisetiers": "Corylus avellana",
    "vignes_resistantes": "Vitis vinifera", "nefliers": "Mespilus germanica",
}
LOT = re.compile(r"(?i)^(duo|trio|pack|lot|collection)\b")
DEBUT = re.compile(r"(?i)^(cassissier|groseillier à maquereau(?: sans épines)?|groseillier|framboisier|pommier|prunier|"
                   r"pêcher|figuier|noisetier|vigne|néflier)\s+")


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _prix(prices, cle):
    try:
        return int(prices[cle]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieredelarz", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        self.catalogue, page = [], 1
        while True:
            lot_api = self.http.get(API % page).json()
            for p in lot_api:
                pr = p.get("prices") or {}
                self.catalogue.append({
                    "url": p.get("permalink", ""), "titre": _texte(p.get("name")),
                    "rubriques": [c.get("slug", "") for c in p.get("categories") or []],
                    "prix": _prix(pr, "price"), "barre": _prix(pr, "regular_price"),
                    "devise": pr.get("currency_code") or "EUR",
                    "stock": bool(p.get("is_in_stock")) and bool(p.get("is_purchasable", True)),
                    "statut": _texte((p.get("stock_availability") or {}).get("text")),
                })
            if len(lot_api) < 100:
                break
            page += 1
        log.info("Pépinière de l'Arz : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        latins = {M.norm(n) for n in M.noms_latins(plante)}
        res = []
        for p in self._catalogue():
            if "nos-boutures" in p["rubriques"]:
                continue
            if any(M.norm(RUBRIQUES.get(r, "")) in latins for r in p["rubriques"] if r in RUBRIQUES):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        try:
            cands = self.candidats(plante)
        except InterditParRobots:
            return [], [(API % 1, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for p in cands:
            titre, url = p["titre"], p["url"]
            if LOT.search(titre) or M.est_melange(titre):
                anomalies.append((url, f"Lot ou collection (« {titre} ») : aucun prix relevé"))
                continue
            if not p["prix"]:
                anomalies.append((url, "Prix absent"))
                continue
            reste = DEBUT.sub("", titre).strip(" '‘’")
            variete, connue = M.variete_fiches(plante, titre), True
            if not variete:
                variete, connue = reste, False
            notes = ["Nom latin absent du site ; rapproché par la rubrique « " + p["rubriques"][0] + " »"]
            if variete and not connue:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
            if p["barre"] and p["barre"] > p["prix"] + 0.005:
                notes.append(f"Promotion (prix barré {prix_fr(p['barre'])} €)")
            if not p["stock"] and p["statut"]:
                notes.append(f"Site : « {p['statut']} »")
            nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
            offres.append(Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(p["prix"]),
                                p["devise"], "Racines nues", "En stock" if p["stock"] else "Rupture", "", aujourdhui,
                                "", "À vérifier", " ; ".join(notes), nom_latin, ""))
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies
