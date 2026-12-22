"""Adaptateur La Green Touch (https://lagreentouch.fr, Shopify).

Méthode : l'index du catalogue vient de /products.json (pages de 250 produits, autorisé par
robots.txt ; la recherche /search est interdite), mis en cache 7 jours dans cache/. Il donne titre,
description, formats (variantes), prix, prix barré et disponibilité (le site n'affiche pas de champ « nom latin » à part).
La page produit n'est ouverte que pour une plante en stock dont le catalogue ne dit pas le pot (22/12/2026) : la page
l'écrit à côté du prix (« Ø17 cm · ↨70 cm ») et parfois le nombre de plants dans son titre (« lot de 24 »).
Le nom latin est dans le titre (« Nom commun (Genre espèce) 'Cultivar' » ou « Nom commun – Genre espèce »)
ou dans la description ; le pot et la hauteur livrés sont écrits dans la description
(« pot de culture Ø19 cm, hauteur totale d'environ 80 cm », « diamètre de 27.0 cm et sa hauteur de 80.0 cm »).
Variantes : quand seul le cache-pot ou le panier change, seule la moins chère en stock est relevée (autres choix et prix
en Notes) ; « Lot de N » / « N plantes » notés en lot. Exclus : compositions (BUNDLE, coffrets), artificielles, accessoires, terrariums,
et les plantes vendues seulement avec un kit terrarium (étiquette addon-kit).
Frais de port (politique d'expédition, confirmés au panier le 22/11/2026) : un colis par producteur, barème
sur ses seuls produits : moins de 35 € → 12,50 ; de 35 à moins de 60 € → 7,50 ; dès 60 € → offert (seuil
avant la remise « 2e plante »). Chaque ligne porte le port de ce format acheté seul ; le producteur (étiquette
du catalogue) est écrit dans « Expédié de » (un port par valeur, comme Plantes Avenue) et cité dans Notes quand le
port n'est pas offert ; vide si le catalogue ne l'indique pas (le panier, lui, le connaît). Livraison en France métropolitaine hors Corse.
"""
import datetime as dt
import glob
import html
import json
import logging
import os
import re

import requests

import config
from core import matching as M
from core.formatting import Offre, contenant, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "La Green Touch"
PREFIXE = "LGT"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://lagreentouch.fr"
CATALOGUE = BASE + "/products.json?limit=250&page={n}"
DUREE_CACHE_JOURS = 7
TYPES_EXCLUS = {"bundle", "coffret kolibri", "ds_artificielles", "ds_accessoires", "accessoire", "baby cache-pot",
                "kit", "terrarium", "ds_terrariums", "ds_fleurs sechees", "cache-pot", "custom bundle",
                "padd_terrarium", "cartes-cadeaux"}
CACHE_POT = re.compile(r"cache-pot|panier|pot (?:blanc|gris|noir|terre|beige|rose|vert|bleu)", re.I)
SANS_CACHE_POT = re.compile(r"sans cache-pot", re.I)
NB = re.compile(r"\b(?:lot|pack) de (\d+)\b|\b(\d+) (?:plantes|plants|bulbes|pieds|godets)\b", re.I)
FORMAT_VARIANTE = re.compile(r"Ø\s*(\d+)\s*cm(?:\s*-\s*↕\s*([\d-]+)\s*cm)?", re.I)
POT_VARIANTE = re.compile(r"(?:^(\d+)\s*-\s*|[–-]\s*)pot Ø?\s*(\d+(?:[.,]\d+)?)(?:\s*cm)?$", re.I)
# Artificielles, coffrets et compositions de plusieurs plantes (« Kentia, Strelitzia et Areca », « Baby Paradise - A, B et C »)
EXCLUS_TITRE = re.compile(r"artificiel|coffret|carte[- ]cadeau|,[^,]*\bet\b", re.I)
# Barème du port par producteur : (seuil exclu, port) ; au-delà du dernier seuil, offert
BAREME_PORT = [(35, "12,50"), (60, "7,50")]
PORT_OFFERT = "0,00"
SEUIL_OFFERT = 60
# Étiquettes des producteurs (« Everyplants ğŸŒ¿ » : même étiquette mal encodée sur le site)
PRODUCTEURS = {"La Green Touch 🌱": "La Green Touch", "Everyplants 🌿": "Everyplants", "Everyplants ğŸŒ¿": "Everyplants",
               "Green boutiQ": "Green boutiQ", "Garden Basics": "Garden Basics", "Colibri 🌺": "Colibri",
               "La Maison du cactus 🌵": "La Maison du cactus", "Flowerbulbs 🏵️": "Flowerbulbs"}
# Code de colis (étiquette « lgt-colis-NN ») → producteur, d'après les produits portant les deux étiquettes (22/11/2026)
COLIS = {"49": "La Maison du cactus", "55": "Everyplants", "56": "La Green Touch", "68": "Green boutiQ",
         "71": "Garden Basics"}
# Taille à côté du prix sur la page produit : « Ø17 cm · ↨70 cm », « Pot inclus · Ø21 cm · ↨120 cm », « Ø15cm »
META_PRIX = re.compile(r'class="lgt-pm__price-meta">([^<]*)')
CULTIVAR = M._CITE  # apostrophe intérieure gardée (« Rambour d'Hiver ») : core/matching.py, 19/11/2026


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _port(prix):
    """Port d'un colis ne contenant que ce format (barème par producteur)."""
    try:
        p = float(prix)
    except (TypeError, ValueError):
        return ""
    for seuil, port in BAREME_PORT:
        if p < seuil:
            return port
    return PORT_OFFERT


def _producteur(tags):
    """Producteur (« Expédié de ») : étiquette du producteur, sinon celle du colis (« lgt-colis-68x » : un colis par
    producteur ; code sans producteur connu → « Colis 57 », qui regroupe quand même les plantes d'un même colis)."""
    noms = sorted({PRODUCTEURS[t] for t in tags or [] if t in PRODUCTEURS})
    if len(noms) == 1:
        return noms[0]
    colis = sorted({t[10:] for t in tags or [] if t.startswith("lgt-colis-")})
    if len(colis) == 1:
        c = colis[0]
        return COLIS.get(c) or COLIS.get(c.rstrip("abcdefghijklmnopqrstuvwxyz")) or f"Colis {c}"
    return ""


def _nb(texte):
    t = (texte or "").strip()
    if re.fullmatch(r"\d+", t):  # option « Quantité » : 1, 2…
        return int(t) if int(t) > 1 else None
    for m in NB.finditer(texte or ""):
        n = int(m.group(1) or m.group(2))
        if n > 1:
            return n
    return None


NOTE_ADRESSE = "nombre de plants lu dans l'adresse de la fiche"
CHIFFRES = {"deux": 2, "trois": 3, "quatre": 4, "six": 6}


def _nb_fiche(titre, handle, desc=""):
    """Nombre de plants d'une fiche à un seul format, écrit dans le titre (« — 2 Trachycarpus », « … - 3 plants »),
    l'adresse (« …-lot-6 », « …-24x-ilex… », « set-3-plantes-… », « …-2-plants ») ou la description (« Ce lot de deux
    plants ») : le prix est celui du lot."""
    m = re.search(r"\s—\s(\d+) [A-Z]", titre)
    n = _nb(titre) or (int(m.group(1)) if m else 0)
    if not n:
        m = re.search(r"(?:^|-)(?:lot-(?:de-)?(\d{1,3})|(\d{1,3})x|set-(\d{1,2})-plantes|(\d{1,2})-plants)(?=-|$)", handle)
        n = int(next(g for g in m.groups() if g)) if m else 0
    if not n:
        m = re.search(r"\b(?:(?:ce|le|du) lot de|coffret de(?= \d+ bulbes)) (\d{1,2}|deux|trois|quatre|six)\b", desc, re.I)
        n = int(CHIFFRES.get(m.group(1).lower(), 0) or m.group(1)) if m else 0
    return n if n > 1 else None


def _decor(brut, avec_pot):
    """Décor choisi dans une option : « » (plante seule), « panier en jonc de mer », « cache-pot blanc », « pot rose »
    (plante vendue avec son pot) ; None si la nature du choix n'est pas certaine (« Pot de culture », « Pot en bois »)."""
    b = FORMAT_VARIANTE.sub("", "" if brut == "Default Title" else brut)
    b = POT_VARIANTE.sub("", b)
    b = re.sub(r"\b(?:lot|pack) de \d+(?: plantes)?\b|\b(?:\d+|une) (?:plantes?|plants?|bulbes?|pieds?|godets?|sapins?)\b|^\d+$"
               r"|à l'unité|\bunité\b|\bsans cache-pot\b", "", b, flags=re.I).strip(" /-–")
    if not b:
        return ""
    m = re.fullmatch(r"(?:avec )?((?:panier|cache-pot)\b.*)", b, re.I)
    if m:
        return m.group(1)[0].lower() + m.group(1)[1:]
    return f"pot {b[0].lower() + b[1:]}" if avec_pot else None


def _moins_chere_par_decor(lignes):
    """[(offre, décor, nombre de plants, en stock, prix)] -> une offre par pot, hauteur et nombre de plants : la moins
    chère en stock (sinon la moins chère), les autres décors et leurs prix en Notes (décision du propriétaire,
    22/12/2026). À prix égal, la plante seule."""
    groupes = {}
    for x in lignes:
        groupes.setdefault((x[0].contenant, x[0].hauteur_forme, x[2]), []).append(x)
    res = []
    for g in groupes.values():
        g.sort(key=lambda x: (not x[3], x[4], x[1] != ""))
        o, decor = g[0][0], g[0][1]
        autres = {}
        for x in g[1:]:
            if x[1] != decor:
                autres.setdefault((x[4], x[3]), []).append(x[1])
        if decor or autres:
            notes = [f"Prix avec {decor}" if decor else "Prix sans cache-pot"]
            for (prix, stock), noms in sorted(autres.items()):
                noms = [f"avec {n}" if n else "sans cache-pot" for n in dict.fromkeys(noms)]
                notes.append(f"{' ou '.join(noms)} : {prix_fr(prix)} €" + ("" if stock else " (rupture)"))
            o.notes = " ; ".join([x for x in [o.notes] if x] + notes)
        res.append(o)
    return res


def _varietes_differentes(titre, desc):
    """Variétés DIFFÉRENTES d'une même plante vendues ensemble (« Dahlia 'Pompon Splash, Little Robert & Ralphie' »,
    « Skimmia 'Rubella & Finchy' » décrite comme un duo, « Baby Alocasia Tricolour ») : écartées aussi (décision du
    propriétaire, 22/12/2026). 'Lemon & Lime' et 'Forever & Ever' sont le nom d'une seule variété."""
    if re.search(r"variétés assorties|\bbaby alocasia tricolour\b.*\blot de 3\b", titre, re.I):
        return True
    m = re.search(r"\)\s*'(.+)'", titre)
    noms = m.group(1) if m else ""
    return "," in noms or bool(re.search(r"\w & \w", noms) and re.search(r"\bduo\b|\bassortiment\b|\bdeux variétés\b", desc, re.I))


def _assortiment(titre, tags):
    """Plantes DIFFÉRENTES vendues ensemble (« Ficus lyrata et Strelitzia nicolai », « Plantes Fruitières (Rubus Idaeus,
    Vaccinium Corymbosum…) », « 1 Hoya kerrii et 2 caféiers », « Coin Kentia ») : écartées, le prix n'est celui d'aucune
    d'elles. Gardés : plusieurs pieds d'une même plante (« — 2 Trachycarpus »), plante « et son pot », « et panier »."""
    genres = M.especes_bdd()
    if re.search(r"\d .+ et \d", titre) or any(M.norm(g) in genres for g in re.findall(r"\bet (?:\d+ )?(\w+)", titre)):
        return True
    for liste in re.findall(r"\(([^)]*,[^)]*)\)", titre):
        if sum(M.norm(x.split()[0]) in genres for x in liste.split(",") if x.strip()) > 1:
            return True
    return "bundle" in tags and any(re.fullmatch(r"\d+-plantes", t) for t in tags) and not re.search(r"— \d+ \w+(?: \w+)?$", titre)


def _lire_page(page):
    """(contenant, hauteur, nombre de plants) de la page produit, vides si elle ne les donne pas."""
    m = META_PRIX.search(page)
    meta = html.unescape(m.group(1)) if m else ""
    t = re.search(r"<title>(.*?)</title>", page, re.S)
    t = _texte(t.group(1)) if t else ""
    pot = re.search(r"Ø\s*(\d+(?:[.,]\d+)?)\s*cm", meta) or re.search(r"pot Ø\s*(\d+(?:[.,]\d+)?)\s*cm", t)
    haut = re.search(r"↨\s*(\d+)\s*cm", meta)
    h = int(haut.group(1)) if haut else 0
    if h < 5 or (pot and h > 15 * float(pot.group(1).replace(",", "."))):   # « ↨0 cm », « 250 cm · pot Ø12 » : erreurs du site
        h = 0
    lot = re.search(r"\blot de (\d+)\b", t, re.I)
    return (f"Pot {pot.group(1)} cm" if pot else ""), (f"{h} cm" if h else ""), (int(lot.group(1)) if lot else None)


def _format_titre(titre, handle):
    """Format écrit dans le titre (« | Pot 17 cm », « pot Ø6 cm ») ou l'adresse (« …-pot-17cm-70cm »)."""
    m = (re.search(r"pot\s*Ø?\s*(\d+)\s*cm", titre, re.I) or re.search(r"[Øø]\s?(\d{2})\b", titre)
         or re.search(r"(?:^|-)pot-?(\d+)-?cm", handle) or re.search(r"(?:^|-)[oø](\d{2})(?:cm)?(?:-|$)", handle))
    cont = f"Pot {m.group(1)} cm" if m else ""
    m = (re.search(r"\bH\s*(\d+)\s*cm", titre) or re.search(r"pot-\d+-?cm-(?:hauteur-)?(\d+)-?cm", handle)
         or re.search(r"(?:^|-)h(\d{2,3})(?:-|$)", handle)
         or re.search(r"(?<!pot)(?<!pot-)(?:^|-)(\d{2,3})-?cm(?:-|$)", handle))
    return cont, (f"{m.group(1)} cm" if m else "")


def _contenant(desc):
    """Pot livré lu dans la description (premier format cité)."""
    d = re.sub(r"(\d)\.0\b", r"\1", desc or "")
    m = re.search(r"diam[eè]tre du pot(?: de culture)?\s*:?\s*([\d.,]+)\s*cm", d, re.I)
    if m:
        return f"Pot {m.group(1)} cm"
    d = re.sub(r"(pot|godet)s?\s+(?:de culture|en fibre de coco|d'environ|d’environ)", r"\1", d, flags=re.I)
    d = re.sub(r"(pot|godet)s?\s*(?:de\s*)?Ø\s*", r"\1 de ", d, flags=re.I)
    m = re.search(r"\b(pot|godet)s?\s+(?:de\s+)?([\d.,]+)\s*(?:(?:à|/|-)\s*([\d.,]+)\s*)?(cm|l|litres?)\b", d, re.I)
    if m:
        a, b, u = m.group(2), m.group(3), m.group(4).lower()
        if u == "cm":
            return f"{m.group(1).capitalize()} {a}{'/' + b if b else ''} cm"
        return contenant(f"pot {a}{' à ' + b if b else ''} l")
    m = re.search(r"diam[eè]tre de ([\d.,]+)\s*cm", d, re.I)
    if m:
        return f"Pot {m.group(1)} cm"
    if re.search(r"\bkokedama\b", d, re.I):
        return "Kokedama"
    if re.search(r"\bbulbes?\b", d, re.I):
        return "Bulbe"
    return ""


def _hauteur(desc):
    d = re.sub(r"(\d)\.0\b", r"\1", desc or "")
    m = re.search(r"hauteur[^\d.]{0,30}([\d,]+)\s*(?:(?:/|à|-)\s*([\d,]+)\s*)?(cm|m)\b", d, re.I)
    if not m:
        m = re.search(r"(?:plants?|plante|mesure|livrée?s?)[^.\d]{0,40}?environ ([\d,]+)\s*(?:(?:/|à|-)\s*([\d,]+)\s*)?(cm|m)\b",
                      d, re.I)
    if not m:
        m = re.search(r"environ ([\d,]+)\s*(?:(?:/|à|-)\s*([\d,]+)\s*)?(cm|m) de (?:haut|hauteur)", d, re.I)
    if not m:
        return ""
    return f"{m.group(1)}-{m.group(2)} {m.group(3)}" if m.group(2) else f"{m.group(1)} {m.group(3)}"


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lagreentouch", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.pages = {}   # adresse -> (contenant, hauteur, lot) lus sur la page produit

    def _page(self, url):
        """Taille lue sur la page produit ; rien si elle est interdite par robots.txt ou retirée."""
        if url not in self.pages:
            try:
                self.pages[url] = _lire_page(self.http.get(url).text)
            except InterditParRobots:
                self.pages[url] = ("", "", None)
            except requests.HTTPError as e:
                if e.response is None or e.response.status_code not in (404, 410):
                    raise
                self.pages[url] = ("", "", None)
        return self.pages[url]

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_lgt_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    produits = json.load(fh)
                if produits and "tags" not in produits[0]:
                    continue  # cache d'avant les étiquettes (producteur)
                self.produits = produits
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for n in range(1, 200):
            lot = self.http.get(CATALOGUE.format(n=n)).json().get("products") or []
            if not lot:
                break
            for p in lot:
                produits.append({
                    "handle": p["handle"], "titre": _texte(p.get("title")), "type": p.get("product_type") or "",
                    "tags": p.get("tags") or [], "texte": _texte(p.get("body_html")),
                    "variantes": [{"titre": v.get("title") or "", "prix": v.get("price"),
                                   "barre": v.get("compare_at_price"), "dispo": bool(v.get("available"))}
                                  for v in p.get("variants") or []],
                })
        f = os.path.join(config.DOSSIER_CACHE, f"index_lgt_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        noms_communs = [plante.nom_commun] + plante.autres_noms
        res, vus = [], set()
        for p in self._index():
            if (p["type"].lower() in TYPES_EXCLUS or "addon-kit" in p["tags"] or p["handle"] in vus
                    or EXCLUS_TITRE.search(re.sub(r"['‘’][^'‘’]*['‘’]", "", p["titre"]))):
                continue
            tn = M.norm(f"{p['titre']} {p['handle'].replace('-', ' ')}")
            if (M.contient(tn, plante.genre) or any(M.contient(tn, n) for n in noms_communs)
                    or any(M.contient(tn, n) for n in M.noms_latins(plante))):
                vus.add(p["handle"])
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            url = f"{BASE}/products/{p['handle']}"
            o, a = self._analyser(plante, url, p, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, handle):
        v = M.variete_fiches(plante, f"{titre} {handle.replace('-', ' ')}")
        if v:
            return v, True
        m = CULTIVAR.search(titre)
        if m:
            return m.group(1).strip(), False
        # « Nom commun Cultivar - Genre espèce » : ce qui suit le nom commun, avant le tiret
        avant = re.split(r"\s[-–]\s", titre)[0]
        for n in M.noms_latins(plante) + [plante.genre]:
            r = M._apres(avant, n)
            if r is not None:
                r = re.sub(r"\(.*?\)", "", r).strip(" '\"‘’()")
                return r, not r
        if re.search(r"\s[-–]\s", titre):
            for n in sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                r = M._apres(avant, n)
                if r:
                    return r.strip(" '\"‘’()"), False
        return "", True

    def _analyser(self, plante, url, p, aujourdhui):
        titre = p["titre"]
        entete = f"{titre} {p['handle'].replace('-', ' ')}"
        notes_page = []
        if M.latin_sur_fiche(plante, [entete], url=url, titre=titre) or (
                M.latin_sur_fiche(plante, [p["texte"]], url=url, titre=titre) and not M.est_melange(titre)
                and (M.contient(M.norm(entete), plante.genre) or M.candidat_nom_commun(plante, titre))):
            equiv = M.equivalence_utilisee(plante, [entete, p["texte"]])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
            if not M.latin_sur_fiche(plante, [entete], url=url, titre=titre):
                notes_page.append("Nom latin lu dans la description")
        else:
            approche = M.latin_approche(plante, [entete, p["texte"]])
            # épithète proche mais début différent (« Dracaena dorado » n'est pas draco) : écarté
            if approche and M.norm(approche.split()[-1])[:2] != M.norm(plante.espece)[:2]:
                approche = None
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(entete), plante.genre) and M.variete_fiches(plante, entete):
                notes_page.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Fiche « {titre} » : {plante.nom_latin} absent du titre et de la description")]
        if M.est_melange(titre) or _assortiment(titre, p["tags"]) or _varietes_differentes(titre, p["texte"]):
            return [], [(url, f"Composition ou collection (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, p["handle"])
        if variete and variete == variete.lower():
            variete = variete.title()
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        if p["type"].upper() == "PLANTES + POT":
            notes_page.append("vendu avec un pot décoratif")
        cont_t, h_t = _format_titre(titre, p["handle"])
        cont = cont_t or _contenant(p["texte"])
        h = h_t or _hauteur(p["texte"])
        variantes = p["variantes"]
        unique = len(variantes) == 1 and variantes[0]["titre"] == "Default Title"
        nb_titre = _nb_fiche(titre, p["handle"], p["texte"]) if unique else _nb(titre)
        if unique and variantes[0]["dispo"] and nb_titre and not _nb_fiche(titre, "", p["texte"]):
            # la page dit au mieux « lot », sans chiffre : signalé, sauf si son titre donne le nombre (_page)
            notes_page.append(NOTE_ADRESSE)
        pot_variante = any(POT_VARIANTE.search(v["titre"]) or FORMAT_VARIANTE.search(v["titre"]) for v in variantes)
        if not cont and not pot_variante and any(v["dispo"] for v in variantes):
            cont, h_page, nb_page = self._page(url)
            h = h or h_page
            if unique and nb_page:
                nb_titre = nb_titre or nb_page
                if nb_page == nb_titre and NOTE_ADRESSE in notes_page:
                    notes_page.remove(NOTE_ADRESSE)
        avec_pot = p["type"].upper() == "PLANTES + POT"
        decors = [_decor(v["titre"], avec_pot) for v in variantes]
        # choix du décor certain pour toutes les options : comparées ensemble, la moins chère est gardée
        regrouper = None not in decors and any(decors)
        sans_cp = [v for v in variantes if SANS_CACHE_POT.search(v["titre"])]
        if regrouper:
            garde_v = variantes
        elif sans_cp:
            garde_v = sans_cp
            notes_page.append("aussi vendu avec cache-pot")
        else:
            garde_v = [v for v in variantes if not CACHE_POT.search(v["titre"])] or variantes
        lignes, choix = [], []
        for v in garde_v:
            notes = list(notes_page)
            brut = "" if v["titre"] == "Default Title" else v["titre"]
            fv = FORMAT_VARIANTE.search(brut)
            cont_v = f"Pot {fv.group(1)} cm" if fv else cont
            h_v = f"{fv.group(2)} cm" if fv and fv.group(2) else h
            # « Avec panier – Pot 19 cm », « 3 - pot Ø9 » (3 plants en pot de 9 cm)
            pv = None if fv else POT_VARIANTE.search(brut)
            if pv:
                cont_v = f"Pot {pv.group(2)} cm"
            nb = None if fv else (int(pv.group(1)) if pv and pv.group(1) and int(pv.group(1)) > 1 else _nb(brut) or nb_titre)
            if nb:
                notes.append(f"lot de {nb}")
            if nb and not regrouper and CACHE_POT.search(brut):   # le cache-pot choisi explique l'écart de prix
                notes.append(f"Format : « {brut} »")
            if brut and not regrouper and not nb and not fv and not re.fullmatch(r"(?:1|1 plante|unit[ée]|Sans cache-pot)", brut.strip(), re.I) \
                    and not SANS_CACHE_POT.search(brut):
                notes.append(f"Format : « {brut} »")
            if not cont_v:
                notes.append("Format non reconnu (pot non indiqué dans la description)")
            try:
                if v["barre"] and float(v["barre"]) > float(v["prix"]):
                    notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            except (TypeError, ValueError):
                pass
            port = _port(v["prix"])
            if port and port != PORT_OFFERT:
                prod = _producteur(p["tags"])
                notes.append(f"port offert dès {SEUIL_OFFERT} € d'achat chez " + (prod if prod and not prod.startswith("Colis") else "le même producteur"))
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(v["prix"]),
                      "EUR", cont_v, "En stock" if v["dispo"] else "Rupture", port, aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h_v, expedie_de=_producteur(p["tags"]))
            o.tri = taille_contenant(cont_v) * 1000 + (nb or 1) * 10 + float(v["prix"] or 0) / 1000
            lignes.append(o)
            if regrouper:
                choix.append((o, _decor(v["titre"], avec_pot), nb or 1, v["dispo"], float(v["prix"] or 0)))
        if regrouper:
            lignes = _moins_chere_par_decor(choix)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", cont,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, h,
                          expedie_de=_producteur(p["tags"]))], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
