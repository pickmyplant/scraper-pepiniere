"""Adaptateur Aqua Store (https://www.aqua-store.fr, PrestaShop 1.6, aquariophilie et bassins).

Méthode : la recherche du site est interdite par robots.txt ; le catalogue vient du sitemap public
(/sitemap-fr-with-images.xml : adresse + titres des images), limité aux rubriques de plantes vivantes
(plante-de-bassin, plante-pour-aquarium). Une fiche est candidate si son titre ou son adresse contient un nom
latin de la BDD (ou le genre et une variété de l'onglet Fiches).
Chaque fiche est ouverte : nom (<h1>), prix payé (productPrice), prix barré (productPriceWithoutReduction) et stock
(quantityAvailable, allowBuyWhenOutOfStock) viennent des variables de la page. La balise schema.org
« availability » vaut OutOfStock sur toutes les fiches : elle n'est pas utilisée.
Format : « 5CM » du titre = pot de 5 cm ; « Plante en pot » sans taille = Pot ; « In Vitro » = gobelet in vitro.
Déclinaisons (rares sur les plantes) : non relevées, signalées en anomalie.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Aqua Store"
PREFIXE = "AQS"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.aqua-store.fr"
SITEMAP = BASE + "/sitemap-fr-with-images.xml"
RUBRIQUES = ("plante-de-bassin", "plante-pour-aquarium")


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _var(t, nom):
    m = re.search(r"var %s\s*=\s*'?([^;']*)'?;" % nom, t)
    return m.group(1).strip() if m else None


def _num(x):
    try:
        return round(float(x), 2)
    except (TypeError, ValueError):
        return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("aquastore", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is None:
            t = self.http.get(SITEMAP).text
            self.catalogue = []
            for bloc in re.findall(r"<url>(.*?)</url>", t, re.S):
                loc = re.search(r"<loc>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</loc>", bloc, re.S)
                url = loc.group(1).strip() if loc else ""
                m = re.match(re.escape(BASE) + r"/([^/]+)/\d+-[^/]+\.html$", url)
                if not m or m.group(1) not in RUBRIQUES:
                    continue
                titres = re.findall(r"<image:title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</image:title>", bloc, re.S)
                titre = _texte(re.sub(r"^Image \d+ - ", "", titres[-1])) if titres else ""
                self.catalogue.append({"url": url, "titre": titre})
            log.info("Aqua Store : %d fiches de plantes dans le sitemap", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["titre"], p["url"])]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            t = self.http.get(url).text
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            qte = _num(_var(t, "quantityAvailable"))
            self.fiches[url] = {
                "nom": _texte(h1.group(1)) if h1 else "",
                "prix": _num(_var(t, "productPrice")),
                "barre": _num(_var(t, "productPriceWithoutReduction")),
                "dispo": (qte or 0) > 0 or _var(t, "allowBuyWhenOutOfStock") == "true",
                "declinaisons": _var(t, "productHasAttributes") == "true",
                "statut": _texte((re.search(r'id="availability_value"[^>]*>(.*?)</span>', t, re.S) or [None, ""])[1]),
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

    @staticmethod
    def _format(titre):
        """(contenant, note) à partir du titre de la fiche."""
        m = re.search(r"(?i)\b(\d+(?:[.,]\d+)?)\s*cm\b", titre)
        if re.search(r"(?i)in[ -]?vitro", titre):
            return "Gobelet in vitro", ""
        if m and re.search(r"(?i)\bpot\b|plante aquarium", titre):
            return f"Pot {m.group(1).replace('.', ',')} cm", ""
        c = contenant(titre)
        if c:
            return c, ""
        if re.search(r"(?i)pr[ée]cultiv", titre):
            return "", "Plante précultivée en fibre de coco (pas de pot)"
        return "", "Format non indiqué"

    def _analyser(self, plante, url, fiche, aujourdhui):
        titre = fiche["nom"] or url
        notes = []
        if M.latin_sur_fiche(plante, [titre]):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [titre])
            if not approche:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
            notes.append(f"Nom latin écrit « {approche} » sur la fiche")
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        if not fiche["prix"]:
            return [], [(url, "Prix absent de la fiche")]
        if fiche["declinaisons"]:
            notes.append("Fiche à déclinaisons : seul le format par défaut est relevé")
        variete = M.variete_fiches(plante, titre) or ""
        cont, note = self._format(titre)
        if note:
            notes.append(note)
        nb = lot(titre)
        if nb:
            notes.append(f"lot de {nb}")
        if fiche["barre"] and fiche["barre"] > fiche["prix"] + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(fiche['barre'])} €)")
        if not fiche["dispo"] and fiche["statut"]:
            notes.append(f"Site : « {fiche['statut']} »")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(fiche["prix"]),
                      "EUR", cont, "En stock" if fiche["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")], []
