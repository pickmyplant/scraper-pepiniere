"""Adaptateur Aatreeshop (https://www.aatreeshop.fr/fr/, boutique LogiVert), pépinière fruitière néerlandaise
(Aatree, site principal aatreemain.nl) : fruitiers, petits fruits, greffons et porte-greffes.

Étude du 13/12/2026 : robots.txt n'interdit rien ; sitemap.xml (895 adresses, ~820 produits). Pas de JSON-LD.
Méthode : le sitemap donne la liste des produits (rubrique et nom dans l'adresse : « …/pommier-adersleben-calville/
a-6186-10000004 ») ; l'espèce est déduite du début du nom (Pommier, Cerisier, Mûrier…). La fiche produit donne :
- le nom latin dans <meta name="description"> (« Prunus avium 'Stella' », parfois absent ou abrégé :
  « Fragaria a. ») : il départage les rubriques à plusieurs espèces (cerises douces / acides, kiwi / kiwaï,
  noisetiers) et écarte une autre espèce (framboisier noir 'Black Jewel' = Rubus occidentalis) ;
- les déclinaisons (bloc « prod variant ») : nom (forme, âge, porte-greffe, conteneur, lot), prix (prix barré
  dans <span class="recommended">), hauteur (<span class="measure">), « Disponible dès maintenant » et bouton
  d'achat (champ de quantité) ; une déclinaison sans champ de quantité est comptée en rupture.
Une page sans déclinaison (topinambour) donne ses articles dans le JSON « var results = { articles: […] } ».

Particularités :
- contenant : « cont. », « Ltr cont. », « en pot » = pot ou conteneur ; sinon (scion, gobelet, demi-tige,
  boutures de racines) racines nues, déduit (le site ne l'écrit pas) et noté ;
- lots : « 5 plantes », « 3 pcs » -> « lot de N » dans Notes (core/lots.py regroupe) ;
- écartés : greffons, porte-greffes, articles de greffage et divers, « Offres » (lots « 2e choix » sans variété) ;
- frais de port (page « Frais d'envoi », 13/12/2026) : France métropolitaine et Belgique dès 9,95 €, calculés au
  panier ; minimum de commande 50 € hors port, sinon supplément de 10 € : une offre achetée seule de moins de 50 €
  revient donc à 19,95 € de port et supplément (colonne J remplie ligne par ligne).
"""
import html
import json
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, forme, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Aatreeshop"
PREFIXE = "AAT"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.aatreeshop.fr"
SITEMAP = BASE + "/sitemap.xml"
RUBRIQUES_EXCLUES = {"greffons-arbres-fruitiers", "porte-greffes", "greffage", "articles-diverses", "offres"}
PORT, SUPPLEMENT, MINIMUM = 9.95, 10.0, 50.0

# Début du nom dans l'adresse (accents remplacés par « - » : p-cher, m-rier, ch-taignier) ->
# espèces possibles (la première par défaut) ; MOTS : mot du nom -> espèce (avant le nom latin de la fiche)
PAR_ADRESSE = [
    (r"^(?:le-)?nashii?\b", ["Pyrus pyrifolia"]),
    (r"^pommier", ["Malus domestica"]),
    (r"^(?:poir+iers?|-beurr)", ["Pyrus communis"]),
    (r"^cerisier", ["Prunus avium", "Prunus cerasus"]),
    (r"^prunier", ["Prunus domestica", "Prunus salicina"]),
    (r"^abricotier", ["Prunus armeniaca"]),
    (r"^(?:p-cher|nectarinier)", ["Prunus persica"]),
    (r"^amandier", ["Prunus amygdalus", "Prunus × persicoides"]),
    (r"^co(?:gn|gan)ass?ier", ["Cydonia oblonga"]),
    (r"^n-flier", ["Mespilus germanica"]),
    (r"^(?:ch-taignier|chataignier)", ["Castanea sativa"]),
    (r"^noyer", ["Juglans regia"]),
    (r"^noisetiers?", ["Corylus avellana", "Corylus maxima"]),
    (r"^figuier", ["Ficus carica"]),
    (r"^vignes?", ["Vitis vinifera"]),
    (r"^kiwi", ["Actinidia chinensis var. deliciosa", "Actinidia arguta"]),
    (r"^framboisier", ["Rubus idaeus"]),
    (r"^m-rier", ["Rubus fruticosus", "Rubus × loganobaccus", "Rubus phoenicolasius"]),
    (r"^gro+s+e?i+l+ier-maquereau", ["Ribes uva-crispa"]),
    (r"^gro+s+e?i+l+iers?", ["Ribes rubrum"]),
    (r"^cassissiers?", ["Ribes nigrum", "Ribes × nidigrolaria"]),
    (r"^myrtilliers?", ["Vaccinium corymbosum"]),
    (r"^cranberry", ["Vaccinium macrocarpon"]),
    (r"^argousier", ["Hippophae rhamnoides"]),
    (r"^baie-de-miel", ["Lonicera caerulea"]),
    (r"^aronia", ["Aronia melanocarpa"]),
    (r"^sureau", ["Sambucus nigra"]),
    (r"^fraisiers?", ["Fragaria × ananassa"]),
    (r"^-?(?:topinambour|tournesol-tub)", ["Helianthus tuberosus"]),
]
MOTS = [
    (r"loganberry", "Rubus × loganobaccus"),
    (r"phoenicolasius|wineberry", "Rubus phoenicolasius"),
    (r"tayberry", None),  # Rubus fruticosus × idaeus : pas de fiche dans la BDD
    (r"josta", "Ribes × nidigrolaria"),
    (r"kiwi[ -]?baie", "Actinidia arguta"),
    (r"robijn|ingrid|pollardii", "Prunus × persicoides"),
]
# Nom latin de la fiche admis pour une espèce de la BDD (agrégat ou synonyme)
LATIN_ADMIS = {"rubus armeniacus": "Rubus fruticosus", "actinidia deliciosa": "Actinidia chinensis var. deliciosa",
               "prunus dulcis": "Prunus amygdalus", "fragaria ananassa": "Fragaria × ananassa"}


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _n(latin):
    return M.norm(latin.replace("×", " "))


def _prix(txt):
    nombres = re.findall(r"(\d+(?:[.,]\d{1,2})?)", txt or "")
    return float(nombres[-1].replace(",", ".")) if nombres else None


def latin_de_page(page):
    """« Prunus avium 'Stella' » (meta description) -> « Prunus avium » ; None si absent ou abrégé."""
    m = re.search(r'<meta name="description" content="([^"]*)"', page)
    if not m:
        return None
    t = _texte(m.group(1))
    m = re.match(r"([A-Z][a-z]+)\s+(?:(?:×|x)\s+)?([a-z][a-z-]{2,})\b", t)
    return f"{m.group(1)} {m.group(2)}" if m else None


def contenant(nom):
    n = nom.lower()
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:l|ltr|litres?)\b\.?\s*(?:cont|en pot|pot)|c(?:ont\.)?\s*c?\s*(\d+(?:[.,]\d+)?)\s*l\b", n)
    if m:
        return "Pot " + (m.group(1) or m.group(2)).replace(".", ",") + " L"
    m = re.search(r"(\d+)\s*cm\s*cont", n)
    if m:
        return f"Pot {m.group(1)} cm"
    if re.search(r"\bcont\b\.?|conteneur|\ben pot\b", n):
        return "Conteneur"
    if re.search(r"tubercule", n):
        return "Tubercule"
    return "Racines nues"


def hauteur_de(nom, mesure):
    if mesure:
        return mesure.rstrip(". ").replace(" cm", " cm")
    m = re.search(r"(\d+)\s*-\s*(\d+)\s*cm\b(?!\s*cont)", nom, re.I)
    if m:
        return f"{m.group(1)}-{m.group(2)} cm"
    m = re.search(r"(\d{2,3})\s*cm\b(?!\s*cont)", nom, re.I)
    return f"{m.group(1)} cm" if m else ""


def lot_de(nom):
    m = re.search(r"(\d+)\s*(?:plantes?|plants?|pcs|pi[eè]ces|tubercules)\b", nom, re.I)
    return int(m.group(1)) if m and int(m.group(1)) > 1 else None


# Porte-greffes écrits par le site, souvent abrégés (« Bitt », « Bitterf », « Bitterfeld » : pommier franc Bittenfelder)
PORTE_GREFFES = [(r"bitt(?:enf|erf)?[a-z]*\.?", "Bittenfelder"), (r"(mm?)\s?(\d{1,3})", None), (r"b\s?9", "B9"), (r"colt", "Colt"),
                 (r"st\.?\s*juliens?", "Saint-Julien"), (r"gisela\s?(\d+)", "GiselA"), (r"semis|seedling", "semis")]


def porte_greffe(nom):
    """« Scion, 1 an sur porte-greffe Bitterfeld » -> « Bittenfelder » ; « Scion 1 ans en conteneur, semis » -> « semis » ;
    « Demi-tige, 2-ans » -> « » (le site ne le dit pas)."""
    n = re.sub(r"^.*['’]\s*(?=-|,|\s)", "", nom)   # sans le nom de la variété
    for motif, ecrit in PORTE_GREFFES:
        m = re.search(rf"(?i)(?<![\w'’]){motif}(?![\w'’])", n)
        if m:
            return (m.group(1).upper() + m.group(2)) if ecrit is None else f"GiselA {m.group(1)}" if ecrit == "GiselA" else ecrit
    m = re.search(r"\bsur\s+(?:porte-greffe\s+)?([A-Z][\w.]*(?:\s?\d+)?)", n)
    return m.group(1) if m else ""


def distinguer_greffes(lignes):
    """lignes : [(offre, porte-greffe, âge)] de toutes les déclinaisons d'une fiche, ruptures comprises (libellé stable).
    Même contenant et même taille sur plusieurs porte-greffes : « 80-100 cm, greffé sur MM106 » (décision du propriétaire,
    22/12/2026). L'âge n'y va pas : il a sa colonne, lue dans Notes (« Forme : Scion, 1 an »)."""
    tailles = [(o.contenant, o.hauteur_forme) for o, _, _ in lignes]
    for t, (o, g, age) in zip(tailles, lignes):
        autres = [(g2, a2) for t2, (_, g2, a2) in zip(tailles, lignes) if t2 == t and g2 != g]
        # porte-greffe non écrit sur l'autre déclinaison : l'âge suffit à les distinguer, sauf s'il est le même
        if g and any(g2 or a2 == age for g2, a2 in autres):
            o.hauteur_forme = f"{o.hauteur_forme}, greffé sur {g}" if o.hauteur_forme else f"Greffé sur {g}"


def declinaisons(page):
    """Liste de dict (nom, prix, barre, mesure, stock_txt, commandable) lus dans les blocs « prod variant »,
    sinon dans le JSON « var results » (page sans déclinaison)."""
    res = []
    for b in page.split('<div class="prod variant">')[1:]:
        nom = re.search(r"<h4>(.*?)</h4>", b, re.S)
        pc = re.search(r'<div class="price-container">(.*?)</div>', b, re.S)
        if not nom or not pc:
            continue
        barre = re.search(r'<span class="recommended">(.*?)</span>', pc.group(1), re.S)
        prix_txt = re.sub(r'<span class="recommended">.*?</span>', " ", pc.group(1), flags=re.S)
        st = re.search(r'<span class="stock[^"]*">(.*?)</span>', b, re.S)
        me = re.search(r'<span class="measure">(.*?)</span>', b, re.S)
        res.append({"nom": _texte(nom.group(1)), "prix": _prix(_texte(prix_txt)),
                    "barre": _prix(_texte(barre.group(1))) if barre else None,
                    "mesure": _texte(me.group(1)) if me else "", "stock_txt": _texte(st.group(1)) if st else "",
                    "commandable": "prod_qty" in b})
    if res:
        return res
    # Article simple (sans déclinaison) : prix dans itemprop="price", champ de quantité de la fiche
    pr = re.search(r'itemprop="price" content="([\d.]+)"', page)
    if pr:
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
        reco = re.search(r'<div class="price">\s*<span class="recommended">([^<]*)</span>', page)
        prix = round(float(pr.group(1)), 2)
        barre = _prix(_texte(reco.group(1))) if reco else None
        return [{"nom": _texte(h1.group(1)) if h1 else "", "prix": prix, "barre": barre, "mesure": "",
                 "stock_txt": "", "commandable": 'id="article_order_form_quantity"' in page}]
    m = re.search(r"var results = \{ articles: (\[.*?\]) \};", page, re.S)
    try:
        articles = json.loads(m.group(1)) if m else []
    except ValueError:
        articles = []
    for a in articles:
        prix = a.get("unit_price") or a.get("price")
        reco = a.get("recommended_price") or 0
        res.append({"nom": _texte(a.get("title") or a.get("description")), "prix": round(float(prix), 2) if prix else None,
                    "barre": round(float(reco), 2) if prix and reco > prix else None, "mesure": a.get("measure") or "",
                    "stock_txt": "", "commandable": not a.get("cart_disabled") and not a.get("hide_price"),
                    "url": a.get("permalink")})
    return res


# Titres sans nom de variété, ou nom qui n'en est pas un (« Prunier 'Selection' », « Noyer de semi », « Kiwi baie mâle »)
PAS_VARIETE = re.compile(r"(?i)\b(?:s[ée]lection|semis?|seedling|m[âa]le|femelle|tubercules?|plantes?|baie|phoenicolasius)\b")


def variete_sans_guillemets(titre, noms_formats, noms_communs):
    """Variété que cultivar_cite ne voit pas (26/12/2026) : guillemets oubliés ou d'un autre signe dans le titre (« Poirier Black
    Worcester' », « Groseillier à Maquereau Hinnonmäki Gul'' », « Poirier ´Calebasse de Tirlemont´ », « Vigne Nero »). Le nom
    commun est ôté du titre ; le reste n'est retenu que si le nom d'un format le cite aussi, sinon vide."""
    reste = None
    for n in sorted(noms_communs, key=len, reverse=True):
        reste = M._apres(re.sub(r"['‘’´`\"“”]+", " ", titre), n)
        if reste:
            break
    reste = (reste or "").strip(" -–")
    if not reste or not reste[0].isupper() or len(reste) > 40 or re.search(r"[\\()/]", reste) or PAS_VARIETE.search(reste):
        return ""
    premier = M.norm(reste).split()[0]
    return reste if any(M.contient(M.norm(f), premier) for f in noms_formats) else ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("aatreeshop", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.pages = {}  # adresse -> HTML (une fiche sert à plusieurs plantes : cerisier / griottier…)

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        xml = self.http.get(SITEMAP).text
        vus, self.catalogue = set(), []
        for url in re.findall(r"<loc>([^<]+)</loc>", xml):
            m = re.match(re.escape(BASE) + r"/fr/([^/]+)/.*?([^/]*)/a-(\d+)-\d+$", url)
            if not m or m.group(1) in RUBRIQUES_EXCLUES or m.group(3) in vus:
                continue
            slug = m.group(2)
            for motif, latins in PAR_ADRESSE:
                if re.search(motif, slug):
                    vus.add(m.group(3))
                    self.catalogue.append({"url": url, "slug": slug, "latins": latins})
                    break
            else:
                log.info("Aatreeshop : espèce inconnue pour %s", url)
        log.info("Aatreeshop : %d produits retenus (sitemap)", len(self.catalogue))
        return self.catalogue

    def _page(self, url):
        if url not in self.pages:
            self.pages[url] = self.http.get(url).text
        return self.pages[url]

    @staticmethod
    def espece(c, titre, latin_page):
        """Espèce retenue pour le produit (None : autre espèce, hors BDD) et note éventuelle."""
        texte = f"{titre} {c['slug']}".lower()
        for motif, lat in MOTS:
            if re.search(motif, texte):
                return lat, ""
        if latin_page:
            lp = LATIN_ADMIS.get(_n(latin_page), latin_page)
            for lat in c["latins"]:
                if _n(lat) == _n(lp) or _n(lp) in _n(lat):
                    note = f"Fiche : {latin_page}" if _n(lp) != _n(latin_page) else ""
                    return lat, note
            g, _, e = _n(latin_page).partition(" ")
            for lat in c["latins"]:  # faute de frappe du site : « Rubus fruticose », « Vaccimium corymbosum »
                lg, _, le = _n(lat).partition(" ")
                if M._distance(g, lg) <= 1 and M._distance(e, le.split(" ")[-1]) <= 2:
                    return lat, f"Fiche : {latin_page}"
            if latin_page.split()[0] == c["latins"][0].split()[0]:
                return None, f"Autre espèce sur la fiche : {latin_page}"
        return c["latins"][0], ""

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        latins = {_n(n) for n in M.noms_latins(plante)}
        try:
            cands = [c for c in self._catalogue() if any(_n(l) in latins for l in c["latins"])]
        except InterditParRobots:
            return [], [(SITEMAP, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for c in cands[: config.MAX_FICHES_PAR_PLANTE]:
            try:
                page = self._page(c["url"])
            except InterditParRobots:
                anomalies.append((c["url"], "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((c["url"], f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
            titre = _texte(h1.group(1)) if h1 else c["slug"].replace("-", " ")
            lat, note = self.espece(c, titre, latin_de_page(page))
            if lat is None or _n(lat) not in latins:
                if lat is None and note and len(c["latins"]) == 1:
                    anomalies.append((c["url"], f"« {titre} » écarté : {note}"))
                continue
            o, a = self._analyser(plante, c, titre, page, note, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, c, titre, page, note_latin, aujourdhui):
        url = c["url"]
        notes_page = [note_latin] if note_latin else []
        if not latin_de_page(page):
            notes_page.append("Nom latin absent de la fiche ; espèce déduite du nom")
        variete = M.variete_fiches(plante, titre) or ""
        if not variete:
            cite = M.cultivar_cite(titre)
            if cite:
                variete = cite
                notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if not variete:
            variete = variete_sans_guillemets(titre, [d["nom"] for d in declinaisons(page)], [plante.nom_commun] + plante.autres_noms)
            if variete:
                notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if variete and M.norm(variete) != M.norm(titre):
            notes_page.append(f"Nom sur le site : « {titre} »")
        if re.search(r"(?i)nectarin", titre + " " + c["slug"]):
            notes_page.append("Nectarine")
        if re.search(r"(?i)\bm[âa]le\b|m-le$", titre + " " + c["slug"]):
            notes_page.append("Plant mâle")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        variete_col = variete or "Espèce type"

        decl = declinaisons(page)
        if not decl:
            if "article_order_form_variant_children" in page and 'itemprop="price"' not in page:
                return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                              aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucun format en vente sur la fiche"]),
                              nom_latin, "")], []
            return [], [(url, f"Aucune déclinaison lisible sur « {titre} »")]
        lignes, greffes = [], []
        for d in decl:
            if not d["prix"]:
                continue
            nom = d["nom"]
            notes = list(notes_page) + [f"Format : {nom}"]
            cont = contenant(nom)
            if cont == "Racines nues":
                notes.append("Racines nues (déduit : pas de conteneur indiqué)")
            f = forme(re.sub(r"(?i)\(ou basse-tige\)", "", nom))
            age = re.search(r"(\d)\s*-?\s*(?:ans?|jr)(?:\b|(?=en\b))", nom, re.I)   # « 3 jr. » (jaar)
            if f:
                notes.append(f"Forme : {f}" + (f", {age.group(1)} an{'s' if age.group(1) != '1' else ''}" if age else ""))
            pg = porte_greffe(nom)
            if pg:
                notes.append(f"Porte-greffe : {pg}")
            n = lot_de(nom)
            if n:
                notes.append(f"lot de {n}")
            if d["barre"] and d["barre"] > d["prix"] + 0.005:
                notes.append(f"Promotion (prix barré {prix_fr(d['barre'])} €)")
            if d["stock_txt"] and not re.match(r"(?i)disponible d[èe]s maintenant", d["stock_txt"]):
                notes.append(f"Stock : {d['stock_txt']}")
            port = PORT + (SUPPLEMENT if d["prix"] < MINIMUM else 0)
            if d["prix"] < MINIMUM:
                notes.append("Commande de moins de 50 € : supplément de 10 € compris dans le port")
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, d.get("url") or url, prix_fr(d["prix"]), "EUR",
                      cont, "En stock" if d["commandable"] else "Rupture", prix_fr(port), aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, hauteur_de(nom, d["mesure"]) or f or "")
            o.tri = d["prix"]
            lignes.append(o)
            greffes.append((o, pg, age.group(1) if age else ""))
        distinguer_greffes(greffes)
        en_stock = sorted((o for o in lignes if o.disponibilite == "En stock"), key=lambda o: o.tri)
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucune déclinaison en stock"]),
                          nom_latin, "")], []
        return en_stock[: config.MAX_LIGNES_PAR_PRODUIT], []
