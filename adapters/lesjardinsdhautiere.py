"""Adaptateur Les Jardins d'Hautière (https://www.lesjardinsdhautiere.com, PrestaShop, Festubert, Pas-de-Calais).

Méthode : ni sitemap (404) ni recherche (« controller=search » et « ?search_query= » interdits par robots.txt).
Le catalogue vient des pages de catégories de plantes (/8-vivaces?page=2 …, 48 cartes par page, « ?page= » n'est pas
interdit) : une carte donne l'identifiant, l'adresse, le titre « Nom commun - Nom latin 'Variété' », la référence et le
prix TTC. Index mis en cache 7 jours dans cache/ (environ 60 pages à parcourir).
Une fiche est candidate si son titre ou son adresse contient un nom latin de la BDD (ou le genre et une variété de
l'onglet Fiches) ; chaque fiche candidate est ouverte une fois : JSON-LD Product (prix, disponibilité) et attribut
data-product (caractéristiques « Contenant » = « Godet 9cm », « Hauteur adulte »). Un seul format par fiche.
Prix : toutes taxes comprises (CGV). Frais de port : par poids et transporteur, publiés en images sur
/content/1-frais-de-port (voir data/frais_port.csv) ; le panier est interdit par robots.txt, donc non testé.
"""
import html
import json
import logging
import os
import re
import time

import config
from core import matching as M
from core.formatting import Offre, contenant, prix_fr, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Les Jardins d'Hautière"
MISE_EN_SERVICE = "essai"
PREFIXE = "JDH"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.lesjardinsdhautiere.com"
# Catégories de plantes (hors matériel, lots, mélanges et « bonnes affaires », qui doublonnent les autres)
CATEGORIES = [("6", "arbustes"), ("7", "grimpantes"), ("8", "vivaces"), ("9", "aromatiques"), ("10", "couvre-sols"),
              ("12", "aquatiques"), ("13", "graminees"), ("16", "fougeres"), ("35", "bulbes"), ("94", "fruitiers"),
              ("95", "bambous"), ("97", "racines-nues"), ("110", "aromatiques"), ("113", "legumes"),
              ("116", "fleurs-vivaces"), ("119", "melliferes"), ("121", "fleurs-annuelles")]
CACHE = os.path.join("cache", "index_jdh_catalogue.json")
CACHE_JOURS = 7
MAX_PAGES = 40
CARTE = re.compile(r'<article\s+class="product-miniature[^>]*data-id-product="(\d+)"(.*?)</article>', re.S)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lesjardinsdhautiere", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _lire_cartes(self, t):
        res = []
        for pid, corps in CARTE.findall(t):
            lien = re.search(r'class="[^"]*product-title">\s*<a href="([^"]+)">(.*?)</a>', corps, re.S)
            if not lien:
                continue
            prix = re.search(r'class="product-price"\s+content="([\d.]+)"', corps)
            ref = re.search(r'class="product-reference[^>]*>\s*<a[^>]*>(.*?)</a>', corps, re.S)
            res.append({"id": pid, "url": lien.group(1), "titre": _texte(lien.group(2)),
                        "ref": _texte(ref.group(1)) if ref else "", "prix": float(prix.group(1)) if prix else None})
        return res

    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        if os.path.exists(CACHE) and time.time() - os.path.getmtime(CACHE) < CACHE_JOURS * 86400:
            with open(CACHE, encoding="utf-8") as fh:
                self.catalogue = json.load(fh)
            return self.catalogue
        vus = {}
        for cid, slug in CATEGORIES:
            for page in range(1, MAX_PAGES + 1):
                url = f"{BASE}/{cid}-{slug}" + (f"?page={page}" if page > 1 else "")
                t = self.http.get(url).text
                for c in self._lire_cartes(t):
                    vus.setdefault(c["id"], c)
                if 'rel="next"' not in t:
                    break
        self.catalogue = list(vus.values())
        log.info("Les Jardins d'Hautière : %d fiches dans les catégories", len(self.catalogue))
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as fh:
            json.dump(self.catalogue, fh, ensure_ascii=False)
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["titre"], p["url"])]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    @staticmethod
    def _lire(t, carte):
        retiree = '<body id="product"' not in t
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        data = {}
        m = re.search(r'id="product-details"\s+data-product="([^"]*)"', t)
        if m:
            try:
                data = json.loads(html.unescape(m.group(1)))
            except ValueError:
                data = {}
        ld = {}
        for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
            try:
                d = json.loads(b)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("@type") == "Product":
                ld = d   # le premier : les suivants sont les produits associés
                break
        offre = ld.get("offers") or {}
        if isinstance(offre, list):
            offre = offre[0] if offre else {}
        try:
            prix = float(offre.get("price"))
        except (TypeError, ValueError):
            prix = carte.get("prix")
        dispo = "InStock" in (offre.get("availability") or "")
        if data.get("available_for_order") == "0":
            dispo = False
        carac = {f.get("name"): f.get("value") for f in data.get("features") or []}
        return {"nom": _texte(h1.group(1)) if h1 else carte["titre"], "prix": prix, "dispo": dispo, "carac": carac,
                "declinaisons": str(data.get("cache_default_attribute") or "0") != "0", "retiree": retiree}

    def _fiche(self, carte):
        url = carte["url"]
        if url not in self.fiches:
            self.fiches[url] = self._lire(self.http.get(url.split("?")[0].split("#")[0]).text, carte)
        return self.fiches[url]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for c in self.candidats(plante):
            url = c["url"]
            try:
                fiche = self._fiche(c)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                if getattr(getattr(e, "response", None), "status_code", None) == 404:
                    anomalies.append((url, "Fiche retirée du site (404, encore dans les catégories)"))
                    continue
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, fiche, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, slug):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        titre = re.sub(r"(?i)(^|\s)[x×](?=\s)", " ", titre)
        for n in M.noms_latins(plante):
            if M._apres(titre, re.sub(r"(^|\s)[x×](?=\s)", " ", n)) == "":
                return "", True
        v, connue = M.variete_du_titre(plante, titre)
        if v or M.latin_sur_fiche(plante, [titre]):
            return re.sub(r"[®™]", "", v).strip(" '\"‘’()"), connue or not v
        return M.variete_du_titre(plante, slug)

    def _analyser(self, plante, url, fiche, aujourdhui):
        if fiche.get("retiree"):
            return [], [(url, "Fiche retirée du site (renvoie vers une catégorie, encore dans les catégories)")]
        titre = fiche["nom"] or url
        slug = re.sub(r"^\d+-", "", url.rsplit("/", 1)[-1][:-5]).replace("-", " ")
        notes = []
        if M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif M.latin_sur_fiche(plante, [slug], url=url, titre=titre):
            notes.append(f"Nom latin absent du titre (« {titre} ») ; lu dans l'adresse de la fiche")
        else:
            approche = M.latin_approche(plante, [titre, slug])
            if approche:
                notes.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.norm(titre).split()[:1] == [M.norm(plante.genre)] and M.variete_fiches(plante, titre):
                notes.append(f"Espèce absente de la fiche (« {titre} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        autre = M.autre_espece(plante, f"{titre} {slug}")
        if autre:
            return [], [(url, f"Autre espèce (« {titre} ») : {plante.genre} {autre}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, slug)
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        if fiche["declinaisons"]:
            notes.append("Fiche à déclinaisons : seul le format par défaut est lu")
        if not fiche["prix"]:
            return [], [(url, "Prix absent de la fiche")]
        cont = contenant(fiche["carac"].get("Contenant") or "")
        if not cont:
            notes.append(f"Format non reconnu : « {fiche['carac'].get('Contenant') or 'absent'} »")
        h = fiche["carac"].get("Hauteur adulte")
        o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(fiche["prix"]), "EUR",
                  cont or "", "En stock" if fiche["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                  " ; ".join(notes + ([] if h is None else [f"Hauteur adulte {h}"])), nom_latin, "")
        if not fiche["dispo"]:
            o.prix = ""
        o.tri = taille_contenant(cont) * 1000 + float(fiche["prix"] or 0)
        return [o], []
