"""Adaptateur Gammvert (https://www.gammvert.fr), jardineries (site Nuxt), relevé par le Mac de l'utilisatrice.

Le site est protégé par Cloudflare : depuis les serveurs (Claude, GitHub), toutes les pages répondent 403
« Just a moment… » (constaté le 17/11/2026) ; seul robots.txt répond. Il est donc dans la liste MAC
(.github/workflows/actualiser.yml) et relevé par actualiser_mac.yml. Si le Mac est refusé aussi, le relevé s'arrête
proprement (code 2, relevé « Échec ») sans rien contourner.

Écrit sans avoir pu lire une seule fiche : méthode volontairement générale, à ajuster après le premier essai
(journal journaux-mac, anomalies « structure »).
Méthode : la recherche du site est interdite par robots.txt ; les fiches viennent du sitemap public
(https://sitemap.gammvert.fr/index.xml, index de sitemaps, éventuellement compressés). Pré-sélection sur l'adresse
(nom latin, ou genre + variété de l'onglet Fiches, ou nom commun si l'adresse ressemble à une plante en pot) ;
le nom latin est ensuite vérifié sur la fiche (nom, description).
Fiche : JSON-LD schema.org Product (nom, prix, disponibilité, vendeur) ; à défaut, balises meta « product:price ».
Les produits de la place de marché (vendeur autre que Gammvert) sont gardés, avec le vendeur dans Notes.
"""
import datetime as dt
import gzip
import html
import json
import logging
import os
import re
from urllib.parse import urlparse

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, prix_fr, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Gammvert"
PREFIXE = "GAM"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.gammvert.fr"
SITEMAP_INDEX = "https://sitemap.gammvert.fr/index.xml"
# Sitemaps qui ne listent pas des produits (si leur nom le dit)
SITEMAP_HORS_PRODUITS = re.compile(r"categor|categ|page|blog|conseil|magasin|store|marque|brand|article|guide|cms|"
                                   r"editorial|landing|recette|atelier", re.I)
SITEMAP_PRODUITS = re.compile(r"produ|product|catalog|item|article-p|/p[-_.]", re.I)
# Adresses qui ne sont pas des fiches produit
HORS_FICHE = re.compile(r"/(?:es|recherche|panier|mon-compte|vendeurs|conseils?|magasins?|blog|marques?)(?:/|$)")
# Adresse qui ressemble à une plante vendue en pot (pour la recherche par nom commun seulement)
FORMAT_PLANTE = re.compile(r"(^| )(pot|litres?|l|godet|motte|racines? nues?|c\d+|conteneur|baliveau|tige|cepee|"
                           r"touffe|plant|plants|bulbes?|cm)( |$)")


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _slug(url):
    chemin = urlparse(url).path.strip("/")
    s = chemin.rsplit("/", 1)[-1]
    s = re.sub(r"\.html?$", "", s)
    s = re.sub(r"[-_](?:p[-_]?)?\d{4,}$", "", s)   # identifiant numérique en fin d'adresse
    return s.replace("-", " ").replace("_", " ")


def _contenant(nom):
    """« Pot de 3 L », « C10 », « pot Ø 21 cm » -> format de la BDD."""
    n = re.sub(r"[Øø⌀]\s*", "", nom)
    c = contenant(n)
    if c in ("", "Pot", "Conteneur"):
        m = re.search(r"(?:^|[\s-])C\s?(\d+(?:[.,]\d+)?)(?:\s|$|-)", nom)
        if m:
            return f"Conteneur {m.group(1).replace('.', ',')} L"
    return c


def _hauteur(nom):
    m = re.search(r"\bH(?:auteur)?\.?\s?:?\s?([\d.,]+)\s*(?:(?:/|à|-)\s*([\d.,]+)\s*)?(cm|m)\b", nom, re.I)
    if not m:
        m = re.search(r"\b([\d.,]+)\s*(?:/|à|-)\s*([\d.,]+)\s*(cm|m)\b", nom)
    if m:
        return f"{m.group(1)}-{m.group(2)} {m.group(3)}" if m.group(2) else f"{m.group(1)} {m.group(3)}"
    return ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("gammvert", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.http_sm = None   # sitemap sur un autre sous-domaine (son propre robots.txt)
        self.urls = None
        self.pages = {}

    # ---------- sitemap ----------
    def _lire_xml(self, url):
        if self.http_sm is None:
            self.http_sm = ClientPoli("https://sitemap.gammvert.fr", *config.DELAIS_PAR_SITE.get("gammvert", (None, None)))
        r = self.http_sm.get(url) if "sitemap.gammvert.fr" in url else self.http.get(url)
        brut = r.content
        if brut[:2] == b"\x1f\x8b":
            brut = gzip.decompress(brut)
        return brut.decode("utf-8", "replace")

    def _sitemap(self):
        if self.urls is not None:
            return self.urls
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        cache = os.path.join(config.DOSSIER_CACHE, f"sitemap_gam_{dt.date.today():%Y-%m-%d}.json")
        if os.path.exists(cache):
            with open(cache, encoding="utf-8") as f:
                self.urls = json.load(f)
            return self.urls
        urls, a_lire, vus = [], [SITEMAP_INDEX], set()
        while a_lire:
            sm = a_lire.pop(0)
            if sm in vus or len(vus) > 300:
                continue
            vus.add(sm)
            xml = self._lire_xml(sm)
            locs = [html.unescape(u.strip()) for u in re.findall(r"<loc>(.*?)</loc>", xml, re.S)]
            if "<sitemapindex" in xml:
                enfants = [u for u in locs if not SITEMAP_HORS_PRODUITS.search(u.rsplit("/", 1)[-1])]
                produits = [u for u in enfants if SITEMAP_PRODUITS.search(u.rsplit("/", 1)[-1])]
                log.info("Sitemap Gammvert %s : %d sous-sitemap(s), %d retenu(s)", sm, len(locs),
                         len(produits or enfants))
                a_lire += produits or enfants
            else:
                urls += [u for u in locs if u.startswith(BASE) and not HORS_FICHE.search(urlparse(u).path)
                         and urlparse(u).path.strip("/")]
        urls = list(dict.fromkeys(urls))
        log.info("Sitemap Gammvert : %d adresse(s)", len(urls))
        with open(cache, "w", encoding="utf-8") as f:
            json.dump(urls, f)
        self.urls = urls
        return urls

    def candidats(self, plante):
        latin, commun = [], []
        for url in self._sitemap():
            s = _slug(url)
            if M.est_candidat(plante, "", s):
                latin.append(url)
            elif FORMAT_PLANTE.search(M.norm(s)) and M.candidat_nom_commun(plante, s):
                commun.append(url)
        return (latin + commun)[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for url in self.candidats(plante):
            try:
                if url not in self.pages:
                    self.pages[url] = self.http.get(url).text
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, self.pages[url], aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    @staticmethod
    def _jsonld(page):
        produit, ariane = None, []

        def parcourir(d):
            nonlocal produit, ariane
            if isinstance(d, list):
                for x in d:
                    parcourir(x)
            elif isinstance(d, dict):
                t = d.get("@type")
                t = t if isinstance(t, list) else [t]
                if ("Product" in t or "ProductGroup" in t) and produit is None:
                    produit = d
                elif "BreadcrumbList" in t and not ariane:
                    ariane = [_texte(x.get("name") or (x["item"].get("name") if isinstance(x.get("item"), dict) else ""))
                              for x in d.get("itemListElement") or [] if isinstance(x, dict)]
                for k in ("@graph", "mainEntity"):
                    if k in d:
                        parcourir(d[k])

        for b in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
            try:
                parcourir(json.loads(b))
            except ValueError:
                continue
        return produit, ariane

    @staticmethod
    def _meta(page, prop):
        m = re.search(r'<meta[^>]+(?:property|name|itemprop)="%s"[^>]+content="([^"]*)"' % re.escape(prop), page) or \
            re.search(r'<meta[^>]+content="([^"]*)"[^>]+(?:property|name|itemprop)="%s"' % re.escape(prop), page)
        return html.unescape(m.group(1)) if m else ""

    def _variete(self, plante, texte):
        v = M.variete_fiches(plante, texte)
        if v:
            return v, True
        tete = re.split(r"\.\s|\s-\s|,|\s(?:le|en)\s+pot\b|\spot\b|\(", texte, maxsplit=1, flags=re.I)[0]
        for n in M.noms_latins(plante):
            reste = M._apres(tete, n)
            if reste is not None:
                reste = re.sub(r"^(?:f|var|subsp|ssp)\.?\s+", "", reste).strip(" '\"‘’()®")
                if not reste or M.norm(reste) == M.norm(plante.espece):
                    return "", True
                return reste, False
        return "", True

    def _analyser(self, plante, url, page, aujourdhui):
        p, ariane = self._jsonld(page)
        if not p:
            prix = self._meta(page, "product:price:amount") or self._meta(page, "price")
            if not prix:
                return [], [(url, "Structure : pas de données produit (JSON-LD ni meta prix) sur la page")]
            dispo = self._meta(page, "product:availability") or self._meta(page, "availability")
            p = {"name": self._meta(page, "og:title"), "description": self._meta(page, "og:description"),
                 "offers": {"price": prix, "availability": dispo}}
        nom = re.sub(r"(?<=\w)[’'](?=\w)", " ", _texte(p.get("name")))
        if ariane and not any(k in M.norm(" ".join(ariane)) for k in ("plante", "vegetau", "arbre", "arbuste",
                                                                      "fleur", "potager", "verger", "fruitier",
                                                                      "vivace", "haie", "rosier", "bulbe")):
            return [], [(url, f"Hors rayon plantes (« {' > '.join(ariane[1:3])} ») : « {nom} »")]
        description = _texte(p.get("description"))
        textes = [nom, description]
        notes = []
        equiv = M.equivalence_utilisee(plante, textes)
        if equiv:
            notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        if not M.latin_sur_fiche(plante, textes):
            approche = M.latin_approche(plante, textes)
            var = M.variete_fiches(plante, nom)
            if approche:
                notes.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(nom), plante.genre) and var:
                notes.append(f"Espèce absente de la fiche (genre {plante.genre} seul) ; "
                             f"rapproché par la variété {var} de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {nom} » : aucun prix relevé")]
        if M.est_melange(nom):
            notes.append(f"Lot/mélange de la même espèce (« {nom} »)")

        variete, connue = self._variete(plante, nom)
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        offres = p.get("offers") or []
        if isinstance(offres, dict):
            offres = offres.get("offers") or [offres]   # AggregateOffer : offres détaillées si présentes
        if not offres and p.get("hasVariant"):
            offres = [dict(o, name=v.get("name")) for v in p["hasVariant"] if isinstance(v, dict)
                      for o in ([v.get("offers")] if isinstance(v.get("offers"), dict) else v.get("offers") or [])]
        res = []
        for of in offres[: config.MAX_LIGNES_PAR_PRODUIT]:
            if not isinstance(of, dict):
                continue
            n_of = notes[:]
            libelle = _texte(of.get("name")) or nom
            cont = _contenant(libelle) or _contenant(nom)
            haut = _hauteur(libelle) or _hauteur(nom) or forme(nom) or ""
            if not cont:
                n_of.append(f"Format non reconnu : « {libelle} »")
            vendeur = of.get("seller")
            vendeur = _texte(vendeur.get("name") if isinstance(vendeur, dict) else vendeur)
            if vendeur and "gamm" not in M.norm(vendeur):
                n_of.append(f"Vendu par {vendeur} (place de marché Gammvert)")
            prix = of.get("price") or of.get("lowPrice")
            if prix in (None, ""):
                n_of.append("Prix absent de la fiche")
            en_stock = str(of.get("availability", "")).lower().rsplit("/", 1)[-1] in ("instock", "in stock",
                                                                                     "limitedavailability")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url,
                      prix_fr(prix) if en_stock and prix not in (None, "") else "", "EUR", cont,
                      "En stock" if en_stock else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(n_of), nom_latin, haut)
            o.tri = taille_contenant(cont) * 1000 + float(str(prix or 0).replace(",", ".") or 0)
            res.append(o)
        if not res:
            return [], [(url, f"Structure : aucune offre lisible sur la fiche « {nom} »")]
        return res, []
