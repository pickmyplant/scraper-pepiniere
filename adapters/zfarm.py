"""Adaptateur ZFarm (https://zfarm.fr, WooCommerce), pépinière biologique de la Marne (Romain, 51) : fruitiers,
petits fruits, vignes et kiwaïs, arbres champêtres « Végétal Local Nord Est ».

Méthode : l'API publique Store de WooCommerce (/wp-json/wc/store/v1/products, robots.txt ne l'interdit pas) donne
les ~200 produits (3 pages) et leurs déclinaisons (type=variation, 2 pages) : titre, lien, stock, rubriques,
description. Pour chaque produit retenu, la fiche HTML est ouverte et SON prix fait foi.

Particularités (vérifiées par paniers de visiteur le 20/12/2026) :
- les prix de l'API sont faux pour les arbres champêtres (Chêne sessile 6,50 € dans l'API, 7,50 € sur la fiche et au
  panier) : un plug-in de tarif dégressif fixe le prix selon la quantité commandée. Le prix relevé est celui de
  la fiche (« 7,50 € TTC à l'unité »), le barème dégressif (« Prix TTC par plant de la même référence : 1 à 9 à
  7,50 € · 10 à 24 à 6,50 € · … ») va dans Notes. Les déclinaisons « Quantité » (à l'unité, lot de 25, lot de 50)
  ne sont que des raccourcis de quantité : une seule offre, au prix unitaire ;
- vraies déclinaisons (taille du plant du Citronnier épineux) : une offre par taille, prix de la déclinaison ;
- format : ligne « Conditionnement : … » de la description (« En pot de 2 L, plant de 40/60 cm », « En racines
  nues », « en motte 30/40cm ») ; hauteur lue sur la même ligne ;
- titre souvent sans nom latin (« Pêcher ‘Reliance’ ») : rapproché par le nom commun ou par le latin cité au
  début de la description ;
- rubrique « en-rupture » : la case de stock de l'API fait foi ; produits de la ferme (eau de bouleau) écartés.
Livraison : voir l'onglet Livraison (Colissimo avec signature depuis Romain, France seulement) ; aucun port par offre.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "ZFarm"
MISE_EN_SERVICE = "rodage"
PREFIXE = "ZFA"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://zfarm.fr"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
API_DECL = BASE + "/wp-json/wc/store/v1/products?type=variation&per_page=100&page=%d"
RUBRIQUES_EXCLUES = {"produits-de-la-ferme"}
_MONTANT = re.compile(r"(\d[\d\s\xa0]*(?:[.,]\d{1,2})?)\s*(?:€|&euro;|\xa0€)")


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix_api(prices):
    try:
        return int(prices["price"]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


def _nombre(s):
    try:
        return float(re.sub(r"[\s\xa0]", "", s).replace(",", "."))
    except ValueError:
        return None


def prix_fiche(page):
    """Prix affiché sous le titre (<p class="price">) : prix promotionnel s'il y en a un ; (prix, prix barré)."""
    m = re.search(r'<p class="price">(.*?)</p>', page, re.S)
    if not m:
        return None, None
    bloc = m.group(1)
    ins = re.search(r"<ins[^>]*>(.*?)</ins>", bloc, re.S)
    dele = re.search(r"<del[^>]*>(.*?)</del>", bloc, re.S)
    src = ins.group(1) if ins else bloc
    montants = [_nombre(a) for a in re.findall(r"<bdi>\s*([\d\s\xa0.,]+)", html.unescape(src))]
    montants = [a for a in montants if a]
    if not montants:
        return None, None
    barre = None
    if dele:
        b = [_nombre(a) for a in re.findall(r"<bdi>\s*([\d\s\xa0.,]+)", html.unescape(dele.group(1)))]
        barre = b[0] if b and b[0] else None
    return montants[0], barre


def bareme(page):
    """« 1 à 9 à 7,50 € · 10 à 24 à 6,50 € · dès 100 à 3,20 € » (tarif dégressif au panier), sinon ''."""
    t = _texte(page)
    m = re.search(r"Prix TTC par plant de la même référence\s*:\s*(.*?)\.\s", t + " ")
    return m.group(1).strip() if m else ""


def conditionnement(description):
    m = re.search(r"Conditionnement\s*:?\s*(.{0,140})", _texte(description))
    return m.group(1).strip() if m else ""


def hauteur_de(texte):
    t = (texte or "").lower().replace("–", "-")
    m = re.search(r"(\d{2,3})\s*(?:/|à|-)\s*(\d{2,3})\s*\+?\s*(?:cm|m\b)", t)
    if m:
        return f"{m.group(1)}-{m.group(2)} cm"
    m = re.search(r"(\d{2,3})\s*cm\s*\+?", t)
    return f"{m.group(1)} cm" if m else ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("zfarm", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    # ---------- catalogue ----------
    def _pages(self, modele):
        res, page = [], 1
        while True:
            lot_api = self.http.get(modele % page).json()
            if not lot_api:
                break
            res += lot_api
            if len(lot_api) < 100:
                break
            page += 1
        return res

    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        decl = {}
        for v in self._pages(API_DECL):
            decl.setdefault(v.get("parent"), []).append(v)
        self.catalogue = []
        for p in self._pages(API):
            rubriques = [c.get("slug", "") for c in p.get("categories") or []]
            if set(rubriques) & RUBRIQUES_EXCLUES:
                continue
            vraies = []
            if p.get("type") == "variable" and not any(a.get("name") == "Quantité" for a in p.get("attributes") or []):
                for v in decl.get(p["id"], []):
                    vraies.append({"nom": _texte(v.get("variation")).split(":", 1)[-1].strip(),
                                   "prix": _prix_api(v.get("prices") or {}), "stock": bool(v.get("is_in_stock"))})
            self.catalogue.append({
                "url": p.get("permalink", ""),
                "titre": _texte(p.get("name")),
                "court": _texte(p.get("short_description"))[:400],
                "conditionnement": conditionnement(p.get("description")),
                "declinaisons": vraies,
                "quantite": any(a.get("name") == "Quantité" for a in p.get("attributes") or []),
                "stock": bool(p.get("is_in_stock")),
                "achetable": bool(p.get("is_purchasable", True)),
                "prix_api": _prix_api(p.get("prices") or {}),
                "devise": (p.get("prices") or {}).get("currency_code") or "EUR",
            })
        log.info("ZFarm : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            mode = M.est_candidat(plante, p["titre"], p["url"].rstrip("/"))
            if not mode and M.latin_sur_fiche(plante, [p["court"][:200]], url=p["url"], titre=p["titre"]):
                mode = "description"
            if not mode and not re.search(r"[A-Z][a-z]+ [a-z]{4,}", p["titre"].split("–")[-1]) \
                    and M.candidat_nom_commun(plante, p["titre"]):
                mode = "nom commun"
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

    def _analyser(self, plante, p, mode, aujourdhui):
        url, titre = p["url"], p["titre"]
        textes = [titre, p["court"][:200]]
        notes = []
        if M.latin_sur_fiche(plante, textes, url=url, titre=titre):
            pass
        elif mode == "nom commun":
            notes.append(f"Nom latin non écrit (« {titre} ») : rapproché par le nom commun")
        elif mode == "genre+variete":
            notes.append(f"Espèce non écrite (« {titre} ») : rapproché par la variété de l'onglet Fiches")
        else:
            return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce du genre sur « {titre} » : aucun prix relevé")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]

        # fiche : prix qui fait foi
        page = self.http.get(url).text
        prix, barre = prix_fiche(page)
        if prix is None:
            prix = p["prix_api"]
        if not prix and not p["declinaisons"]:
            return [], [(url, "Prix absent")]
        b = bareme(page)
        if b:
            notes.append(f"Tarif dégressif au panier, prix TTC par plant : {b}")
        if not p["quantite"] and p["prix_api"] and prix and abs(p["prix_api"] - prix) > 0.005 and not p["declinaisons"]:
            notes.append(f"Prix de la fiche (l'API indique {prix_fr(p['prix_api'])} €)")
        if barre and barre > prix + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")

        variete, connue = M.variete_du_titre(plante, titre)
        variete = re.sub(r"\s*\(.*$", "", variete or "").strip(" '‘’‛-–®")
        variete = re.sub(r"(?i)\s+bio$|^bio$", "", variete).strip()
        if M.norm(variete) in {M.norm(plante.espece), M.norm(plante.genre)}:
            variete, connue = "", True  # « Poncirus trifoliata » : l'espèce, pas une variété
        if variete and not connue:
            v2 = M.variete_fiches(plante, variete)
            if v2:
                variete = v2
            else:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        cond = p["conditionnement"]
        cont = contenant(cond) or ""
        if not cont:
            notes.append("Contenant non précisé")
        haut_base = hauteur_de(cond)
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        lignes = p["declinaisons"] or [{"nom": "", "prix": prix, "stock": True}]
        offres = []
        for d in lignes:
            dispo = p["stock"] and p["achetable"] and d["stock"]
            if not d["prix"]:
                continue
            n = list(notes)
            haut = hauteur_de(d["nom"]) or haut_base
            if d["nom"] and not hauteur_de(d["nom"]):
                n.append(f"Choix : {d['nom']}")
            offres.append(Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(d["prix"]),
                                p["devise"], cont, "En stock" if dispo else "Rupture", "", aujourdhui, "",
                                "À vérifier", " ; ".join(n), nom_latin, haut))
        return offres, []
