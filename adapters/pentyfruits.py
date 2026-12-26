"""Adaptateur Penty Fruits (https://penty-fruits.fr, Shopify, micro-pépinière bretonne d'arbres fruitiers).

Méthode : tout le catalogue (une quarantaine de produits) vient de /products.json (autorisé par robots.txt),
mis en cache 7 jours dans cache/ ; aucune fiche n'est ouverte. Les titres n'ont pas de nom latin :
rapprochement par le nom commun du titre (le nom latin de la description sert seulement à écarter une autre
espèce). Variété entre crochets ou parenthèses (« FIGUIER [DESERT KING] », « MIRABELLIER (BADOUAL) »).
Formats = variantes (« ANTI CHIGNON 1.4L (9x9x20) », « AIR POT 3L »). Écartés : lots de 10 figuiers,
pots vides, « production personnalisée » et fiche d'annonce. Frais de port : au poids, calculés au panier
(page de livraison sans tarif) : voir l'onglet Livraison.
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
from core.formatting import Offre, contenant, prix_fr, repartis, taille_contenant
from core.http import ClientPoli

log = logging.getLogger("scraper")

NOM = "Penty Fruits"
MISE_EN_SERVICE = "auto"
PREFIXE = "PNT"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://penty-fruits.fr"
CATALOGUE = BASE + "/products.json?limit=250&page={n}"
DUREE_CACHE_JOURS = 7
EXCLUS = re.compile(r"^lot de\b|^air[- ]?pot\b|production personnalis|afficher vos", re.I)
VARIETE = re.compile(r"[\[(]\s*([^\])]+?)\s*[\])]|[\"“«]\s*([^\"”»]+?)\s*[\"”»]")
LITRES = re.compile(r"(\d+(?:[.,]\d+)?)\s*l\b", re.I)


def _contenant(t):
    """« ANTI CHIGNON 1.4L (9x9x20) » -> « Pot 1,4 L » (godet haut anti-chignon, volume en litres)."""
    c = contenant(t)
    if c and re.search(r"\d", c):
        return c
    m = LITRES.search(t)
    return f"Pot {m.group(1).replace('.', ',')} L" if m else c


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _en_tete(titre_norm, nom):
    """Nom de la plante dans le titre, mais pas après « de/du/d' » (« Pêcher de vigne » n'est pas une vigne)."""
    n = M.norm(nom)
    return bool(n) and re.search(r"(?<!\bde )(?<!\bdu )(?<!\bd )\b" + re.escape(n) + r"s?\b", titre_norm) is not None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pentyfruits", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None

    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_pnt_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for n in range(1, 50):
            lot = self.http.get(CATALOGUE.format(n=n)).json().get("products") or []
            if not lot:
                break
            for p in lot:
                produits.append({
                    "handle": p["handle"], "titre": _texte(p.get("title")), "texte": _texte(p.get("body_html")),
                    "variantes": [{"titre": v.get("title") or "", "prix": v.get("price"),
                                   "barre": v.get("compare_at_price"), "dispo": bool(v.get("available"))}
                                  for v in p.get("variants") or []],
                })
        f = os.path.join(config.DOSSIER_CACHE, f"index_pnt_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        noms = sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)
        for p in self._index():
            titre = p["titre"]
            if EXCLUS.search(titre):
                continue
            nu = VARIETE.sub(" ", titre)  # le nom de la plante est avant la variété
            tn = M.norm(nu)
            par_latin = any(M.contient(tn, n) for n in M.noms_latins(plante))
            if not (par_latin or any(_en_tete(tn, n) for n in noms)):
                continue
            url = f"{BASE}/products/{p['handle']}"
            if M.autre_espece(plante, f"{titre} {p['texte']}"):
                anomalies.append((url, f"Autre espèce sur la fiche « {titre} » : non relevé"))
                continue
            autre = None if par_latin else M.nom_d_une_autre_fiche(plante, titre)
            if autre:
                anomalies.append((url, f"Autre plante (« {titre} » : nom de la fiche {autre}) : non relevé"))
                continue
            offres += self._analyser(plante, url, p, noms, aujourdhui)
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre):
        m = VARIETE.search(titre)
        if not m:
            return "", True
        v = (m.group(1) or m.group(2)).strip(" '\"‘’“”")
        if v.upper() == v:
            v = v.title()
        connue = M.variete_fiches(plante, v)
        return (connue or v), bool(connue)

    def _analyser(self, plante, url, p, noms, aujourdhui):
        titre = p["titre"]
        notes_page = ["Rapproché par le nom commun (pas de nom latin dans le titre)"]
        variete, connue = self._variete(plante, titre)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if not variete and re.search(r"quetsche|badoual|cosford|teint frais|logonnais", titre, re.I):
            notes_page.append("Variété possible dans le titre : à vérifier")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        lignes = []
        for v in p["variantes"]:
            cont = _contenant(v["titre"])
            notes = list(notes_page)
            if re.search(r"sans le pot", v["titre"], re.I):
                notes.append("Vendu sans le pot")
            if not cont:
                notes.append(f"Format non reconnu : « {v['titre']} »")
            try:
                if v["barre"] and float(v["barre"]) > float(v["prix"]):
                    notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            except (TypeError, ValueError):
                pass
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(v["prix"]), "EUR",
                      cont, "En stock" if v["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")
            o.precision = "vendu sans le pot" if "Vendu sans le pot" in notes else ""
            o.tri = taille_contenant(cont) * 1000 + float(v["prix"] or 0)
            lignes.append(o)
        # Vendu sans le pot (moins cher) : écrit seulement quand un autre format de la page a le même libellé et un autre prix ;
        # ailleurs le libellé, donc l'historique des prix, ne change pas
        jumelles = [o for o in lignes if getattr(o, "precision", "") and any(
            (x.contenant, x.hauteur_forme) == (o.contenant, o.hauteur_forme) and x.prix != o.prix for x in lignes)]
        for o in jumelles:
            o.contenant = ", ".join(x for x in (o.contenant, o.precision) if x)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")]
        garde, _ = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        return garde
