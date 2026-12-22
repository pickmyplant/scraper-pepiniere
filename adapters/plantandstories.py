"""Adaptateur Plant and Stories (https://plantandstories.com, Shopify, prix en EUR).

Méthode : l'index du catalogue vient de /products.json (pages de 250 produits, autorisé par
robots.txt), mis en cache 7 jours dans cache/. Il donne titre, description, formats (variantes), prix,
prix barré et disponibilité ; aucune page produit n'est ouverte.
Le nom latin est dans le titre (« Nom commun 'Cultivar' (Genre espèce) - … - Pot 21 cm - Hauteur 90 cm »
ou « Genre espèce 'Cultivar' - Nom commun - Pot de 24cm - Hauteur 70cm ») ; le pot et la hauteur sont
dans le titre, sinon dans la variante (« 12cm ») ou la description.
Variantes : seules les « Sans cache-pot » (ou sans sticker, sans substrat, « Pot de culture ») sont relevées quand
elles existent ; « N plants » / « N sapins » / « Lot de N » notés en lot. La taille ou la variété écrite dans la
variante (« Pot 24 cm, 130 cm », « 65 cm (pot 17 cm) », « Bellini, 100 cm ») passe avant celle du titre et de la
description, qui ne décrivent souvent que le premier format (22/12/2026 : 85 « deux prix pour un même produit »).
Exclus : tout ce qui n'est pas rangé sous « Plantes d'intérieur » ou « Plantes d'extérieur » (accessoires, cartes
cadeaux), et les assortiments de plantes différentes (box surprises, packs de vivaces, « Lot de 3 bébés Alocasia :
A, B et C », lots de pollinisation), titre ou variante ; un lot de plantes identiques reste relevé.
"""
import csv
import datetime as dt
import glob
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, prix_fr, repartis, taille_contenant
from core.http import ClientPoli

log = logging.getLogger("scraper")

NOM = "Plant and Stories"
PREFIXE = "PAS"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://plantandstories.com"
CATALOGUE = BASE + "/products.json?limit=250&page={n}"
DUREE_CACHE_JOURS = 7
RAYONS_PLANTES = ("plantes d'intérieur", "plantes d'extérieur")
SOUS_RAYONS_EXCLUS = {"assortiment", "assortiments", "coffret", "coffrets"}
CACHE_POT = re.compile(r"cache-pot|panier|pot (?:blanc|gris|noir|terre|beige|rose|vert|bleu)", re.I)
SANS_CACHE_POT = re.compile(r"sans cache-pot", re.I)
# Variante nue d'un produit aussi vendu avec un accessoire (hors cache-pot) : seule relevée quand elle existe
SANS_ACCESSOIRE = re.compile(r"\bsans (?:sticker fleur|substrat adapté|outils)\b|\bpot de culture\b", re.I)
# Plantes ou variétés différentes vendues ensemble (décision du propriétaire, 22/12/2026) : lu dans le titre…
ASSORTIMENT = re.compile(
    r"\bbox\b|\bpacks?\b(?!\s+de\s+\d)|\bsurprises\b|\bsurprise\b.*\bde\s+\d|\bpollinisation\b|\bassortis?\b"
    r"|\b(?:avec|et)\s+(?:\d\s+)?succulentes?\b|\blot\b[^:]*:[^:]*,[^:]*\bet\b|\b\d ou \d vari[ée]t[ée]s\b", re.I)
# … ou dans une variante (« 3 plants / Assortiment », « Lot de 2, vert et rouge », « 3 plants / Rouge, pourpre et jaune »)
OPTION_ASSORTIMENT = re.compile(r"\bassortiment\b|\btricolore\s*/\s*\d+ plant|\bm[ée]lange\b|\bde chaque\b|\bm[âa]le\b|\bsurprises?\b", re.I)
NB = re.compile(r"\b(?:lot|pack) de (\d+)\b|\b(\d+) (?:plantes|plants|bulbes|pieds|godets|sapins|orchid[ée]es)\b", re.I)
# Port à domicile (France continentale), confirmé au panier le 23/11/2026 : produits Plant and Stories
# (vendor « plantandstories », UPS) 9,99 jamais offert (relais 7,50, offert dès 100 €) ; produits « direct producteur »
# (vendor « Everspring », Chronopost) toujours offerts, comptés à part dans un panier mixte.
PORT_DOMICILE = "9,99"
VENDEUR_DIRECT = "everspring"
CULTIVAR = M._CITE  # apostrophe intérieure gardée (« Rambour d'Hiver ») : core/matching.py, 19/11/2026


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _nb(texte):
    t = (texte or "").strip()
    if re.fullmatch(r"\d+", t):  # option « Quantité » : 1, 2…
        return int(t) if int(t) > 1 else None
    for m in NB.finditer(texte or ""):
        n = int(m.group(1) or m.group(2))
        if n > 1:
            return n
    return None


def _format_titre(titre, handle):
    """Format écrit dans le titre (« | Pot 17 cm », « pot Ø6 cm ») ou l'adresse (« …-pot-17cm-70cm »)."""
    m = re.search(r"pot\s*(?:de\s*)?Ø?\s*(\d+)\s*cm", titre, re.I) or re.search(r"(?:^|-)pot-(\d+)-?cm", handle)
    cont = f"Pot {m.group(1)} cm" if m else ""
    m = re.search(r"\bhauteur\s*(\d+(?:\s*-\s*\d+)?)\s*cm", titre, re.I) or re.search(r"\bH\s*(\d+)\s*cm", titre) or re.search(r"pot-\d+-?cm-(?:hauteur-)?(\d+)-?cm", handle)
    return cont, (f"{re.sub(r'\s+', '', m.group(1))} cm" if m else "")


def _option_assortiment(option):
    """Variante qui réunit des plantes différentes, dans un produit par ailleurs vendu à l'unité ou en lots identiques."""
    return bool(OPTION_ASSORTIMENT.search(option)
                or (_nb(option) and re.search(r"[,:/]\s*[^,:/]*\w+(?:, \w[\w-]*)* et \w", option)))


def _lire_option(option):
    """(contenant, hauteur, reste) écrits dans la variante : « Pot 24 cm, 130 cm », « Avec tronc, pot 24 cm, 160 cm »,
    « 150 à 170 cm, pot 27 cm », « 65 cm (pot 17 cm) / 2 sapins / Pot de culture », « 6cm / Sans sticker fleur »,
    « Boule 20 cm (lot de 2) », « Blue Star, 80 cm ». Une taille seule est un pot (« 12cm »), sauf à partir de 40 cm
    (« 160 cm » : hauteur du Strelitzia). Reste : ce qui n'est ni la taille ni la mention de la variante nue."""
    cont = haut = ""
    reste = []
    for morceau in re.split(r"\s+/\s+", SANS_ACCESSOIRE.sub("", SANS_CACHE_POT.sub("", option))):
        m = re.fullmatch(r"\s*(boule (?:\d+ cm|XL))\s*(\(lot de \d+\))?\s*", morceau, re.I)
        if m:
            haut = m.group(1)
            reste.append(m.group(2) or "")
            continue
        m = re.search(r"\(?\bpot (?:de )?(\d+(?:[.,]\d+)?)\s*cm\)?", morceau, re.I)
        if m:
            cont = f"Pot {m.group(1)} cm"
            morceau = morceau.replace(m.group(0), "")
        m = re.search(r"(?<![\d/.,])(\d+(?:[.,]\d+)?)(?:\s*(?:à|-)\s*(\d+))?\s*cm\b", morceau, re.I)
        if m:
            if cont or m.group(2) or float(m.group(1).replace(",", ".")) >= 40:
                haut = f"{m.group(1)}-{m.group(2)} cm" if m.group(2) else f"{m.group(1)} cm"
            else:
                cont = f"Pot {m.group(1)} cm"
            morceau = morceau.replace(m.group(0), "")
        reste.append(re.sub(r"\s*,(?:\s*,)*\s*", ", ", morceau).strip(" ,-"))
    return cont, haut, " / ".join(x for x in reste if x)


def _hauteur_variete(desc, variete):
    """« 'Mrs Iceton' en pot de 17 cm, hauteur 65 cm » : hauteur propre à une des variétés de la fiche."""
    m = re.search(rf"[‘'’]{re.escape(variete)}[‘'’] en pot de [\d,]+ cm, hauteur (\d+(?:(?: à |-)\d+)?) cm", desc, re.I)
    return f"{m.group(1).replace(' à ', '-')} cm" if m else ""


def _hybrides_bdd():
    """{genre: ID} des fiches « Genre Hybrides horticoles » de la BDD (data/especes_bdd.csv)."""
    chemin = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "especes_bdd.csv")
    if not os.path.exists(chemin):
        return {}
    with open(chemin, encoding="utf-8", newline="") as f:
        return {M.norm(r.get("Genre")): (r.get("ID") or "").strip() for r in csv.DictReader(f)
                if M.norm(r.get("Espèce")).startswith("hybride")}


def _autre_fiche(plante, titre, hybrides):
    """ID de la fiche de la BDD dont le nom latin est écrit dans le titre, quand ce n'est pas celle de la plante
    (« Epipremnum pinnatum… » pour Epipremnum aureum, cité dans la description ; « Agastache 'Blue Fortune' (Agastache
    hybride) » pour Agastache foeniculum) : le produit serait relevé deux fois, une fois sous chaque fiche."""
    tn, genre, espece = M.norm(titre), M.norm(plante.genre), M.norm(plante.espece).split()
    # fiche plus précise que l'espèce du titre : « Groupe Montana », ou épithète citée à part (« Scindapsus Pictus Treubii »)
    if any(M.contient(tn, n) for n in M.noms_latins(plante)) or "groupe" in espece or (espece and espece[-1] in tn.split()):
        return None
    cite = M.cultivar_cite(titre) or ""   # seul : variete_fiches ne rend rien quand le titre nomme une autre espèce
    variete = M.variete_fiches(plante, cite) or next(
        (n for n in [plante.nom_commun] + plante.autres_noms if cite and M.contient(M.norm(cite), n)), None)
    for epithete, (pid, varietes) in M.especes_bdd().get(genre, {}).items():
        if pid != plante.id and M.contient(tn, f"{genre} {epithete}"):
            # « Mûre 'Thornless Loganberry' (Rubus fruticosus) » : propre à cette fiche (Loganberry), latin faux sur le site
            return None if variete and M.norm(variete) not in varietes else pid
    if re.search(rf"(?:^| ){re.escape(genre)} hybrides?(?: |$)", tn) and hybrides.get(genre, plante.id) != plante.id \
            and not variete:
        return hybrides[genre]
    return None


def _contenant(desc):
    """Pot livré lu dans la description (premier format cité)."""
    d = re.sub(r"(\d)\.0\b", r"\1", desc or "")
    d = re.sub(r"pot(s)? de culture", r"pot\1", d, flags=re.I)
    d = re.sub(r"(pot|godet)(s)?\s*(?:de\s*)?Ø\s*", r"\1 de ", d, flags=re.I)
    m = re.search(r"\b(?:pot|godet)s?\s+(?:de\s+)?[\d.,]+\s*(?:cm|l|litres?)\b", d, re.I)
    if m:
        return contenant(m.group(0))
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
        return ""
    return f"{m.group(1)}-{m.group(2)} {m.group(3)}" if m.group(2) else f"{m.group(1)} {m.group(3)}"


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("plantandstories", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.hybrides = _hybrides_bdd()

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_pas_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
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
                    "tags": p.get("tags") or [], "vendeur": p.get("vendor") or "", "texte": _texte(p.get("body_html")),
                    "variantes": [{"titre": v.get("title") or "", "prix": v.get("price"),
                                   "barre": v.get("compare_at_price"), "dispo": bool(v.get("available"))}
                                  for v in p.get("variants") or []],
                })
        f = os.path.join(config.DOSSIER_CACHE, f"index_pas_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        noms_communs = [plante.nom_commun] + plante.autres_noms
        res, vus = [], set()
        for p in self._index():
            rayons = [x.strip().lower() for x in p["type"].split(">")]
            if rayons[0] not in RAYONS_PLANTES or SOUS_RAYONS_EXCLUS & set(rayons) or p["handle"] in vus:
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
        # « Nom commun Cultivar - Genre espèce » ou « Nom commun Cultivar (Genre espèce), description, Pot … » :
        # ce qui suit le nom commun, avant le tiret, la parenthèse ou la virgule (19/11/2026 : la description
        # « arbuste fleuri rustique » n'est plus lue comme une variété)
        avant = re.split(r"\s[-–]\s|\s*\(|,", titre)[0]
        for n in M.noms_latins(plante) + [plante.genre]:
            r = M._apres(avant, n)
            if r is not None:
                r = re.sub(r"\(.*?\)", "", r).strip(" '\"‘’()")
                return r, not r
        if re.search(r"\s[-–]\s|\(|,", titre):
            for n in sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                r = M._apres(avant, n)
                if r:
                    return r.strip(" '\"‘’()"), False
        return "", True

    def _analyser(self, plante, url, p, aujourdhui):
        titre = p["titre"]
        entete = f"{titre} {p['handle'].replace('-', ' ')}"
        notes_page = []
        if M.latin_sur_fiche(plante, [entete]) or (
                M.latin_sur_fiche(plante, [p["texte"]]) and not M.est_melange(titre)
                and (M.contient(M.norm(entete), plante.genre) or M.candidat_nom_commun(plante, titre))):
            equiv = M.equivalence_utilisee(plante, [entete, p["texte"]])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
            if not M.latin_sur_fiche(plante, [entete]):
                notes_page.append("Nom latin lu dans la description")
        else:
            approche = M.latin_approche(plante, [entete, p["texte"]])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(entete), plante.genre) and M.variete_fiches(plante, entete):
                notes_page.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Fiche « {titre} » : {plante.nom_latin} absent du titre et de la description")]
        autre = _autre_fiche(plante, titre, self.hybrides)
        if autre:
            return [], [(url, f"Fiche « {titre} » : le titre nomme la plante {autre}, pas {plante.nom_latin}")]
        if M.est_melange(titre) or ASSORTIMENT.search(titre):
            return [], [(url, f"Composition ou collection (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, p["handle"])
        if variete and variete == variete.lower():
            variete = variete.title()
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if "duo plante et pot" in p["type"].lower() and not any(SANS_CACHE_POT.search(v["titre"]) for v in p["variantes"]):
            notes_page.append("vendu avec un pot décoratif")
        cont_t, h_t = _format_titre(titre, p["handle"])
        cont = cont_t or _contenant(p["texte"])
        h = h_t or _hauteur(p["texte"])
        nb_titre = _nb(titre)

        variantes = [v for v in p["variantes"] if not _option_assortiment(v["titre"])]
        if p["variantes"] and not variantes:
            return [], [(url, f"Composition ou collection (« {titre} ») : aucun prix relevé")]
        nues = [v for v in variantes if SANS_ACCESSOIRE.search(v["titre"])]
        if nues and len(nues) < len(variantes):
            variantes = nues
            notes_page.append("aussi vendu avec accessoire")
        sans_cp = [v for v in variantes if SANS_CACHE_POT.search(v["titre"])]
        if sans_cp:
            garde_v = sans_cp
            notes_page.append("aussi vendu avec cache-pot")
        else:
            garde_v = [v for v in variantes if not CACHE_POT.search(v["titre"])] or variantes
        vendeur = p.get("vendeur")  # absent d'un index en cache d'avant le 23/11/2026 : port laissé vide
        direct = (vendeur or "").lower() == VENDEUR_DIRECT
        port = "0,00" if direct else (PORT_DOMICILE if vendeur else "")
        if direct:
            notes_page.append("Direct producteur : livraison offerte, à domicile seulement, colis séparé")
        plusieurs_pots = len({_lire_option(v["titre"])[0] for v in garde_v}) > 1
        lignes = []
        for v in garde_v:
            notes = list(notes_page)
            brut = "" if v["titre"] == "Default Title" else v["titre"]
            cont_o, h_o, reste = _lire_option(brut)
            var, h_v = variete, ""
            if reste and not _nb(reste):   # « Blue Star », « Orange Glow, baies orange » : variété au choix
                nom_v = reste.split(",")[0].strip()
                connue_v = M.variete_fiches(plante, nom_v)
                if connue_v or re.search(rf"[‘'’]{re.escape(nom_v)}[‘'’]", p["texte"]):
                    var, h_v = connue_v or nom_v, _hauteur_variete(p["texte"], nom_v)
                    reste = ", ".join(x.strip() for x in reste.split(",")[1:])
                    if not connue_v:
                        notes.append(f"Variété trouvée : {var} (absente de l'onglet Fiches)")
            cont_v = cont_o or cont
            # pot propre à la variante sans sa hauteur : celle du titre ou de la description est celle du pot du titre
            h_l = h_o or h_v or ("" if plusieurs_pots and cont_o and cont_o != cont_t else h)
            nb = _nb(reste) or nb_titre
            if nb:
                notes.append(f"lot de {nb}")
            if reste and not nb and not re.fullmatch(r"(?:1|1 plantes?|1 plants?|1 sapin|unit[ée])", reste, re.I):
                notes.append(f"Format : « {reste} »")
            if not cont_v:
                notes.append("Format non reconnu (pot non indiqué)")
            try:
                if v["barre"] and float(v["barre"]) > float(v["prix"]):
                    notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            except (TypeError, ValueError):
                pass
            o = Offre(plante.id, plante.nom_commun, var or "Espèce type", NOM, url, prix_fr(v["prix"]),
                      "EUR", cont_v, "En stock" if v["dispo"] else "Rupture", port, aujourdhui, "", "À vérifier",
                      " ; ".join(notes), f"{plante.nom_latin} '{var}'" if var else plante.nom_latin, h_l)
            o.tri = taille_contenant(cont_v) * 1000 + (nb or 1) * 10 + float(v["prix"] or 0) / 1000
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            # taille notée seulement si elle est la même pour tous les formats
            cont, h = next(iter(tailles)) if len(tailles := {(o.contenant, o.hauteur_forme) for o in lignes}) == 1 else ("", "")
            nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", cont,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, h)], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
