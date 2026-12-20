"""Adaptateur Les Jardins Sereins (https://les-jardins-sereins.fr, site sur mesure Laravel/Livewire, pépinière
d'oliviers et de fruits rouges à Villeneuve, Alpes-de-Haute-Provence).

Méthode : le sitemap public (/sitemap.xml) donne les fiches /produit/<nom>/ (environ 70, mises en cache 7 jours).
Chaque fiche porte un JSON-LD : « Product » (un seul format) ou « ProductGroup » avec « hasVariant » (un format par
déclinaison : « Pot 1 L · 100/120 »), prix TTC de particulier (mode par défaut) et disponibilité schema.org.
Le site ne donne aucun nom latin : l'espèce vient de la catégorie de la fiche (CATEGORIES ci-dessous, lue sur le
fil d'Ariane), la variété du nom de la fiche (« Cassis Titania » -> Titania).
Disponibilité : InStock = « En stock » ; BackOrder = plant en culture, « sur demande » : relevé « Rupture » avec une note
(pas d'achat immédiat).
Particularités : le site est surtout un site de DEVIS (« Ajouter à ma demande », aucun panier avec frais de port) ; les
prix affichés sont indicatifs pour une demande de devis (CGV art. 3), et des prix dégressifs s'appliquent selon les
quantités. Retrait à la pépinière ou sur les foires ; livraison possible seulement sur devis (CGV art. 6) : donc pas de
frais de port publiés. Le mode « Professionnel HT » (POST /prix/) n'est pas utilisé.
robots.txt : seuls /admin, /documents et /livewire sont interdits.
"""
import datetime as dt
import glob
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, hauteur, prix_fr, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Les Jardins Sereins"
MISE_EN_SERVICE = "essai"
PREFIXE = "LJS"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://les-jardins-sereins.fr"
DUREE_CACHE_JOURS = 7

# Catégorie feuille de la fiche (fil d'Ariane) -> nom latin de la BDD
CATEGORIES = {
    "oliviers": "Olea europaea",
    "baie-de-goji": "Lycium barbarum",
    "casseiller": "Ribes × nidigrolaria",
    "cassissier": "Ribes nigrum",
    "framboisier": "Rubus idaeus",
    "groseiller-a-maquereaux": "Ribes uva-crispa",
    "groseiller-grappes": "Ribes rubrum",
    "murier-geant": "Rubus fruticosus",
    "myrtiller": "Vaccinium corymbosum",
    "figuier": "Ficus carica",
    "goyavier-feijoa": "Feijoa sellowiana",
    "grenadier": "Punica granatum",
}
# Fiches dont l'espèce n'est pas celle de la catégorie (hybrides) : non relevées, à voir avec le propriétaire
HYBRIDES = re.compile(r"tayberry|loganberry|boysen", re.I)
# Fiches rangées dans la catégorie « Grenadier » du site alors que ce sont d'autres espèces
AUTRES_ESPECES = re.compile(r"^(?:savonnier|aronia)\b", re.I)
PREFIXE_NOM = re.compile(
    r"^(?:cassis|groseill?(?:i?er|e)s?(?:\s+(?:à|a))?(?:\s+(?:grappes?|maquereaux))?|casseill?e|myrtill(?:i?er|e)?|"
    r"m[uû]res?\s+g[ée]antes?|m[uû]rier(?:\s+g[ée]ant)?|baie\s+de\s+goji|grenadier|figuier|framboisier|"
    r"goyavier(?:\s+feijoa)?|feijoa)\s+", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _lire(page):
    """Fiche -> {nom, categorie, variantes[{size, prix, dispo, sur_demande}]}. Les lignes de déclinaisons du tableau
    de la demande existent sur toutes les fiches ; le JSON-LD Product manque quand le prix est « sur devis »."""
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    feuille = ""
    for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        for slug in re.findall(r"/categorie-produit/(?:[a-z0-9-]+/)*([a-z0-9-]+)/", bloc):
            if slug in CATEGORIES:
                feuille = slug
    variantes = []
    for ligne in re.findall(r"<tr data-variant-row.*?</tr>", page, re.S):
        nom = re.search(r'class="variant-name">(.*?)</span>', ligne, re.S)
        statut = re.search(r'class="stock-status ([^"]*)"', ligne)
        prix = re.search(r"<strong>\s*([\d\s.,]+?)\s*€", ligne)
        classes = (statut.group(1) if statut else "").split()
        variantes.append({
            "size": _texte(nom.group(1)) if nom else "",
            "prix": float(prix.group(1).replace(" ", "").replace(",", ".")) if prix else None,
            "dispo": "is-in-stock" in classes,
            "sur_demande": "is-on-request" in classes})
    return {"nom": _texte(h1.group(1)) if h1 else "", "categorie": feuille, "variantes": variantes}


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lesjardinssereins", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None

    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_ljs_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d fiches)", f, len(self.produits))
                return self.produits
        plan = self.http.get(BASE + "/sitemap.xml").text
        urls = [u.strip() for u in re.findall(r"<loc>(.*?)</loc>", plan) if "/produit/" in u]
        produits = []
        for url in urls:
            try:
                t = self.http.get(url).text
            except InterditParRobots:
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                log.warning("Fiche illisible %s : %s", url, e.__class__.__name__)
                continue
            produits.append({"url": url, **_lire(t)})
        f = os.path.join(config.DOSSIER_CACHE, f"index_ljs_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d fiches (%s)", len(produits), f)
        self.produits = produits
        return produits

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        latins = {M.norm(n) for n in M.noms_latins(plante)}
        for p in self._index():
            if AUTRES_ESPECES.search(p["nom"]):
                continue
            # Goyavier feijoa : la fiche est la catégorie elle-même (pas de niveau au-dessus dans le fil d'Ariane)
            latin = CATEGORIES.get(p["categorie"] or p["url"].rstrip("/").rsplit("/", 1)[-1])
            if not latin or M.norm(latin) not in latins:
                continue
            if HYBRIDES.search(p["nom"]):
                anomalies.append((p["url"], f"Hybride (« {p['nom']} ») : espèce non confirmée, non relevé"))
                continue
            offres += self._analyser(plante, p, aujourdhui)
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, p, aujourdhui):
        nom = p["nom"]
        reste = PREFIXE_NOM.sub("", nom).strip() if p["categorie"] != "oliviers" else nom
        reste = re.sub(r"[®™]", "", reste).strip(" '\"‘’")
        connue = M.variete_fiches(plante, reste) if reste else None
        variete = connue or reste
        if variete and variete.lower() == plante.nom_commun.lower():
            variete = ""
        notes_page = ["Espèce déduite de la catégorie du site (pas de nom latin sur la fiche)",
                      "Prix indicatif (site de devis, prix dégressifs selon la quantité)"]
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        lignes = []
        for v in p["variantes"]:
            notes = list(notes_page)
            lib = v["size"]
            cont = contenant(lib)
            if not cont:
                notes.append(f"Format non reconnu : « {lib} »")
            m = re.search(r"(\d+)\s*/\s*(\d+)\s*$", lib)  # « Pot 3 L · 80/100 » : hauteur en cm (confirmé par la fiche)
            haut = f"{m.group(1)}-{m.group(2)} cm" if m else ""
            if re.search(r"(?i)\bbio\b", lib):
                notes.append("Plant BIO")
            if v["sur_demande"]:
                notes.append("En culture, disponible sur demande (devis)")
            if not v["prix"]:
                notes.append("Prix sur devis (non affiché)")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, p["url"], prix_fr(v["prix"]) if v["prix"] else "",
                      "EUR", cont or "", "En stock" if v["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, haut)
            o.tri = taille_contenant(cont) * 1000 + float(v["prix"] or 0)
            lignes.append(o)
        lignes.sort(key=lambda o: o.tri)
        return lignes
