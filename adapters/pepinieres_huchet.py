"""Adaptateur Pépinières Huchet (https://www.pepinieres-huchet.com, plateforme « Startup », Gennes-sur-Seiche, Ille-et-Vilaine).

Méthode : le catalogue vient du sitemap public (/sitemap-4-google.xml, environ 2 770 fiches « /<rayon>/<id>-<slug>.html »),
mis en cache 7 jours dans cache/. Le slug cite presque toujours le nom latin (« 17408-acer-palmatum-dissectum-crimson-queen- »).
Une fiche est candidate si son slug contient un nom latin de la BDD (ou le genre et une variété de l'onglet Fiches).
Chaque fiche candidate est ouverte une seule fois : <h1> « ACER palmatum dissectum 'Crimson queen' <span>nom commun</span> » ;
déclinaisons dans <label class="bigradio"> : conditionnement (« Pot 4L », « Pot 7.5L », « Godet », « Racines nues »…),
prix TTC (tarifUnitaire), hauteur (<p class="dim">20/30cm</p>), stock (« Indisponible » = rupture, sinon « Disponible… »).
Le panier est interdit par robots.txt (/*addtocart*, /*viewcart*) : il n'est jamais ouvert.
Frais de port : non publiés, « facturés au prix réel » et calculés au panier (page /guide-de-vos-achats/livraison/, 20/12/2026) ;
retrait gratuit à Gennes-sur-Seiche et Montauban-de-Bretagne. Voir Remarques de la BDD (test de panier par Ugo).
"""
import html
import json
import logging
import os
import re
import time

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, lot, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Pépinières Huchet"
MISE_EN_SERVICE = "rodage"
PREFIXE = "HUC"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.pepinieres-huchet.com"
SITEMAP = BASE + "/sitemap-4-google.xml"
CACHE = os.path.join("cache", "index_huc_sitemap.json")
CACHE_JOURS = 7
CARTE = re.compile(r'<label\s+class="bigradio[^"]*">(.*?)</label>', re.S)


def note_format_sans_contenant(lib):
    """Note d'un format sans contenant : « Bonsai » (olivier-bonsaï en bac, 261 à 1 674 €) et « Plateau » sont des
    formats connus, mais ce ne sont pas des plants ordinaires : seule la note les distingue (pas de nouvelle valeur de
    colonne ; la catégorie « Bonsaï et topiaires » sera décidée plus tard)."""
    n = re.sub(r"[^a-z]", "", M.norm(lib or ""))
    if n in ("bonsai", "plateau"):
        return f"Format « {lib} » (bonsaï ou plateau, pas un plant ordinaire)"
    return f"Format non reconnu : « {lib} »"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _nombre(x):
    m = re.search(r"\d[\d\s.]*(?:,\d+)?", (x or "").replace("\xa0", " "))
    if not m:
        return None
    try:
        return float(m.group(0).replace(" ", "").replace(".", "").replace(",", "."))
    except ValueError:
        return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieres_huchet", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        if os.path.exists(CACHE) and time.time() - os.path.getmtime(CACHE) < CACHE_JOURS * 86400:
            with open(CACHE, encoding="utf-8") as fh:
                self.catalogue = json.load(fh)
            return self.catalogue
        t = self.http.get(SITEMAP).text
        self.catalogue = []
        for loc in re.findall(r"<loc>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</loc>", t, re.S):
            loc = loc.strip()
            if re.search(r"/\d+-[^/]+\.html$", loc):
                self.catalogue.append({"url": loc, "titre": ""})
        log.info("Huchet : %d fiches dans le sitemap", len(self.catalogue))
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as fh:
            json.dump(self.catalogue, fh, ensure_ascii=False)
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["titre"], p["url"])]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    @staticmethod
    def _lire(t):
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        nom = _texte(re.sub(r"<span>.*?</span>", "", h1.group(1), flags=re.S)) if h1 else ""
        commun = re.search(r"<h1[^>]*>.*?<span>(.*?)</span>", t, re.S)
        decls = []
        for corps in CARTE.findall(t):
            cond = re.search(r'class="condi">(.*?)</span>', corps, re.S)
            prix = re.search(r'class="tarifUnitaire">(.*?)</span>', corps, re.S)
            dim = re.search(r'class="dim">(.*?)</p>', corps, re.S)
            degr = re.search(r'tarifDegressif">\s*Tarif\s*([^<:]*):\s*<span class="tarif">(.*?)</span>', corps, re.S)
            stock = re.search(r'<div class="stock([^"]*)">(.*?)</div>', corps, re.S)
            ind = bool(stock) and ("no" in stock.group(1).split() or "indisponible" in stock.group(2).lower())
            decls.append({"cond": _texte(cond.group(1)) if cond else "", "dim": _texte(dim.group(1)) if dim else "",
                          "prix": _nombre(_texte(prix.group(1))) if prix else None, "dispo": not ind,
                          "stock": _texte(stock.group(2)) if stock else "",
                          "degr": f"Tarif {_texte(degr.group(1))}: {_texte(degr.group(2))}" if degr else ""})
        return {"nom": nom, "commun": _texte(commun.group(1)) if commun else "", "decls": decls,
                "retiree": not h1}

    def _fiche(self, url):
        if url not in self.fiches:
            self.fiches[url] = self._lire(self.http.get(url.split("?")[0].split("#")[0]).text)
        return self.fiches[url]

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            url = p["url"]
            try:
                fiche = self._fiche(url)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                if getattr(getattr(e, "response", None), "status_code", None) == 404:
                    anomalies.append((url, "Fiche retirée du site (404, encore dans le sitemap)"))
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
            return [], [(url, "Fiche sans titre (retirée ?)")]
        titre = fiche["nom"] or url
        slug = re.sub(r"^\d+-", "", url.rsplit("/", 1)[-1][:-5]).replace("-", " ").strip()
        notes_page = []
        if M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif M.latin_sur_fiche(plante, [slug], url=url, titre=titre):
            notes_page.append(f"Nom latin absent du titre (« {titre} ») ; lu dans l'adresse de la fiche")
        else:
            approche = M.latin_approche(plante, [titre, slug])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.norm(titre).split()[:1] == [M.norm(plante.genre)] and M.variete_fiches(plante, titre):
                notes_page.append(f"Espèce absente de la fiche (« {titre} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        autre = M.autre_espece(plante, f"{titre} {slug}")
        if autre:
            return [], [(url, f"Autre espèce (« {titre} ») : {plante.genre} {autre}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, slug)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for d in fiche["decls"]:
            if not d["prix"]:
                continue
            notes = list(notes_page)
            lib = d["cond"]
            cont = contenant(lib)
            nb = lot(lib)
            if nb:
                notes.append(f"lot de {nb}")
            if d.get("degr"):
                notes.append(d["degr"])
            if not cont:
                notes.append(note_format_sans_contenant(lib))
            h = ", ".join(x for x in [forme(lib), hauteur(d["dim"]) or (d["dim"] if re.search(r"\d", d["dim"]) else "")] if x)
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(d["prix"]),
                      "EUR", cont or "", "En stock" if d["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h)
            o.tri = taille_contenant(cont) * 1000 + float(d["prix"] or 0)
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
