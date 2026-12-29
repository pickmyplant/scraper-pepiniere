"""Adaptateur Jardin écologique (https://www.jardin-ecologique.fr, WooCommerce), pépinière du Gard
(plantes méditerranéennes, figuiers, agrumes, fruitiers, plantes de jardin sec).

Étude du 20/12/2026 : robots.txt n'interdit que l'administration, les journaux WooCommerce et ?add-to-cart= ;
l'API Store publique (/wp-json/wc/store/v1/products, 100 fiches par page, ~1750 fiches) donne tout le catalogue en
18 requêtes : titre « Nom commun Variété, Genre espèce … », prix TTC en centimes, stock, attribut « Pot »
(1.3 Litre, 3 litres, godet de 9 cm, en racines nues). Tous les produits sont « simples » (pas de déclinaisons) :
une fiche = un prix = un contenant. Aucune page HTML n'est ouverte. Index mis en cache 1 jour.
Fiches hors stock conservées (offre « Rupture »). Pas de frais de port par produit : voir l'onglet Livraison.
"""
import datetime as dt
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Jardin écologique"
MISE_EN_SERVICE = "auto"
PREFIXE = "JEC"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.jardin-ecologique.fr"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
DUREE_CACHE_JOURS = 1
CACHE = os.path.join("data", "index_jec_catalogue.json")
RUBRIQUES_EXCLUES = {"accessoires", "carte-cadeau"}


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix(prices, cle):
    try:
        return int(prices[cle]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


def _pot(p):
    for a in p.get("attributes") or []:
        if _texte(a.get("name")).lower() == "pot":
            return " ; ".join(_texte(t.get("name")) for t in a.get("terms") or [])
    return ""


def _contenant(pot):
    """« 1.3 Litre » -> « 1,3 L » ; « godet de 9 cm » ; « en racines nues » -> « Racines nues »."""
    pot = (pot or "").strip()
    if not pot:
        return ""
    if re.search(r"racines? nues?", pot, re.I) and not re.search(r"\d", pot):
        return "Racines nues"
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:l\b|litres?)", pot, re.I)
    if m:
        return "Pot " + m.group(1).replace(".", ",") + " L"
    return contenant(pot) or pot


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("jardinecologique", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        if os.path.exists(CACHE) and (dt.datetime.now().timestamp() - os.path.getmtime(CACHE)) < DUREE_CACHE_JOURS * 86400:
            with open(CACHE, encoding="utf-8") as fh:
                self.catalogue = json.load(fh)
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
                    "pot": _pot(p),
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
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as fh:
            json.dump(self.catalogue, fh, ensure_ascii=False)
        log.info("Jardin écologique : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    # Mots de description entre le nom de la plante et celui de la variété (26/12/2026) : « Caroubier femelle Duraio »,
    # « Grenadier à fruits Shami », « Cornus mas à gros fruit sucré Szafer », « Orange ultra douce Gosset »
    DESCRIPTION = re.compile(
        r"^(?:(?:femelle|m[âa]le|autofertile|pollinisateur|productif|pr[ée]coce|r[ée]sistant|rustique|sucr[ée]e?|douce?|ultra|fonc[ée]|"
        r"rond|jaune|noir|blanche?|japonaise?|marocain|(?:à|a) (?:gros )?fruits?)\b[\s,]*)+", re.I)
    FRUITS = re.compile(r"^(?:p[êe]che|nectarine|prune|guigne|c[ée]risier|cerise|orange|oranger|pomelo)\b\s*", re.I)
    # Majuscule sans nom de variété, dans les titres de ce site
    PAS_VARIETE = {"droit", "graine", "pt", "fa5", "pca", "iran", "kumquat", "citron", "buddleia", "blanc", "blanche", "rouge", "rose"}

    @classmethod
    def _nom_lie(cls, reste):
        """Nom en majuscules, mots de liaison compris (« Belle de Mai »), coupé avant « / FA5 »."""
        reste = re.split(r"\s*/", reste)[0]
        m = re.match(r"(?:[A-ZÀ-Ý][^\s,]*\s+(?:de|du|des|la|et)\s+)+[A-ZÀ-Ý][^\s,]*", reste)
        return m.group(0) if m else cls._capitalisees(reste)

    @classmethod
    def _apres_description(cls, reste):
        """Variété écrite après des mots de description ; vide si rien ne précède (cas déjà traité) ou si le nom n'en est pas un."""
        reste = (reste or "").strip(" '\"‘’«»-–")
        m = cls.DESCRIPTION.match(reste)
        r = cls._nom_lie(reste[m.end():]) if m else ""
        return r if len(r) > 2 and M.norm(r) not in cls.PAS_VARIETE else ""

    @staticmethod
    def _capitalisees(reste):
        """Début en majuscules d'un reste de titre (« Anna », « Super Blue », « Merrist Wood Cream ») ;
        « 3 ans », « précoce », « à fruits sucrés » ne sont pas des variétés."""
        mots = []
        for t in re.split(r"\s+", (reste or "").strip(" '\"‘’«»-–")):
            t = t.strip("'\"‘’«»,.")
            if not t or not (t[0].isupper() or t[0].isdigit() and mots) or re.fullmatch(r"(?i)x|\d+\s*ans?|ans?", t):
                break
            mots.append(t)
        return " ".join(mots)

    def _variete(self, plante, titre):
        """(variété, connue). Titres « Genre espèce Variété, Nom commun … » ou « Nom commun Variété, Genre espèce … »."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        c = M.cultivar_cite(titre)
        if c:
            return c, False
        # Guillemets français (26/12/2026) : « Mollar rouge », « Slunicko » ; un nom lu sans eux l'emporte s'il en diffère
        m = re.search(r"«\s*([^«»]{3,40}?)\s*»", titre)
        cite = m.group(1) if m and m.group(1)[0].isupper() and M.norm(m.group(1)) not in self.PAS_VARIETE else ""
        nom = self._sans_guillemets(plante, titre)
        if cite and (not nom or self.FRUITS.fullmatch(nom.lower()) or M.contient(M.norm(cite), nom)):
            nom = cite
        return nom, not nom

    def _sans_guillemets(self, plante, titre):
        """Variété écrite sans guillemets, d'après la place du mot dans le titre ; vide si rien n'est sûr."""
        segments = [x.strip() for x in titre.split(",") if x.strip()]
        for seg in segments:  # partie latine : le reste après « Genre espèce » (épithète parfois mal écrite)
            if M.contient(M.norm(seg), plante.genre):
                toks = (M._apres(seg, plante.genre) or "").split()
                if toks and M._distance(M.norm(toks[0]), M.norm(plante.espece)) <= 2:
                    toks = toks[1:]
                reste = " ".join(toks)
                for n in sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                    reste = re.sub(r"(?i)^" + re.escape(n) + r"\b\s*", "", reste)
                r = self._capitalisees(reste)
                if r:
                    return r
        for seg in segments:  # sinon : le reste après le nom commun (« Figuier Israel », « Grenadier Wonderful »)
            for n in sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                r = self._capitalisees(M._apres(seg, n) or "")
                if r:
                    return r
        for i, seg in enumerate(segments):   # la variété après des mots de description
            for n in M.noms_latins(plante) + sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                r = self._apres_description(M._apres(seg, n))
                if r:
                    return r
            fruit = self.FRUITS.match(seg) if i else None   # « Prunus persica, Pêche blanche Icepeach »
            if fruit:
                r = self._apres_description(seg[fruit.end():]) or self._nom_lie(seg[fruit.end():])
                if len(r) > 2 and M.norm(r) not in self.PAS_VARIETE:
                    return r
        return ""

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            mode = M.est_candidat(plante, p["titre"], p["url"].rstrip("/"))
            if mode:
                res.append((p, mode))
        return res[: config.MAX_FICHES_PAR_PLANTE]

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
        notes = []
        if M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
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
        variete, connue = self._variete(plante, titre)
        variete = re.sub(r"\s*\(.*$", "", variete).strip(" '‘’‛«»\"-–") if variete else ""
        if variete and not connue:
            v2 = M.variete_fiches(plante, variete)
            if v2:
                variete = v2
            else:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        cont = _contenant(p["pot"]) or contenant(titre)
        if not cont:
            notes.append("Contenant non précisé")
        nb = lot(titre)
        if nb:
            notes.append(f"lot de {nb}")
        if p["barre"] and p["barre"] > p["prix"] + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(p['barre'])} €)")
        dispo = p["stock"] and p["achetable"]
        if not dispo and p["statut"]:
            notes.append(f"Site : « {p['statut']} »")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(p["prix"]),
                      p["devise"], cont, "En stock" if dispo else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")], []
