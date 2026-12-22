"""Adaptateur Promesse de Fleurs (https://www.promessedefleurs.com).

Méthode : sitemap public (titres « Nom – Nom latin ») pour trouver les fiches, puis
JSON-LD schema.org (ProductGroup / hasVariant / offers) de chaque fiche. La recherche
du site est interdite par robots.txt et n'est donc pas utilisée.

Collections, duos et trios (page « page-product-bundle », 22/12/2026) : le JSON-LD donne le prix de chaque plante vendue
seule, pas celui de la collection. Décision du propriétaire (22/12/2026) : tout groupe de plantes ou de variétés
différentes est écarté du comparateur. Seul un lot de plantes identiques est gardé, au prix du lot (« optionConfig » ;
absent = lot non commandable). Mélanges de couleurs ou de variétés d'une même plante écartés aussi.
"""
import datetime as dt
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import (Offre, TYPE_GRAINES, contenant, forme, hauteur, lot, prix_fr, repartis,
                             taille_contenant, noter_references, quantite_de, type_produit_de)
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Promesse de Fleurs"
PREFIXE = "PDF"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.promessedefleurs.com"
SITEMAP = BASE + "/media/sitemap/fr/sitemap.xml"
EXCLUS = ("/conseil-plantes-jardin/",)
FICHES_VALIDEES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "fiches_validees.csv")


def _fiches_validees():
    """(ID, URL) des fiches sans le nom latin acceptées par l'utilisatrice (data/fiches_validees.csv)."""
    import csv
    try:
        with open(FICHES_VALIDEES, newline="", encoding="utf-8") as f:
            return {(r["ID"].strip(), r["URL"].strip().rstrip("/")) for r in csv.DictReader(f)}
    except FileNotFoundError:
        return set()


def contenant_pdf(desc):
    """« Racines nues en motte » (racines nues mises en motte, plus cher) n'est pas « Racines nues » : les deux sont
    vendus sur la même fiche de rosier."""
    if re.search(r"racines?\s+nues?\s+en\s+motte", desc or "", re.I):
        return "Racines nues en motte"
    return contenant(desc)


def tronc(desc):
    """« Racines nues, Tige, Tige 6/8 » -> « 6/8 » : circonférence du tronc en cm d'un arbre sur tige, sinon vide."""
    m = re.search(r"\btige\s+(\d{1,2}\s*/\s*\d{1,2})(?!\s*(?:/|\d|cm|m\b|l\b))", desc or "", re.I)
    return m.group(1).replace(" ", "") if m else ""


def est_collection(page):
    """Page d'une collection (produit « bundle » de Magento) : plusieurs plantes vendues ensemble, à un seul prix."""
    m = re.search(r"<body[^>]*>", page)
    return bool(m and "page-product-bundle" in m.group(0))


def lire_collection(page):
    """(prix de la collection, [(quantité, nom de la plante)]), ou None si la collection n'est pas commandable."""
    m = re.search(r"optionConfig:\s*(?={)", page)
    if not m:
        return None
    try:
        d = json.JSONDecoder().raw_decode(page, m.end())[0]
        choisies = d.get("selected") or {}
        plantes = [(int(float(s["qty"])), " ".join(html.unescape(s["name"]).split()))
                   for i, o in d["options"].items() for k, s in o["selections"].items()
                   if k in [str(x) for x in choisies.get(i, [])]]
        prix = float(d["prices"]["finalPrice"]["amount"])
    except (ValueError, KeyError, TypeError, AttributeError):
        return None
    return (prix, plantes) if prix > 0 and plantes else None


# Mélange de couleurs ou de variétés d'une même plante, écarté comme les groupes (décision du propriétaire, 22/12/2026) ;
# cherché dans le titre seulement (l'adresse garde parfois l'ancien nom), jamais pour un terreau.
_MELANGE = re.compile(r"\bm[ée]lang(?:es?|ée?s?)\b(?!\s+(?:de\s+)?terreau)|\bmix(?:ed|ture)?\b|\bvariée?s?\b|\bassorti(?:e?s)?\b", re.I)
_NOM_DE_VARIETE = re.compile(r"\bTibetan Mix\b", re.I)   # clématite vendue en pot sous ce nom : gardée, dans le doute
_GROUPE = re.compile(r"^\s*(?:collections?|duo|trio|quatuor|assortiments?)\b|\btrio\b", re.I)


def groupe_de_varietes(nom, plantes=None):
    """Groupe de plantes ou de variétés différentes : d'après la liste des plantes de la collection si elle est connue,
    sinon d'après le titre (« Collection de 3… », « Duo… », « … Trio »), ou mélange (« en mélange », « Mix », « Mixed »)."""
    if _MELANGE.search(_NOM_DE_VARIETE.sub("", nom)):
        return True
    if plantes:
        return len({M.norm(n) for _, n in plantes}) > 1
    return bool(_GROUPE.search(nom)) and not re.match(r"\s*graines?\b", nom, re.I)


class Adaptateur:
    def __init__(self):
        self.http = ClientPoli(BASE, *config.DELAIS_PAR_SITE.get("promessedefleurs", (None, None)))   # 6 à 9 s
        self.entrees = None

    # ---------- sitemap ----------
    def _sitemap(self):
        if self.entrees is not None:
            return self.entrees
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        cache = os.path.join(config.DOSSIER_CACHE, f"sitemap_pdf_{dt.date.today():%Y-%m-%d}.json")
        if os.path.exists(cache):
            with open(cache, encoding="utf-8") as f:
                self.entrees = json.load(f)
            log.info("Sitemap lu depuis le cache %s (%d URL)", cache, len(self.entrees))
            return self.entrees
        index = self.http.get(SITEMAP).text
        entrees = []
        for loc in re.findall(r"<loc>([^<]+)</loc>", index):
            xml = self.http.get(html.unescape(loc)).text
            for bloc in re.findall(r"<url>(.*?)</url>", xml, re.S):
                u = re.search(r"<loc>([^<]+)</loc>", bloc)
                t = re.search(r"<image:title>([^<]*)</image:title>", bloc)
                if u and u.group(1).endswith(".html") and not any(x in u.group(1) for x in EXCLUS):
                    entrees.append([html.unescape(u.group(1)), html.unescape(t.group(1)).strip() if t else ""])
        with open(cache, "w", encoding="utf-8") as f:
            json.dump(entrees, f, ensure_ascii=False)
        log.info("Sitemap : %d URL produit/catégorie", len(entrees))
        self.entrees = entrees
        return entrees

    def candidats(self, plante):
        vus, res = set(), []
        for url, titre in self._sitemap():
            mode = M.est_candidat(plante, titre, url)
            if mode and url not in vus:
                vus.add(url)
                res.append((url, titre, mode))
        if not res:  # repli : nom commun et autres noms
            for url, titre in self._sitemap():
                if titre and M.candidat_nom_commun(plante, titre) and url not in vus:
                    vus.add(url)
                    res.append((url, titre, "nom commun"))
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche produit ----------
    @staticmethod
    def _jsonld_produit(page):
        for bloc in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
            try:
                d = json.loads(bloc)
            except ValueError:
                continue
            for n in d.get("@graph", [d]) if isinstance(d, dict) else d:
                if isinstance(n, dict) and n.get("@type") in ("ProductGroup", "Product"):
                    return n
        return None

    def releve(self, plante, aujourdhui):
        """Renvoie (offres, anomalies)."""
        offres, anomalies = [], []
        cands = self.candidats(plante)
        log.info("%s %s : %d fiche(s) candidate(s)", plante.id, plante.nom_latin, len(cands))
        for url, titre_sm, mode in cands:
            try:
                page = self.http.get(url).text
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:  # réseau, HTTP 404…  (Bloque remonte via run.py)
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, page, mode, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        elif config.MAX_LIGNES_PAR_PLANTE:
            offres, coupe = repartis(offres, config.MAX_LIGNES_PAR_PLANTE)
            if coupe:
                offres[-1].notes = "; ".join(x for x in [offres[-1].notes, "autres formats disponibles"] if x)
        return offres, anomalies

    def _analyser(self, plante, url, page, mode, aujourdhui):
        p = self._jsonld_produit(page)
        if not p:
            return [], [(url, "Pas de données produit (JSON-LD) : page catégorie ou article")]
        nom = html.unescape(p.get("name", "")).strip()
        h1 = " ".join(re.sub(r"<[^>]+>", " ", x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S))
        props = [f"{x.get('name')} {x.get('value')}" for x in p.get("additionalProperty", []) if isinstance(x, dict)]
        textes = [nom, h1, p.get("description", "")] + props
        notes_prod = []

        var_fiches = M.variete_fiches(plante, nom)
        if not M.latin_sur_fiche(plante, textes, url=url, titre=nom):
            if M.contient(M.norm(" ".join(textes)), plante.genre) and var_fiches:
                notes_prod.append(f"Espèce absente de la fiche (genre {plante.genre} seul) ; "
                                  f"rapproché par la variété {var_fiches} de l'onglet Fiches")
            elif (plante.id, url.rstrip("/")) in _fiches_validees():
                notes_prod.append(f"Nom latin absent de la fiche « {nom} » ; fiche validée par l'utilisatrice "
                                  "(data/fiches_validees.csv)")
            else:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {nom} » : aucun prix relevé")]

        if M.est_melange(nom):
            notes_prod.append(f"Lot/mélange de la même espèce (« {nom} »)")
            variete, connue = "Mélange", False
        else:
            variete, connue = M.variete_du_titre(plante, nom)
        if variete and not connue:
            notes_prod.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete and variete != "Mélange" else plante.nom_latin
        variete_col = variete or "Espèce type"

        variantes = p.get("hasVariant") or [p]
        bundle = est_collection(page)
        if groupe_de_varietes(nom, (lire_collection(page) or (0, None))[1] if bundle else None):
            return [], [(url, f"Groupe de plantes ou de variétés différentes « {nom} » : aucun prix relevé")]
        if bundle:
            return self._collection(plante, url, page, nom, variantes, notes_prod, variete_col, nom_latin, aujourdhui)
        lignes = []
        for v in variantes:
            desc = html.unescape(v.get("disambiguatingDescription") or "")
            if not desc and v is not p:
                desc = html.unescape(v.get("name", "")).replace(nom, "").strip(" -")
            offres_v = v.get("offers") or []
            offres_v = offres_v if isinstance(offres_v, list) else [offres_v]
            for of in offres_v:
                dispo = "En stock" if str(of.get("availability", "")).endswith("InStock") else "Rupture"
                notes = list(notes_prod)
                cont = contenant_pdf(desc) or ("Sachet de graines" if "graine" in M.norm(nom) else "")
                h, f = hauteur(desc), forme(desc)
                if h and f:
                    notes.append(f"Forme : {f}")
                if tronc(desc):
                    notes.append(f"Circonférence du tronc : {tronc(desc)} cm")
                n_lot = lot(desc) or lot(nom)
                if n_lot:
                    notes.append(f"lot de {n_lot}")
                prix = of.get("price")
                barres, degressifs = [], []
                for ps in of.get("priceSpecification", []) or []:
                    t = str(ps.get("priceType", ""))
                    q = (ps.get("eligibleQuantity") or {}).get("value")
                    if t.endswith("StrikethroughPrice") or (t.endswith("ListPrice") and prix is not None
                                                             and float(ps.get("price", 0)) > float(prix)):
                        barres.append(prix_fr(ps.get("price")))
                    elif q and float(q) > 1:
                        degressifs.append(f"{prix_fr(ps.get('price'))} € l'unité dès {int(float(q))}")
                if barres:
                    notes.append(f"Prix barré avant promotion : {barres[0]}")
                if degressifs:
                    notes.append("Prix dégressifs : " + ", ".join(degressifs))
                if not cont:
                    notes.append(f"Format non reconnu : « {desc} »")
                o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix), "EUR", cont,
                          dispo, "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin,
                          h or f or "")
                o.tri = taille_contenant(cont) * 1000 + float(prix or 0)
                if type_produit_de(cont) == TYPE_GRAINES:  # nombre de graines ou poids, s'il est écrit sur la variante
                    o.quantite = quantite_de(TYPE_GRAINES, desc, nom)
                o.sku = str(of.get("sku") or v.get("sku") or "").strip()
                lignes.append(o)
        noter_references(lignes)  # variantes que rien ne distingue : la référence (SKU)

        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            n = " ; ".join(notes_prod + ["Aucun format en stock"])
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", n, nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []

    @staticmethod
    def _collection(plante, url, page, nom, variantes, notes, variete, nom_latin, aujourdhui):
        """Lot de plantes identiques : une seule ligne au prix du lot, notée « lot de N » : core/lots.py en tire le prix d'une plante."""
        def offre(prix, cont, dispo, n):
            return Offre(plante.id, plante.nom_commun, variete, NOM, url, prix, "EUR", cont, dispo, "", aujourdhui, "",
                         "À vérifier", " ; ".join(n), nom_latin, "")
        lu = lire_collection(page)
        if not lu:
            return [offre("", "", "Rupture", notes + ["Aucun format en stock"])], []
        prix, plantes = lu
        en_stock = all(str(o.get("availability", "")).endswith("InStock") for v in variantes
                       for o in (v["offers"] if isinstance(v.get("offers"), list) else [v.get("offers") or {}]))
        if not en_stock:
            return [offre("", "", "Rupture", notes + ["Aucun format en stock"])], []
        formats = list(dict.fromkeys(contenant_pdf(n) for _, n in plantes))
        n = sum(q for q, _ in plantes)
        return [offre(prix_fr(prix), formats[0] if len(formats) == 1 else "", "En stock",
                      notes + ([f"lot de {n}"] if n > 1 else []))], []
