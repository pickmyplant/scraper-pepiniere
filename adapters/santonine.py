"""Adaptateur Santonine (https://www.santonine.fr, PrestaShop 1.6, pépinière de plantes aquatiques et de berge).

Méthode : pas de sitemap et la recherche est interdite par robots.txt ; le catalogue vient des rubriques de
plantes (aquatiques, nénuphars, émergentes, flottantes, oxygénantes, berge), pages ?p=1..N, nom latin dans le
titre de chaque fiche. Une fiche est candidate si son titre ou son adresse contient un nom latin de la BDD.
Chaque fiche est ouverte : nom (<h1>), prix payé (productPrice), prix barré (productPriceWithoutReduction),
stock (quantityAvailable, allowBuyWhenOutOfStock, libellé « availability_value »).
Format : ligne « Conditionnement » de la fiche technique (« godet de 9 x 9 x 9,5 cm », « Pot de 1 litre »).
Déclinaisons (rares) : non relevées, signalées dans la note.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Santonine"
PREFIXE = "SAN"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.santonine.fr"
RUBRIQUES = ("56-les-aquatiques", "70-les-nenuphars", "91-les-plantes-emergentes", "113-flottantes",
             "114-oxygenantes", "120-les-plantes-de-berge-ou-de-bordure")
EXCLUS = ("cartes-cadeaux", "les-packs", "packs-", "accessoires", "paniers")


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
        dmin, dmax = config.DELAIS_PAR_SITE.get("santonine", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _page(self, rubrique, p, vus):
        url = f"{BASE}/{rubrique}" + (f"?p={p}" if p > 1 else "")
        t = self.http.get(url).text
        for href, titre in re.findall(r'<a class="product-name" href="([^"]+)" title="([^"]*)"', t):
            pid = re.search(r"/(\d+)-[^/]+\.html", href)
            if not pid or pid.group(1) in vus or any(e in href for e in EXCLUS):
                continue
            vus.add(pid.group(1))
            self.catalogue.append({"url": href, "titre": _texte(titre)})
        return max([int(n) for n in re.findall(r'href="/%s\?p=(\d+)"' % re.escape(rubrique), t)] or [1])

    def _catalogue(self):
        if self.catalogue is None:
            self.catalogue, vus = [], set()
            for rub in RUBRIQUES:
                n, p = 1, 1
                while p <= n:
                    n = max(n, self._page(rub, p, vus))
                    p += 1
            log.info("Santonine : %d fiches de plantes dans les rubriques", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["titre"], p["url"])]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            t = self.http.get(url).text
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            cond = re.search(r"<td>\s*Conditionnement\s*</td>\s*<td>(.*?)</td>", t, re.S)
            qte = _num(_var(t, "quantityAvailable"))
            self.fiches[url] = {
                "nom": _texte(h1.group(1)) if h1 else "",
                "prix": _num(_var(t, "productPrice")),
                "barre": _num(_var(t, "productPriceWithoutReduction")),
                "dispo": (qte or 0) > 0 or _var(t, "allowBuyWhenOutOfStock") == "true",
                "declinaisons": _var(t, "productHasAttributes") == "true",
                "statut": _texte((re.search(r'id="availability_value"[^>]*>(.*?)</span>', t, re.S) or [None, ""])[1]),
                "conditionnement": _texte(cond.group(1)) if cond else "",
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
                    anomalies.append((url, "Fiche retirée du site (404)"))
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
    def _format(cond):
        """Contenant à partir de la ligne « Conditionnement » de la fiche technique."""
        m = re.search(r"(?i)godet\D*?(\d+(?:[.,]\d+)?)\s*x\s*(\d+(?:[.,]\d+)?)(?:\s*x\s*(\d+(?:[.,]\d+)?))?\s*cm", cond)
        if m:
            dims = "x".join(g.replace(".", ",") for g in m.groups() if g)
            return f"Godet {dims} cm"
        m = re.search(r"(?i)(?:panier|pot|conteneur)\D*?(\d+(?:[.,]\d+)?)\s*(?:l|litres?)\b", cond)
        if m:
            return f"Pot {m.group(1).replace('.', ',')} L"
        return contenant(cond)

    def _analyser(self, plante, url, fiche, aujourdhui):
        titre = fiche["nom"] or url
        notes = []
        if M.latin_sur_fiche(plante, [titre]):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [titre])
            if approche:
                notes.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(titre), plante.genre) and M.variete_fiches(plante, titre):
                # Nymphaea 'Albatros' pour « Nymphaea Hybrides rustiques » : rapproché par la variété de Fiches
                notes.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            elif M.autre_espece(plante, titre):
                return [], []  # autre espèce du même genre (dans la BDD) : écartée sans anomalie
            else:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        if not fiche["prix"]:
            return [], [(url, "Prix absent de la fiche")]
        if fiche["declinaisons"]:
            notes.append("Fiche à déclinaisons : seul le format par défaut est relevé")
        variete, connue = M.variete_fiches(plante, titre), True
        if not variete:  # cultivar entre guillemets (« Iris pseudacorus 'Berlin Tiger' »), ou « var. bastardii »
            m = re.search(r"(?i)\b(var\.|subsp\.)\s*([a-zà-ÿ-]+)", titre)
            variete = M.cultivar_cite(titre) or (f"{m.group(1).lower()} {m.group(2)}" if m else "")
            connue = not variete
        if variete and not connue:
            notes.append(f"Variété « {variete} » absente de l'onglet Fiches")
        cont = self._format(fiche["conditionnement"])
        if not cont:
            notes.append(f"Conditionnement : « {fiche['conditionnement']} »" if fiche["conditionnement"]
                         else "Format non indiqué")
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
