"""Adaptateur Georges Delbard (https://www.georgesdelbard.com, pépiniériste-obtenteur, Allier ; boutique « Epicure »).

Périmètre : la catégorie « Fruitiers » (/store/catalogue/fruitiers) : ≈ 365 produits sur une seule page (pas de
pagination), dont ≈ 60 « Collection … » (assortiments de plusieurs variétés), une carte cadeau, des engrais, une
formation : écartés d'office (EXCLUS). robots.txt sans Crawl-delay ; sitemap.xml déclaré mais non utilisé (la page de
catégorie suffit). Pas de JSON-LD. La liste des fiches est mise en cache 7 jours, ainsi que les données de chaque fiche.
Nom latin : tableau des caractéristiques de la fiche, lignes « Genre » et « Espèce » (« Malus » / « domestica ») ;
l'espèce manque parfois (fraisiers : « Fragaria » seul) : la description (balise og:description) cite souvent
le nom complet (« Ribes nigrum ‘Chereshneva’ »).
Formats : blocs « forme-item » (forme « Fuseau », « Demi-tige 6/8 », « Touffe 3/5 branches », conditionnement
« Racines nues », « Conteneur 12 L », « Racines nues - Lot de 20 ») ; prix et stock lus dans l'objet JavaScript
`var product = {"skus": {id: {"price", "hors_stock", "qty"}}}` (le prix n'est pas toujours écrit dans la page).
Expédition (CGV article 6.3 et FAQ, lues le 12/12/2026) : 15 € si la commande comprend un arbre fruitier, 9 € pour
des petits fruits seuls ; bandeau du site « Livraison offerte dès 150 € d'achat » (France métropolitaine hors Corse).
"""
import datetime as dt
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

NOM = "Georges Delbard"
PREFIXE = "GDL"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.georgesdelbard.com"
CATEGORIES = [BASE + "/store/catalogue/fruitiers"]
DUREE_CACHE_JOURS = 7
EXCLUS = re.compile(r"^(collection|carte cadeau|engrais|formation|treillage)\b", re.I)
SEUIL_GRATUITE = 150.0
PORT_ARBRE, PORT_PETITS_FRUITS = 15.0, 9.0
GENRES_PETITS_FRUITS = {"ribes", "rubus", "fragaria", "vaccinium", "lonicera", "lycium", "vitis"}
NOTE_PORT = "port 15 € avec un arbre fruitier, 9 € petits fruits seuls ; offert dès 150 € (France métropolitaine)"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _skus(page):
    """Objet JavaScript `var product = {...}` : {id: {"price", "hors_stock", "qty"}}."""
    i = page.find("var product=")
    if i < 0:
        i = page.find("var product =")
    if i < 0:
        return {}
    try:
        obj, _ = json.JSONDecoder().raw_decode(page[page.index("{", i):])
        return obj.get("skus") or {}
    except ValueError:
        return {}


def lire_fiche(page):
    """Données utiles d'une fiche : titre, genre, espèce, description, rayon (fil d'Ariane), formats."""
    titre = _texte((re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S) or [None, ""])[1])
    attributs = {_texte(a): _texte(b) for a, b in re.findall(
        r'<div class="attribute-item-name">(.*?)</div>\s*<div class="attribute-item-value">(.*?)</div>', page, re.S)}
    desc = _texte((re.search(r'<meta property="og:description" content="([^"]*)"', page) or [None, ""])[1])
    ariane = re.findall(r'itemprop="item" href="([^"]+)"', page)
    skus = _skus(page)
    formats = []
    for bloc in re.split(r'(?=<div class="forme-item)', page)[1:]:
        bloc = bloc[:8000]
        g = lambda p: (re.search(p, bloc, re.S) or [None, ""])[1]
        ident = g(r'<div class="forme-item[^"]*" data-id="(\d+)"')
        s = skus.get(ident, {})
        prix = s.get("price")
        if prix is None:
            m = re.search(r"([\d.]+)\s*€", _texte(g(r'class="price-zone-holder">(.*?)</div>')))
            prix = float(m.group(1)) if m else None
        en_stock = "forme-stock-val-Oui" in bloc if not s else not s.get("hors_stock") and "forme-stock-val-Non" not in bloc
        formats.append({"id": ident, "forme": _texte(g(r'class="forme-label">(.*?)</span>')),
                        "conditionnement": _texte(g(r'class="conditionnement-label[^"]*">(.*?)</span>')),
                        "detail": _texte(g(r'<div class="infos-bulle">\s*<strong>(.*?)</strong>')),
                        "prix": prix, "en_stock": bool(en_stock)})
    return {"titre": titre, "genre": attributs.get("Genre", ""), "espece": attributs.get("Espèce", ""),
            "variete": attributs.get("Variété", ""), "description": desc[:600], "ariane": ariane, "formats": formats}


def _port(prix, petits_fruits):
    if prix is None:
        return ""
    if prix >= SEUIL_GRATUITE:
        return "0,00"
    return prix_fr(PORT_PETITS_FRUITS if petits_fruits else PORT_ARBRE)


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("georgesdelbard", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.fiches = None
        self.f_cache = os.path.join(config.DOSSIER_CACHE, "fiches_gdl.json")
        self.cache = {}
        if os.path.exists(self.f_cache):
            with open(self.f_cache, encoding="utf-8") as fh:
                limite = (dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)).isoformat()
                self.cache = {u: d for u, d in json.load(fh).items() if d.get("lu_le", "") >= limite}

    # ---------- index (page de catégorie) ----------
    def _index(self):
        if self.fiches is not None:
            return self.fiches
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        f = os.path.join(config.DOSSIER_CACHE, "index_gdl.json")
        if os.path.exists(f):
            with open(f, encoding="utf-8") as fh:
                d = json.load(fh)
            if d.get("lu_le", "") >= (dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)).isoformat() \
                    and d.get("categories") == CATEGORIES:
                self.fiches = d["fiches"]
                log.info("Index lu depuis le cache %s (%d fiches)", f, len(self.fiches))
                return self.fiches
        fiches, vus = [], set()
        for cat in CATEGORIES:
            page = self.http.get(cat).text
            for url, nom in re.findall(r'class="product_desc" href="([^"]+)">(.*?)</a>', page, re.S):
                nom = _texte(nom)
                if url in vus or EXCLUS.search(nom):
                    continue
                vus.add(url)
                fiches.append({"url": url, "nom": nom})
        with open(f, "w", encoding="utf-8") as fh:
            json.dump({"lu_le": dt.date.today().isoformat(), "categories": CATEGORIES, "fiches": fiches}, fh,
                      ensure_ascii=False)
        log.info("Index du catalogue : %d fiches", len(fiches))
        self.fiches = fiches
        return fiches

    def candidats(self, plante):
        """Nom commun ou autre nom dans le nom du produit, genre ou nom latin dans le nom ou l'adresse, ou même début
        de mot (6 lettres) que le nom commun (« Groseillier » / « Groseillier-raisin » : écarté ensuite par l'espèce)."""
        noms = [plante.nom_commun] + plante.autres_noms
        prefixes = {M.norm(n).split()[0][:6] for n in noms if M.norm(n) and len(M.norm(n).split()[0]) >= 6}
        res = []
        for p in self._index():
            tn = M.norm(p["nom"] + " " + p["url"].rsplit("/", 1)[-1].replace("-", " "))
            premier = (M.norm(p["nom"]).split() or [""])[0]
            if M.candidat_nom_commun(plante, p["nom"]) or M.contient(tn, plante.genre) \
                    or any(M.contient(tn, n) for n in M.noms_latins(plante)) or premier[:6] in prefixes:
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def _fiche(self, url):
        if url not in self.cache:
            d = lire_fiche(self.http.get(url).text)
            d["lu_le"] = dt.date.today().isoformat()
            self.cache[url] = d
            with open(self.f_cache, "w", encoding="utf-8") as fh:
                json.dump(self.cache, fh, ensure_ascii=False)
        return self.cache[url]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            o, a = self._analyser(plante, p["url"], aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, desc):
        """Variété : celle de l'onglet Fiches citée, sinon ce qui suit le nom commun dans le titre
        (« Pommier Reinette De Brive » -> « Reinette De Brive », ® retiré), sinon le cultivar cité entre
        guillemets dans la description."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        v, connue = M.variete_du_titre(plante, titre)
        if not v and connue:
            mots = titre.split()
            if len(mots) > 1 and not M.candidat_nom_commun(plante, titre):  # « Kiwaï Issaï », « Pluot Flavor King »
                v, connue = " ".join(mots[1:]), False
        if not v:
            c = M.cultivar_cite(desc)
            if c:
                v2 = M.variete_fiches(plante, c)
                return (v2, True) if v2 else (c, False)
        v = re.sub(r"\(.*?\)|[®™]", " ", v or "")
        v = re.sub(r"\s+", " ", v).strip(" -/'\"‘’")
        v2 = M.variete_fiches(plante, v) if v else None
        return (v2, True) if v2 else (v, connue and not v)

    def _analyser(self, plante, url, aujourdhui):
        d = self._fiche(url)
        titre, desc = d["titre"], d["description"]
        latin = f"{d['genre']} {d['espece'].lower()}".strip()
        textes = [latin, titre]
        notes_page = []
        if M.latin_sur_fiche(plante, textes, url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif M.latin_sur_fiche(plante, [desc]) and not (d["espece"] and M.autre_espece(plante, latin)):
            notes_page.append("Nom latin lu dans la description (tableau de la fiche : "
                              f"« {latin or 'vide'} »)")
        else:
            approche = M.latin_approche(plante, [latin])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif not M.contient(M.norm(latin), plante.genre):
                return [], []  # autre genre (pré-sélection par nom commun trop large) : écarté sans anomalie
            elif d["espece"]:
                if M.autre_espece(plante, latin) or not M.variete_fiches(plante, titre):
                    return [], []  # autre espèce du même genre (groseillier / cassissier) : écartée
                notes_page.append(f"Fiche : « {latin} » ; rapproché par la variété de l'onglet Fiches")
            elif M.candidat_nom_commun(plante, titre) or M.variete_fiches(plante, titre):
                notes_page.append(f"Espèce absente de la fiche (genre « {d['genre']} » seul) ; "
                                  "rapproché par le nom commun")
            else:
                return [], [(url, f"Fiche « {titre} » : genre {d['genre']} sans espèce, {plante.nom_latin} non vérifié")]
        bio = re.search(r"\bagriculture biologique\b", titre, re.I)
        if bio:
            titre = re.sub(r"\s*agriculture biologique\b", "", titre, flags=re.I).strip()
            notes_page.append("Agriculture biologique (AB)")
        variete, connue = self._variete(plante, titre, desc)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        petits_fruits = any("/petits-fruits" in a for a in d["ariane"]) or M.norm(d["genre"]) in GENRES_PETITS_FRUITS

        lignes = []
        for f in d["formats"]:
            cond = f["conditionnement"]
            cont = contenant(re.sub(r"(?i)conteneur", "Pot", cond))
            notes = list(notes_page)
            lot = re.search(r"lot de (\d+)", cond, re.I)
            if lot:
                notes.append(f"lot de {lot.group(1)}")
            if f["detail"] and M.norm(f["detail"]) != M.norm(f["forme"]):
                notes.append(f"Format : {f['detail'][:150]}")
            if not cont:
                notes.append(f"Format non reconnu (« {cond or f['forme']} »)")
            notes.append(NOTE_PORT)
            forme = f["forme"] if M.norm(f["forme"]) not in (M.norm(d["titre"]), M.norm(titre), "la plante") else ""
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url,
                      prix_fr(f["prix"]) if f["prix"] is not None else "", "EUR", cont,
                      "En stock" if f["en_stock"] else "Rupture", _port(f["prix"], petits_fruits), aujourdhui, "",
                      "À vérifier", " ; ".join(notes), nom_latin, forme)
            o.tri = taille_contenant(cont) * 1000 + float(f["prix"] or 0) / 1000
            lignes.append(o)
        if not lignes:
            return [], [(url, f"Fiche « {titre} » : aucun format lu")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock" and o.prix]
        if not en_stock:
            o = lignes[0]
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", o.contenant,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, o.hauteur_forme)], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
