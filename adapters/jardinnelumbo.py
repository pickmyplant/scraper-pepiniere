"""Adaptateur Le Jardin Nelumbo (https://www.le-jardin-nelumbo.com, WooCommerce), spécialiste lotus, nymphéas
et plantes de bassin.

Méthode : l'API publique Store de WooCommerce (/wp-json/wc/store/v1/products, autorisée par robots.txt) donne
tout le catalogue (~375 produits, 4 pages de 100) : nom, lien, prix en centimes, prix barré, stock, catégories.
Aucune fiche HTML n'est ouverte. Tous les produits sont « simples » (pas de déclinaisons).

Particularités :
- les cultivars sont souvent écrits avec le genre seul (« Nelumbo ‘Wedding Dress’ », « Nymphaea ‘Sunny Pink’ ») :
  ils sont gardés si la variété est dans l'onglet Fiches (genre + variété) ; les nymphéas des rubriques
  « nymphéas rustiques » sont rattachés à la plante « Nymphaea Hybrides rustiques » (RUBRIQUES_HYBRIDES) ;
  les autres cultivars au genre seul (lotus surtout) ne sont pas rattachés à une espèce ;
- format : les lotus sont vendus en rhizome (rubriques « …-vente-en-rhizome-mars-avril »), Victoria « en
  conteneur » (titre) ; sinon le contenant n'est pas indiqué ;
- « (10 brins) », « (5 graines …) » du titre : lot ; graines et engrais écartés.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Le Jardin Nelumbo"
PREFIXE = "NEL"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.le-jardin-nelumbo.com"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
RUBRIQUES_EXCLUES = {"engrais", "livre", "graines-lotus"}
# Cultivars au genre seul rangés dans une plante « hybrides » de la BDD d'après la rubrique du site
# (genre, espèce de la BDD) -> début du slug de rubrique
RUBRIQUES_HYBRIDES = {("nymphaea", "hybrides rustiques"): "nympheas-rustiques"}


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix(prices, cle):
    try:
        return int(prices[cle]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("jardinnelumbo", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        self.catalogue, page = [], 1
        while True:
            lot_api = self.http.get(API % page).json()
            if not lot_api:
                break
            for p in lot_api:
                rubriques = [c.get("slug", "") for c in p.get("categories") or []]
                if set(rubriques) & RUBRIQUES_EXCLUES:
                    continue
                pr = p.get("prices") or {}
                self.catalogue.append({
                    "url": p.get("permalink", ""),
                    "titre": _texte(p.get("name")),
                    "rubriques": rubriques,
                    "prix": _prix(pr, "price"),
                    "barre": _prix(pr, "regular_price"),
                    "devise": pr.get("currency_code") or "EUR",
                    "stock": bool(p.get("is_in_stock")),
                    "achetable": bool(p.get("is_purchasable", True)),
                    "statut": _texte((p.get("stock_availability") or {}).get("text")),
                })
            if len(lot_api) < 100:
                break
            page += 1
        log.info("Le Jardin Nelumbo : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    def _hybride(self, plante, p):
        """Cultivar au genre seul dans une rubrique d'hybrides de la BDD (nymphéas rustiques)."""
        rub = RUBRIQUES_HYBRIDES.get((plante.genre.lower(), plante.espece.lower()))
        return bool(rub) and any(r.startswith(rub) for r in p["rubriques"]) \
            and M.contient(M.norm(p["titre"]), plante.genre)

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            mode = M.est_candidat(plante, p["titre"], p["url"].rstrip("/"))
            if not mode and self._hybride(plante, p):
                mode = "rubrique"
            if mode:
                res.append((p, mode))
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        try:
            cands = self.candidats(plante)
        except InterditParRobots:
            return [], [(API % 1, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for p, mode in cands:
            o, a = self._analyser(plante, p, mode, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    @staticmethod
    def _format(p):
        c = contenant(p["titre"])
        if c:
            return c
        for r in p["rubriques"]:
            c = contenant(r.replace("-", " "))
            if c:
                return c
        return ""

    def _analyser(self, plante, p, mode, aujourdhui):
        url, titre = p["url"], p["titre"]
        notes = []
        if mode == "rubrique":
            notes.append(f"Espèce non écrite (« {titre} ») : nymphéa de la rubrique rustique du site")
        elif M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif mode == "genre+variete":
            notes.append(f"Espèce non écrite (« {titre} ») : rapproché par la variété de l'onglet Fiches")
        else:
            approche = M.latin_approche(plante, [titre])
            if not approche:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
            notes.append(f"Nom latin écrit « {approche} » sur la fiche")
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce du genre sur « {titre} » : aucun prix relevé")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        if not p["prix"]:
            return [], [(url, "Prix absent")]

        variete, connue = M.variete_du_titre(plante, titre)
        variete = re.sub(r"\s*\(.*$", "", variete).strip(" '‘’‛") if variete else ""
        if variete and not connue:
            v2 = M.variete_fiches(plante, variete)
            if v2:
                variete = v2
            else:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        cont = self._format(p)
        if not cont:
            notes.append("Contenant non précisé")
        m = re.search(r"\((\d+)\s*(brins|plants|pieds)\)", titre)
        nb = m.group(1) if m else lot(titre)
        if nb:
            notes.append(f"lot de {nb}")
        if p["barre"] and p["barre"] > p["prix"] + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(p['barre'])} €)")
        dispo = p["stock"] and p["achetable"]
        if not dispo and p["statut"]:
            notes.append(f"Site : « {p['statut']} »")
        livr = re.search(r"(?i)livraison à partir de \w+", titre)
        if livr:
            notes.append(livr.group(0)[:1].upper() + livr.group(0)[1:])
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(p["prix"]),
                      p["devise"], cont, "En stock" if dispo else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")], []
