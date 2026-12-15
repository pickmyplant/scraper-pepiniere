"""Adaptateur Le Jardin d'Eau (https://www.lejardindeau.com, PrestaShop, pépinière à Lamballe-Armor, Côtes-d'Armor).

Méthode : l'index vient du sitemap /1_fr_0_sitemap.xml (≈ 960 fiches, autorisé par robots.txt, mis en cache 7 jours
dans cache/) ; la pagination des catégories (?page=) est interdite par robots.txt, donc pas de parcours de « Nos plantes ».
Le sitemap date de mai 2026 : certaines adresses ont changé de nom (redirection 301 suivie, l'identifiant reste bon) ;
une fiche créée depuis n'y est pas.
Le nom latin est dans le titre (« TYPHA latifolia - Massette à larges feuilles / Common Reed Mace »,
« NYMPHAEA 'Sunrise' - Nénuphar ») et dans l'adresse.
Fiche : JSON-LD Product (prix TTC du format choisi, disponibilité) ; formats dans la liste « Conditionnement »
(group[1] : « Plante en godet de 9 cm », « Plante en pot de 1,3 L », « Racines nues », « Rhizome (disponible du 15 avril
au 15 mai) ») : chaque autre format est lu en rouvrant la fiche avec ?group[1]=<valeur> (une requête par format).
Expédition (page « Expéditions et Livraisons » lue le 12/12/2026) : forfait selon le montant de la commande, offert dès
80 € en France métropolitaine (îles du littoral et Corse incluses, avec supplément de 24 €).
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

NOM = "Le Jardin d'Eau"
PREFIXE = "LJE"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.lejardindeau.com"
SITEMAP = BASE + "/1_fr_0_sitemap.xml"
DUREE_CACHE_JOURS = 7
# Rubriques sans plantes (matériel, carte cadeau, traitements de l'eau)
RUBRIQUES_EXCLUES = {"accessoires", "carte-cadeau", "probleme-algues-vases-et-lentilles"}
FICHE = re.compile(r"^https://www\.lejardindeau\.com/([a-z0-9-]+)/(\d+)-([a-z0-9-]+)\.html$")
NOTE_PORT = "port selon le montant : 9,90 € en relais jusqu'à 40 €, 4,80 € de 40 à 80 €, offert dès 80 € (France métropolitaine)"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _produit_ld(page):
    for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        try:
            d = json.loads(bloc)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("@type") == "Product":
            return d
    return None


def _lire_format(page):
    """(prix, en stock ?, prix barré) du format affiché sur la fiche."""
    d = _produit_ld(page) or {}
    o = d.get("offers") or {}
    if isinstance(o, list):
        o = o[0] if o else {}
    prix = o.get("price")
    dispo = "instock" in str(o.get("availability", "")).lower()
    m = re.search(r'class="regular-price"[^>]*>\s*([\d\s.,]+)', page)
    barre = m.group(1).strip().replace(" ", "").replace(" ", "").replace(",", ".") if m else None
    return prix, dispo, barre


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lejardindeau", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.fiches = None

    # ---------- index du catalogue (sitemap) ----------
    def _index(self):
        if self.fiches is not None:
            return self.fiches
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_lje_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.fiches = json.load(fh)
                log.info("Index lu depuis le cache %s (%d fiches)", f, len(self.fiches))
                return self.fiches
        xml = self.http.get(SITEMAP).text
        fiches, vus = [], set()
        for loc in re.findall(r"<loc>(?:<!\[CDATA\[)?\s*([^<\]]+?)\s*(?:\]\]>)?</loc>", xml):
            m = FICHE.match(loc)
            if not m or m.group(1) in RUBRIQUES_EXCLUES or m.group(2) in vus:
                continue
            vus.add(m.group(2))
            fiches.append({"url": loc, "rubrique": m.group(1), "slug": m.group(3)})
        f = os.path.join(config.DOSSIER_CACHE, f"index_lje_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(fiches, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d fiches (%s)", len(fiches), f)
        self.fiches = fiches
        return fiches

    def candidats(self, plante):
        res = []
        for p in self._index():
            tn = M.norm(p["slug"].replace("-", " "))
            if M.contient(tn, plante.genre) or any(M.contient(tn, n) for n in M.noms_latins(plante)) \
                    or M.latin_approche(plante, [tn]):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            o, a = self._analyser(plante, p["url"], aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, latin_titre):
        """Variété : celle de l'onglet Fiches citée dans le titre, sinon le cultivar entre guillemets
        (« PONTEDERIA cordata 'Pink Pons' »), sinon ce qui suit le nom latin (« NYMPHAEA marliacea Chromatella »)."""
        v = M.variete_fiches(plante, latin_titre)
        if v:
            return v, True
        c = M.cultivar_cite(latin_titre)
        if c:
            return c, False
        for n in M.noms_latins(plante):
            r = M._apres(latin_titre, n)
            if r is not None:
                r = re.sub(r"\(.*?\)", "", r).strip(" '\"‘’()")
                return r, not r
        return "", True

    def _analyser(self, plante, url, aujourdhui):
        page = self.http.get(url).text
        d = _produit_ld(page)
        if not d:
            return [], [(url, "Fiche sans données produit (JSON-LD absent)")]
        titre = _texte(d.get("name"))
        latin_titre = re.split(r"\s[-–]\s", titre)[0].strip()
        notes_page = []
        if M.latin_sur_fiche(plante, [latin_titre], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [latin_titre])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [latin_titre])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(latin_titre), plante.genre) and M.variete_fiches(plante, latin_titre):
                notes_page.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            elif M.autre_espece(plante, latin_titre):
                return [], []  # autre espèce du même genre (dans la BDD) : écartée sans anomalie
            else:
                return [], [(url, f"Fiche « {titre} » : {plante.nom_latin} absent du titre (genre seul ou espèce hors BDD)")]
        variete, connue = self._variete(plante, latin_titre)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        # Formats : liste « Conditionnement » ; le format choisi est déjà affiché, les autres sont relus
        formats = []  # (libellé, prix, en stock, prix barré)
        m = re.search(r'<select[^>]*name="(group\[\d+\])"[^>]*>(.*?)</select>', page, re.S)
        options = re.findall(r'<option value="(\d+)" title="([^"]*)"( selected)?', m.group(2)) if m else []
        if not options:
            formats.append(("", *_lire_format(page)))
        for val, lib, choisi in options:
            lib = _texte(lib)
            if choisi:
                formats.append((lib, *_lire_format(page)))
            else:
                autre = self.http.get(f"{url.split('?')[0]}?{m.group(1).replace('[', '%5B').replace(']', '%5D')}={val}").text
                formats.append((lib, *_lire_format(autre)))

        lignes = []
        for lib, prix, dispo, barre in formats:
            cont = contenant(lib)
            notes = list(notes_page)
            saison = re.search(r"\((disponible[^)]*)\)", lib, re.I)
            if saison:
                notes.append(saison.group(1).strip())
            if not cont:
                notes.append(f"Format non reconnu (« {lib or titre} »)")
            try:
                if barre and float(barre) > float(prix):
                    notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")
            except (TypeError, ValueError):
                pass
            notes.append(NOTE_PORT)
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(prix), "EUR",
                      cont, "En stock" if dispo else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")
            o.tri = taille_contenant(cont) * 1000 + float(prix or 0) / 1000
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            o = lignes[0]
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", o.contenant,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
