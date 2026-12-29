"""Adaptateur Arborescence (https://www.arborescence.ma), pépinière au Maroc, prix en dirhams (MAD).

Méthode : sitemap public des produits (`/sitemap-products.xml`, un <image:title> « NOM LATIN (NOM COMMUN) »
par fiche) pour trouver les fiches, puis la variable `VARIANTS` du script de chaque fiche (un format par
variante : contenant, taille, prix, prix d'origine, promotion). Pas de JSON-LD sur le site.
Jusqu'au 24/11/2026 cette variable s'appelait `window.__variants__` : le site l'a renommée et tous les relevés du 26/11 au
20/12 sont sortis vides sans erreur. Une fiche qui affiche un prix sans formats lisibles est donc maintenant une erreur
(`FicheIllisible` : plante non relevée, anciennes offres gardées, relevé « Partiel »), plus un « Non trouvé ».
Le site, fragile, répond aussi parfois en 200 avec une page courte (12 Ko au lieu de 330, vu le 23/12/2026) ou un sitemap sans
produits (13/12/2026 : 14 lots « relevés » en 44 s) : voir `page_entiere` et `_sitemap`.

Particularités :
- une page regroupe souvent plusieurs entrées du sitemap (chaque variante a son propre « product_id ») :
  les fiches déjà vues dans une page précédente ne sont pas relues ;
- le site n'affiche pas le stock (« dans la limite des stocks disponibles ») : tout format vendu
  est noté « En stock », avec une mention dans Notes.
"""
import datetime as dt
import html
import json
import logging
import os
import re

import config
from core import matching as M
from core.formatting import Offre, prix_fr, repartis
from core.http import Bloque, ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Arborescence"
PREFIXE = "ARB"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.arborescence.ma"
SITEMAP = BASE + "/sitemap-products.xml"
DEVISE = "MAD"
NOTE_STOCK = "Stock non affiché par le site (vendu « dans la limite des stocks disponibles »)"
ID_PRODUIT = re.compile(r"/produit/(\d+)/")
FORMATS = re.compile(r"^\s*(?:const|let|var)\s+VARIANTS\s*=\s*(\[.*?\]);\s*$|window\.__variants__\s*=\s*(\[.*?\]);\s*$", re.M)


class FicheIllisible(Exception):
    """Page courte ou coupée, ou prix affiché sans formats lisibles (le site a sans doute changé)."""


def page_entiere(page):
    """Fiche produit reçue en entier : titre du produit et fin du document (présents sur toutes les fiches lues le 23/12/2026)."""
    return 'class="product_title"' in page and "</html>" in page[-2000:].lower()


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def contenant_arbo(c):
    """« CT.10L » -> « Pot 10 L » ; « Sachet ou Godet » -> « Godet » ; « Standard » -> ''."""
    c = (c or "").strip()
    m = re.match(r"(?:CT|C)\.?\s*([\d.,]+)\s*L\b", c, re.I)
    if m:
        return f"Pot {m.group(1).replace('.', ',')} L"
    m = re.match(r"(?:P|POT)\.?\s*([\d.,]+)\s*CM\b", c, re.I)
    if m:
        return f"Pot {m.group(1)} cm"
    cl = c.lower()
    if "godet" in cl:
        return "Godet"
    if "motte" in cl:
        return "Motte"
    if "racine" in cl:
        return "Racines nues"
    if "sachet" in cl or "graine" in cl:
        return "Sachet de graines"
    return ""


def taille_arbo(t):
    """« HT.80-100Cm » -> « 80-100 cm » ; « HT.90Cm » -> « 90 cm » ; autre -> texte brut."""
    t = (t or "").strip()
    m = re.match(r"(?:HT|H)\.?\s*([\d.,]+)\s*(?:-\s*([\d.,]+))?\s*(cm|m)\b", t, re.I)
    if m:
        return f"{m.group(1)}-{m.group(2)} {m.group(3).lower()}" if m.group(2) else f"{m.group(1)} {m.group(3).lower()}"
    return t


# Présentation dite par le nom d'une référence, pas par la page commune à toutes (29/12/2026) : titre du sitemap « … (PORT LIBRE) »
# ou adresse « …-bonsai ». La page réunit ces références sous un seul titre : sans elle, deux prix sans rien pour les distinguer.
PRESENTATIONS = [("port libre", "Port libre"), ("topiaire", "Topiaire"), ("bonsai", "Bonsaï"), ("touffe", "Touffe"),
                 ("multiboules", "Multiboules"), ("boule", "Boule"), ("cepee", "Cépée"), ("tresse", "Tressé")]


def presentation(titre, lien):
    """Présentation(s) lue(s) dans le titre du sitemap et l'adresse de la référence ; « » si aucune."""
    slug = lien.rsplit("/", 1)[-1].replace("-", " ")
    texte = M.norm(f"{' '.join(re.findall(r'\(([^()]*)\)', titre))} {slug}")
    return ", ".join(lib for mot, lib in PRESENTATIONS if re.search(rf"(^| ){mot}s?( |$)", texte))


def _deplier(titre):
    """« PASSIFLORA EDULIS / QUADRANGULARIS » -> « PASSIFLORA EDULIS / PASSIFLORA QUADRANGULARIS »."""
    latin = re.sub(r"\([^)]*\)", " ", titre)
    parties = [p.strip() for p in latin.split("/") if p.strip()]
    if len(parties) < 2 or not parties[0].split():
        return titre
    genre = parties[0].split()[0]
    return titre + " / " + " / ".join(f"{genre} {p}" for p in parties[1:])


def _litres(cont):
    m = re.search(r"Pot ([\d,]+) L", cont)
    return float(m.group(1).replace(",", ".")) if m else (0.3 if cont == "Godet" else 0.0)


class Adaptateur:
    def __init__(self):
        self.http = ClientPoli(BASE)
        self.entrees = None  # [[url, titre]]
        self.url_par_id = {}
        self.titre_par_id = {}

    # ---------- sitemap ----------
    def _sitemap(self):
        if self.entrees is not None:
            return self.entrees
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        cache = os.path.join(config.DOSSIER_CACHE, f"sitemap_arbo_{dt.date.today():%Y-%m-%d}.json")
        if os.path.exists(cache):
            with open(cache, encoding="utf-8") as f:
                entrees = json.load(f)
            log.info("Sitemap lu depuis le cache %s (%d URL)", cache, len(entrees))
        else:
            xml = self.http.get(SITEMAP).text
            if "</urlset>" not in xml[-2000:] or "/produit/" not in xml:
                # Rien en cache, et le lot est repris plus tard (code 3 de run.py) au lieu de tout déclarer « Non trouvé »
                raise Bloque(f"Sitemap vide ou coupé ({len(xml)} caractères) : {SITEMAP}", temporaire=True)
            entrees = []
            for bloc in re.findall(r"<url>(.*?)</url>", xml, re.S):
                u = re.search(r"<loc>([^<]+)</loc>", bloc)
                t = re.search(r"<image:title>([^<]*)</image:title>", bloc)
                if u and "/produit/" in u.group(1):
                    entrees.append([html.unescape(u.group(1)).strip(), html.unescape(t.group(1)).strip() if t else ""])
            with open(cache, "w", encoding="utf-8") as f:
                json.dump(entrees, f, ensure_ascii=False)
            log.info("Sitemap : %d fiches produit", len(entrees))
        self.entrees = entrees
        self.titre_par_id = {}
        for url, titre in entrees:
            m = ID_PRODUIT.search(url)
            if m:
                self.url_par_id.setdefault(m.group(1), url)
                self.titre_par_id.setdefault(m.group(1), titre)
        return entrees

    def candidats(self, plante):
        vus, res = set(), []
        for url, titre in self._sitemap():
            mode = M.est_candidat(plante, _deplier(titre), url)
            if mode and url not in vus:
                vus.add(url)
                res.append((url, titre, mode))
        if not res:  # repli : nom commun et autres noms (le nom latin est vérifié sur la fiche)
            for url, titre in self._sitemap():
                if titre and M.candidat_nom_commun(plante, titre) and url not in vus:
                    vus.add(url)
                    res.append((url, titre, "nom commun"))
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    @staticmethod
    def _variantes(page):
        """Formats de la fiche ; [] si elle n'en vend aucun (page entière, sans prix affiché) ; sinon FicheIllisible."""
        m = FORMATS.search(page)
        try:
            if m:
                return json.loads(m.group(1) or m.group(2))
        except ValueError:
            pass
        if 'id="displayPrice"' in page or "VARIANTS" in page or "__variants__" in page:
            raise FicheIllisible("prix affiché mais formats illisibles, le site a sans doute changé")
        if not page_entiere(page):
            raise FicheIllisible(f"page incomplète ({len(page)} caractères)")
        return []

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        ids_vus, sans_reponse = set(), {}
        cands = self.candidats(plante)
        log.info("%s %s : %d fiche(s) candidate(s)", plante.id, plante.nom_latin, len(cands))
        for url, titre_sm, mode in cands:
            m = ID_PRODUIT.search(url)
            if m and m.group(1) in ids_vus:
                continue  # variante d'une page déjà lue
            try:
                page = self.http.get(url).text
                if not page_entiere(page):   # page courte, souvent passagère : une seule relecture, au délai habituel
                    log.warning("Page incomplète (%d caractères), relue une fois : %s", len(page), url)
                    page = self.http.get(url).text
                variantes = self._variantes(page)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                if getattr(e, "response", None) is None and m:   # délai, coupure, fiche illisible (une page 404 a répondu)
                    sans_reponse[m.group(1)] = e
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            ids_vus.update(str(v.get("product_id")) for v in variantes)
            if m:
                ids_vus.add(m.group(1))
            o, a = self._analyser(plante, url, page, variantes, aujourdhui)
            offres += o
            anomalies += a
        manquantes = [i for i in sans_reponse if i not in ids_vus]
        if manquantes:   # aucune autre page ne donne ces formats : plante en erreur, ses anciennes offres restent
            raise sans_reponse[manquantes[0]]
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", DEVISE, "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, url, page, variantes, aujourdhui):
        h1 = " ".join(_texte(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S))
        if not variantes:
            return [], [(url, f"Pas de formats en vente sur « {h1} »")]
        # Titre « NOM LATIN (NOM COMMUN) » ; parfois deux espèces : « PASSIFLORA EDULIS / QUADRANGULARIS »
        latin_h1 = re.sub(r"\([^)]*\)", " ", h1).strip()
        parties = [p.strip() for p in latin_h1.split("/") if p.strip()]
        if len(parties) > 1 and parties[0].split():
            genre_h1 = parties[0].split()[0]
            parties = [parties[0]] + [p if len(p.split()) > 1 and p.split()[0].lower() == genre_h1.lower()
                                      else f"{genre_h1} {p}" for p in parties[1:]]
        textes = [h1] + parties
        notes_page = []
        if len(parties) > 1:
            notes_page.append(f"Fiche à plusieurs espèces : « {h1} »")
        equiv = M.equivalence_utilisee(plante, textes)
        approche = None if M.latin_sur_fiche(plante, textes) else M.latin_approche(plante, textes)
        if equiv:
            notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        if approche:
            notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
        elif not M.latin_sur_fiche(plante, textes):
            var = M.variete_fiches(plante, latin_h1)
            if M.contient(M.norm(latin_h1), plante.genre) and var:
                notes_page.append(f"Espèce absente de la fiche (genre {plante.genre} seul) ; "
                                  f"rapproché par la variété {var} de l'onglet Fiches")
            elif M.norm(plante.genre) in [M.norm(latin_h1)] + [M.norm(x) for x in re.findall(r"\(([^)]*)\)", h1)]:
                # Fiche au seul nom de genre (« CORDYLINE », « PHALANGIUM (CHLOROPHYTUM) ») : gardée (décision du 07/11/2026)
                notes_page.append(f"Espèce non précisée sur la fiche (genre {plante.genre} seul, "
                                  f"titre « {h1} ») : à confirmer")
            else:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {h1} » : aucun prix relevé")]
        if M.est_melange(h1):
            notes_page.append(f"Lot/mélange de la même espèce (« {h1} »)")

        # La variété éventuelle est dans la partie latine qui correspond à la plante
        partie = next((p for p in parties if M.latin_sur_fiche(plante, [p])), parties[0] if parties else latin_h1)
        variete, connue = M.variete_du_titre(plante, partie)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for v in variantes:
            notes = list(notes_page)
            brut_c = (v.get("contenant") or "").strip()
            cont = contenant_arbo(brut_c)
            if not cont:
                notes.append("Contenant non précisé" + (f" (« {brut_c} »)" if brut_c and brut_c != "Standard" else ""))
            elif brut_c.lower() == "sachet ou godet":
                notes.append("Contenant indiqué « Sachet ou Godet » sur le site")
            taille = taille_arbo(v.get("taille"))
            if v.get("couleur"):
                notes.append(f"Couleur : {v['couleur']}")
            if v.get("fm") and v["fm"] != "Standard":
                notes.append(f"Forme : {v['fm']}")
            prix, orig = v.get("price"), v.get("original_price")
            try:
                if v.get("promo") and orig and float(orig) > float(prix):
                    notes.append(f"Prix barré avant promotion : {prix_fr(orig)}")
            except ValueError:
                pass
            notes.append(NOTE_STOCK)
            lien = self.url_par_id.get(str(v.get("product_id")), url)
            pres = presentation(getattr(self, "titre_par_id", {}).get(str(v.get("product_id")), ""), lien)
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, lien, prix_fr(prix), DEVISE,
                      cont, "En stock", "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin,
                      ", ".join(x for x in [taille, pres] if x))
            o.tri = _litres(cont) * 1000 + float(prix or 0)
            lignes.append(o)

        garde, coupe = repartis(lignes, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
