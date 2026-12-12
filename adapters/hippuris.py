"""Adaptateur Hippuris (https://hippuris.net, pépinière aquatique à Sainte-Catherine (69), WordPress + WooCommerce).

Étude du 12/12/2026 : robots.txt n'interdit que /wp-admin/ ; pas d'API Store WooCommerce ni de sitemap produit
(le sitemap All in One SEO ne liste que les pages). Le catalogue vient de la boutique /shop/ (et /shop/page/N/),
environ 22 fiches : surtout des nénuphars (« Nymphea Colorado »…), le reste des fiches d'attente (« Plante 1 »).
Site vitrine : AUCUN prix affiché (balise price vide, pas de bouton d'achat, « Descriptif bientôt disponible »),
vente sur contact. Chaque fiche rapprochée donne donc une ligne sans prix, « À vérifier », note « Prix non affiché ».
Noms du site : genre écrit « Nymphea » (lu comme Nymphaea) et quelques variétés écrites autrement (NOMS_SITE).
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Hippuris"
PREFIXE = "HIP"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://hippuris.net"
BOUTIQUE = BASE + "/shop/"
MAX_PAGES = 20
NOTE_PRIX = "Prix non affiché (site vitrine, vente sur contact)"
# Orthographe du site -> orthographe BDD (relue le 12/12/2026 sur les fiches)
NOMS_SITE = [
    (r"\bNymphea\b", "Nymphaea"),
    (r"\bVanvisa\b", "Wanvisa"),
    (r"\bElisiana\b", "Ellisiana"),
    (r"\bPygmea[- ]Helvola\b", "Pygmaea Helvola"),
    (r"\bGonnere\b", "Gonnère"),
]


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def nom_corrige(titre):
    t = titre.replace("-Nain", " nain")
    for motif, rempl in NOMS_SITE:
        t = re.sub(motif, rempl, t, flags=re.I)
    return t


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("hippuris", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is None:
            vus = {}
            for n in range(1, MAX_PAGES + 1):
                url = BOUTIQUE if n == 1 else f"{BOUTIQUE}page/{n}/"
                try:
                    t = self.http.get(url).text
                except Exception as e:
                    if getattr(getattr(e, "response", None), "status_code", None) == 404:
                        break
                    raise
                avant = len(vus)
                for lien, titre in re.findall(r'class="shop-item-title-link" href="([^"]+)"\s*title="([^"]*)"', t):
                    vus.setdefault(lien, _texte(titre))
                if len(vus) == avant or f"/shop/page/{n + 1}/" not in t:
                    break
            self.catalogue = [{"url": u, "titre": ti, "nom": nom_corrige(ti)} for u, ti in vus.items()]
            log.info("Hippuris : %d fiches dans la boutique", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["nom"], "")]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            t = self.http.get(url).text
            h1 = re.search(r'<h1[^>]*product_title[^>]*>(.*?)</h1>', t, re.S)
            prix = re.search(r'<p class="price">(.*?)</p>', t, re.S)
            montant = re.search(r"woocommerce-Price-amount[^>]*>.*?([\d\s.,]+)", prix.group(1), re.S) if prix else None
            self.fiches[url] = {
                "nom": _texte(h1.group(1)) if h1 else "",
                "prix": montant.group(1).strip() if montant else "",
                "achetable": "single_add_to_cart_button" in t,
                "categories": re.findall(r"product_cat-([a-z0-9-]+)", t[:t.find("</article")] if "</article" in t else t),
            }
        return self.fiches[url]

    # ---------- relevé ----------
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
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, fiche, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, url, fiche, aujourdhui):
        titre_site = fiche["nom"] or url
        titre = nom_corrige(titre_site)
        notes = []
        variete = M.variete_fiches(plante, titre) or ""
        if M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
            pass
        elif not (variete and M.contient(M.norm(titre), plante.genre)):
            return [], [(url, f"Nom « {titre_site} » différent de {plante.nom_latin}")]
        if titre != titre_site:
            notes.append(f"Nom écrit « {titre_site} » sur la fiche")
        if not variete and re.search(r"(?i)hybrides?", plante.espece):
            return [], [(url, f"« {titre_site} » : variété absente de l'onglet Fiches de {plante.nom_latin}")]
        if fiche["prix"]:
            notes.append(f"Prix lu « {fiche['prix']} € » : site à réétudier (vitrine au 12/12/2026)")
        notes.append(NOTE_PRIX)
        nom_latin = f"{plante.genre} '{variete}'" if variete and re.search(r"(?i)hybrides?", plante.espece) \
            else (f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin)
        return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                      "Rupture", "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin, "")], []
