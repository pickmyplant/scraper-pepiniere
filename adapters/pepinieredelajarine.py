"""Adaptateur Pépinière de la Jarine (https://www.pepinieredelajarine.fr, boutique Socleo, producteur local).

Étude du 20/12/2026 : robots.txt autorise les fiches (interdits : /enl/, /scripts/, /files, /dwr/ ... sans effet ici) ;
catalogue = sitemap.xml (environ 915 fiches « <nom>-p<id>.htm »). Pas de nom latin séparé : le titre mêle nom latin,
nom commun, forme et hauteur (« Viburnum Opulus L. 1753, Viorne Obier, plant de 2 ans. 30/70cm »), d'où un
rapprochement par le slug et le titre. Le prix est dans le HTML de la fiche (« Prix de vente : 6.00 € l'unité »).
Le stock n'est pas publié : l'API interne (/stp/eshop/...) exige une session, elle n'est pas utilisée. Une fiche
dont la mention « Produit commandable » est présente est donc relevée « En stock » avec une note.
Livraison : pas de tarif publié, expédition sur devis (minimum 100 € de commande) ; retrait sur place sinon.
"""
import html
import logging
import re
import urllib.parse

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Pépinière de la Jarine"
MISE_EN_SERVICE = "rodage"
PREFIXE = "JAR"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.pepinieredelajarine.fr"
SITEMAP = BASE + "/sitemap.xml"
FICHE = re.compile(r"-p\d+\.htm$")
LOT = re.compile(r"^(?:lot|pack|collection)\b|\blot de\b", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _format(titre):
    """Contenant, hauteur et forme depuis le titre (« plant de 2 ans. 30/70cm », « pot 30-60cm », « godet »)."""
    cont = contenant(titre)
    m = re.search(r"(?i)\bpot\s*(?:de\s*)?([\d.,]+)\s*(?:l|litres?)\b", titre)
    if m and not cont.startswith("Pot "):
        cont = f"Pot {m.group(1).replace('.', ',')} L"
    if not cont and re.search(r"(?i)\bgodet\b", titre):
        cont = "Godet"
    if not cont and re.search(r"(?i)\bpot\b|\bpb\b", titre):
        cont = "Pot"
    h = hauteur(titre)
    if not h:
        m = re.search(r"(?i)(\d+)\s*[-/à]\s*(\d+)\s*cm\b", titre)
        if m:
            h = f"{m.group(1)}-{m.group(2)} cm"
        else:
            m = re.search(r"(?i)\b(\d{2,3})\s*cm\b", titre)
            h = f"{m.group(1)} cm" if m else ""
    if not cont:
        # Les plants à racines nues (scion, baliveau, gobelet, plant de N ans) sont la vente de cette pépinière
        if re.search(r"(?i)scion|baliveau|gobelet|plant de|jeune plant|haute? tige|bouture|racines? nues?", titre):
            cont = "Racines nues"
    return cont, h, forme(titre) or ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieredelajarine", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is None:
            t = self.http.get(SITEMAP).text
            self.catalogue = []
            for url in re.findall(r"<loc>([^<]+)</loc>", t):
                url = html.unescape(url.strip())
                if not FICHE.search(url):
                    continue
                slug = urllib.parse.unquote(url.rsplit("/", 1)[-1])
                slug = re.sub(r"-p\d+\.htm$", "", slug)
                self.catalogue.append({"url": url, "titre": slug.replace("-", " ")})
            log.info("Pépinière de la Jarine : %d fiches dans le sitemap", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        noms = [n for n in [plante.nom_commun] + plante.autres_noms if n]
        res = []
        for p in self._catalogue():
            tn = M.norm(p["titre"])
            if any(M.contient(tn, n) for n in M.noms_latins(plante) + noms):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            t = self.http.get(url).text
            m = re.search(r'<p class="detail-info-prix">(.*?)</p>', t, re.S)
            prix = None
            if m:
                pm = re.search(r"([\d]+[.,]\d{2})\s*(?:&nbsp;|\s)*€", html.unescape(m.group(1)).replace("\xa0", " ")
                               .replace("&nbsp;", " "))
                if pm:
                    prix = pm.group(1).replace(",", ".")
            tm = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            if not tm:
                tm = re.search(r"<title>(.*?)</title>", t, re.S)
            titre = _texte(tm.group(1)) if tm else ""
            dm = re.search(r'class="produit-info-complement">(.*?)<script', t, re.S)
            self.fiches[url] = {
                "titre": titre,
                "prix": prix,
                "unite": _texte(m.group(1)) if m else "",
                "commandable": "Produit commandable" in t,
                "description": _texte(dm.group(1))[:1500] if dm else "",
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

    def _variete(self, plante, titre, noms):
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        return "", True

    def _analyser(self, plante, url, d, aujourdhui):
        titre = d["titre"] or url
        noms = sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)
        tn = M.norm(titre)
        par_latin = M.latin_sur_fiche(plante, [titre, url.rsplit("/", 1)[-1].replace("-", " ")], url=url, titre=titre)
        if not par_latin and not any(M.contient(tn, n) for n in noms):
            return [], [(url, f"Nom « {titre} » sans le nom commun de {plante.nom_latin} : non relevé")]
        if LOT.search(titre) or M.est_melange(titre):
            return [], [(url, f"Lot ou mélange (« {titre} ») : aucun prix relevé")]
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce citée sur la fiche « {titre} » : non relevé")]
        if not d["prix"]:
            return [], [(url, f"Prix introuvable sur la fiche « {titre} »")]
        notes = [] if par_latin else ["Nom latin absent du titre ; rapproché par le nom commun"]
        notes.append("Stock non publié (fiche commandable)")
        variete, _ = self._variete(plante, titre, noms)
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        cont, h, f = _format(titre)
        if not cont:
            notes.append(f"Format : « {titre} »")
        elif f and h:
            notes.append(f"Forme : {f}")
        if not re.search(r"(?i)l'unité", d["unite"]):
            notes.append(f"Prix : « {d['unite']} »")
        o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(d["prix"]), "EUR",
                  cont, "En stock" if d["commandable"] else "Rupture", "", aujourdhui, "", "À vérifier",
                  " ; ".join(notes), nom_latin, h or f or "")
        return [o], []
