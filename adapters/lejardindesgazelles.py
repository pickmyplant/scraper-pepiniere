"""Adaptateur Le Jardin des Gazelles (https://www.jardindesgazelles.fr), pépinière de Saint-Maclou-de-Folleville
(Seine-Maritime) sur la plateforme OASIS Commerce : arbustes, haies, vivaces, fruitiers, clématites (~1 460 fiches).

Étude du 20/12/2026 : pas d'API publique. robots.txt n'interdit que /admin/, /include/, /caisse/, /themes/… (pas /ajax/).
Méthode :
- liste des fiches : sitemap-index -> siteMapsFRProduit1.xml (adresses « nom-taille-… » ou « …-aNNN.html » ; certaines
  portent des octets ISO-8859-1 : %91, %A0) ; le nom latin est dans l'adresse de la plupart des fiches, sinon on
  rapproche par le nom commun de la BDD (deux mots au moins : « Cyprès de Leyland ») ;
- fiche sans déclinaison : JSON-LD schema.org Product (nom, prix TTC, disponibilité, poids, référence) ;
- fiche à déclinaisons (liste « liste-variantes », ex. « taille 30/+ cm - pot 1 litre ») : pas de Product dans la
  page ; chaque déclinaison est lue par POST /ajax/ajax_calculfichearticle.php (article, variante, qte=1) qui renvoie
  prix, stock (en_stock, stock_dispo), quantité minimum et conditionnement (le site fait lui-même cet appel).
Particularités :
- le nom dit le format : « Taille 25/30 cm - Pot de 2,5 litres », « godet de 9x9 cm », « racines nues » ;
- une fiche peut vendre des lots (« lot de 10 pieds ») : noté « lot de N » ;
- frais de port : calculés au panier selon le poids (DPD Predict, DPD Relais, retrait gratuit à la pépinière),
  offerts dès 400 € sauf produits lourds ou encombrants (voir data/frais_port.csv).
"""
import html
import json
import logging
import re
from urllib.parse import unquote

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, lot, prix_fr
from core.http import Bloque, ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Le Jardin des Gazelles"
MISE_EN_SERVICE = "auto"
PREFIXE = "JDG"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.jardindesgazelles.fr"
SITEMAP = BASE + "/siteMapsFRProduit1.xml"
AJAX = BASE + "/ajax/ajax_calculfichearticle.php"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


CODE = re.compile(r"(?<!\w)([CG])(\d+(?:[.,]\d+)?)\s+(\d+)/(\+|\d+)(?=\s|$)")


def _slug(url):
    """Adresse décodée (le site mélange UTF-8 et ISO-8859-1) puis normalisée en mots."""
    return M.norm(unquote(url[len(BASE) + 1:], encoding="latin-1").replace("/", " ").replace(".html", ""))


def _fmt_contenant(txt):
    t = txt.lower()
    m = re.search(r"godet\s*(?:de\s*)?(\d+(?:[.,]\d+)?)\s*x\s*(\d+(?:[.,]\d+)?)\s*cm", t)
    if m:
        return f"Godet {m.group(1)}x{m.group(2)} cm"
    c = contenant(txt)
    # Codes de pépinière en fin de libellé : « G9 20/+ » (godet de 9), « C2,5 40/+ » (conteneur de 2,5 L, plante de 40 cm et plus)
    m = CODE.search(txt)
    if not c and m:
        return f"Godet {m.group(2)} cm" if m.group(1) == "G" else f"Pot {m.group(2).replace('.', ',')} L"
    if not c and re.search(r"\bc\s*\d+/", t):  # « … NOVITA C 60/+ » : conteneur de taille non précisée
        return "Conteneur"
    return c


def _hauteur(txt):
    m = re.search(r"taille\s*([\d.,]+)\s*/\s*([\d.,]+|\+)\s*(?:cm)?", txt.lower())
    if m:
        a, b = m.group(1).replace(",", "."), m.group(2).replace(",", ".")
        return f"{a}+ cm" if b == "+" else f"{a}-{b} cm"
    m = re.search(r"taille\s*([\d.,]+)\s*cm", txt.lower())
    if m:
        return f"{m.group(1)} cm"
    m = CODE.search(txt)
    if m:
        return f"{m.group(3)}+ cm" if m.group(4) == "+" else f"{m.group(3)}-{m.group(4)} cm"
    m = re.search(r"\bc\s*(\d+)/\+", txt.lower())
    return f"{m.group(1)}+ cm" if m else ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lejardindesgazelles", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.pages = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is None:
            xml = self.http.get(SITEMAP).text
            self.catalogue = [(u, _slug(u)) for u in re.findall(r"<loc>([^<]+)</loc>", xml)]
            log.info("Jardin des Gazelles : %d fiches (sitemap)", len(self.catalogue))
        return self.catalogue

    def _candidats(self, plante):
        latins = M.noms_latins(plante)
        commun = M.norm(plante.nom_commun) if len(M.norm(plante.nom_commun).split()) >= 2 else ""
        res = []
        for url, slug in self._catalogue():
            if any(M.contient(slug, n) for n in latins):
                res.append((url, ""))
            elif commun and M.contient(slug, commun):
                res.append((url, f"Espèce déduite du nom commun « {plante.nom_commun} » (pas de nom latin dans l'adresse)"))
        return res

    # ---------- lecture ----------
    def _page(self, url):
        if url not in self.pages:
            r = self.http.get(url)
            r.encoding = "iso-8859-1"
            self.pages[url] = r.text
        return self.pages[url]

    def _ajax(self, article, variante):
        """Une déclinaison : même politesse que ClientPoli (délai, robots.txt, arrêt sur 403/429)."""
        h = self.http
        if not h.robots.autorise(AJAX):
            raise InterditParRobots(AJAX)
        h._attendre()
        r = h.session.post(AJAX, data={"article": article, "variante": variante, "qte": 1, "choixvar": ""},
                           timeout=config.TIMEOUT_S)
        h._derniere = __import__("time").time()
        h.nb_requetes += 1
        log.info("POST %s article=%s variante=%s -> %s", AJAX, article, variante, r.status_code)
        if r.status_code in (403, 405, 429, 503):
            raise Bloque(f"HTTP {r.status_code} sur {AJAX}", temporaire=r.status_code in (429, 503))
        r.raise_for_status()
        return r.json()

    @staticmethod
    def _produit(page):
        for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
            try:
                d = json.loads(b)
            except ValueError:
                continue
            for n in (d.get("@graph") or [d]) if isinstance(d, dict) else []:
                if isinstance(n, dict) and n.get("@type") == "Product":
                    return n
        return None

    def _formats(self, page, url):
        """[(libellé du format, prix, en stock, notes)] : Product JSON-LD, sinon déclinaisons via l'ajax du site."""
        p = self._produit(page)
        if p and (p.get("offers") or {}).get("price"):
            of = p["offers"]
            stock = str(of.get("availability", "")).endswith("InStock")
            return [(_texte(p.get("name")), float(of["price"]), stock, [])]
        art = re.search(r'id="id_article" value="(\d+)"', page)
        vars_ = re.findall(r'<li id="var-(\d+)" data-variante="\d+"[^>]*>(.*?)</li>', page, re.S)
        if not art or not vars_:
            return []
        res = []
        for vid, libelle in vars_:
            d = self._ajax(art.group(1), vid)
            if not d.get("valider") or not d.get("prix_unitaire"):
                continue
            notes = []
            if int(d.get("quantite_minimum") or 1) > 1:
                notes.append(f"Quantité minimum : {d['quantite_minimum']}")
            if int(d.get("conditionnement") or 1) > 1:
                notes.append(f"Vendu par {d['conditionnement']}")
            if d.get("promo") or str(d.get("prix_barre_unitaire", "0,00")) not in ("0,00", "0", ""):
                notes.append(f"Promotion (prix barré {d.get('prix_barre_unitaire')} €)")
            if d.get("sys") not in ("enstock",) and d.get("en_precommande"):
                notes.append("Précommande")
            res.append((_texte(libelle), round(float(d["prix_unitaire"]), 2), bool(d.get("en_stock")), notes))
        return res

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        try:
            cands = self._candidats(plante)
        except InterditParRobots:
            return [], [(SITEMAP, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d fiche(s) candidate(s)", plante.id, plante.nom_latin, len(cands))
        for url, note_nom in cands[: config.MAX_FICHES_PAR_PLANTE]:
            try:
                page = self._page(url)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
            titre = _texte(h1.group(1)) if h1 else _slug(url)
            if M.autre_espece(plante, titre) or M.hors_plante(plante.id, [titre, url]):
                anomalies.append((url, f"« {titre} » écarté : autre espèce ou règle hors-plante"))
                continue
            try:
                o, a = self._analyser(plante, url, titre, page, note_nom, aujourdhui)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, url, titre, page, note_nom, aujourdhui):
        notes_page = [note_nom] if note_nom else []
        variete = M.variete_fiches(plante, titre) or ""
        if not variete:
            cite = M.cultivar_cite(titre)
            if cite:
                variete, _ = cite, notes_page.append(f"Variété trouvée : {cite} (absente de l'onglet Fiches)")
        if M.est_melange(titre):
            notes_page.append(f"Lot/mélange de la même espèce (« {titre} »)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        variete_col = variete or "Espèce type"
        formats = self._formats(page, url)
        if not formats:
            return [], [(url, f"Aucun prix lisible sur « {titre} »")]
        lignes = []
        for libelle, prix, stock, notes in formats:
            texte = f"{libelle} {titre}" if libelle == titre else libelle
            notes = list(notes_page) + notes
            cont = _fmt_contenant(texte)
            if not cont:
                cont = _fmt_contenant(titre)
            if not cont:
                notes.append(f"Format non reconnu : « {libelle} »")
            n = lot(libelle) if libelle != titre else lot(titre)
            if n:
                notes.append(f"lot de {n}")
            f = forme(libelle)
            if f:
                notes.append(f"Forme : {f}")
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix), "EUR", cont,
                      "En stock" if stock else "Rupture", "", aujourdhui, "", "À vérifier", " ; ".join(notes),
                      nom_latin, _hauteur(texte) or _hauteur(titre))
            o.tri = prix
            lignes.append(o)
        en_stock = sorted((o for o in lignes if o.disponibilite == "En stock"), key=lambda o: o.tri)
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucun format en stock"]),
                          nom_latin, "")], []
        return en_stock[: config.MAX_LIGNES_PAR_PRODUIT], []
