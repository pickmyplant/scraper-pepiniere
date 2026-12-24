"""Adaptateur Plantes Avenue (https://plantes-avenue.fr, PrestaShop).

Méthode : la recherche (/recherche, ?search_query=) est interdite par robots.txt ; l'index vient des
sitemaps produits (1_fr_0_sitemap.xml, 1_fr_1_sitemap.xml, déclarés dans robots.txt), mis en cache
7 jours dans cache/. Ils donnent l'adresse et le titre des images (nom commun, souvent suivi de
« , Genre »). Les adresses sont en nom commun français (« passiflore-edulis », « corete-du-japon… ») :
une fiche est candidate si le titre ou l'adresse contient le genre (ou un mot qui commence comme lui :
Passiflore / Passiflora) avec l'espèce, un nom latin, ou un nom commun de la BDD.
Chaque fiche candidate est ouverte : le nom latin vient des caractéristiques Genre / Espèce / Variété
(JSON data-product), qui seules valident le rapprochement ; les formats (« Conditionnement »), prix
et disponibilités viennent du tableau des déclinaisons (#product_combinations).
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
from core.formatting import Offre, contenant, forme, hauteur, lot, prix_fr, repartis, taille_contenant
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Plantes Avenue"
PREFIXE = "PAV"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://plantes-avenue.fr"
SITEMAPS = [BASE + "/1_fr_0_sitemap.xml", BASE + "/1_fr_1_sitemap.xml"]
DUREE_CACHE_JOURS = 7
# Rubriques sans plante
RUBRIQUES_EXCLUES = {"engrais", "arrosage", "accessoires", "outillage", "terreaux", "paillages", "soins-des-plantes",
                     "cheques-cadeaux", "gazon", "livre", "coachings-amenagement"}
# Écartés (décisions du propriétaire, 22/12/2026) : variétés différentes ensemble (« Tapis de 3 variétés ») et coloris
# variés d'une même plante (« Bulbe de Muscari Variés », « Pois de senteur Heirloom Mixed »). « Chlorophytum varié » est
# la plante panachée (feuilles rayées), « Ciboulette Mixed One » un nom de variété : gardés.
MELANGE = re.compile(r"\b\d+ variétés\b|^(?!.*chlorophytum).*\bvari[ée]e?s?\b|\bheirloom mixed\b", re.I)
DATA_PRODUIT = re.compile(r'id="product-details" data-product="([^"]*)"')
LIGNE = re.compile(r'<tr class="product-combinations-line">(.*?)</tr>', re.S)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _prix(txt):
    m = re.search(r"(\d[\d\s.]*,\d{2}|\d+(?:\.\d+)?)\s*€", txt or "")
    if not m:
        return None
    return float(m.group(1).replace(" ", "").replace(".", "").replace(",", ".") if "," in m.group(1)
                 else m.group(1))


# Formes conduites, plus précises que core.formatting.forme (« 1/2 tige » y est lue « Tige »)
FORMES_SITE = [(r"1/2\s*tige", "Demi-tige"), (r"double u\b", "Double U"), (r"simple u\b", "Simple U"),
               (r"palmette oblique", "Palmette oblique"), (r"palmette verrier", "Palmette Verrier"), (r"palmette", "Palmette")]


def _forme(brut):
    return next((lib for rx, lib in FORMES_SITE if re.search(rx, brut, re.I)), None) or forme(brut) or ""


def _hauteur(brut):
    """« Pot de 15L - 120/150 cm » et « Pot de 70 Litres - Tronc 30/40 - Hauteur 125/150 » (en cm, comme les autres formats
    de la fiche) ; la hauteur suit le pot, sans quoi deux tailles d'un même pot ressortaient identiques."""
    h = hauteur(brut)
    if h:
        return h
    m = re.search(r"[-–]\s*(\d+)\s*/\s*(\d+)\s*(cm|m)\b", brut, re.I)
    if m:
        return f"{m.group(1)}-{m.group(2)} {m.group(3).lower()}"
    m = re.search(r"\bhauteur\s*(\d{2,3})\s*/\s*(\d{2,3})\s*$", brut, re.I)
    return f"{m.group(1)}-{m.group(2)} cm" if m else ""


def _contenant(brut, url):
    """« Lot de 6 pots de 2 litres » -> « Pot 2 L » ; graines : « Boite - 10 mètres » -> « Boîte de graines 10 mètres »,
    « Sachet économique » -> « Sachet de graines économique » (deux prix sur la même fiche)."""
    if "/graines/" in url:
        m = re.match(r"bo[iî]te\b(?:\s*-\s*(\d+)\s*m[eè]tres)?", brut, re.I)
        if m:
            return "Boîte de graines" + (f" {m.group(1)} mètres" if m.group(1) else "")
        if re.match(r"sachet économique", brut, re.I):
            return "Sachet de graines économique"
    return contenant(re.sub(r"\bpots\b", "pot", brut, flags=re.I))


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("plantesavenue", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.pages = {}

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_pav_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for sm in SITEMAPS:
            for bloc in re.findall(r"<url>(.*?)</url>", self.http.get(sm).text, re.S):
                m = re.search(r"<loc><!\[CDATA\[(.*?)\]\]>", bloc)
                if not m or not m.group(1).endswith(".html") or "/content/" in m.group(1):
                    continue
                url = m.group(1)
                titres = sorted({_texte(t) for t in re.findall(r"<image:title><!\[CDATA\[(.*?)\]\]>", bloc)})
                produits.append({"url": url, "rubrique": url.split("/")[3], "titre": " | ".join(titres)})
        f = os.path.join(config.DOSSIER_CACHE, f"index_pav_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        noms_communs = [plante.nom_commun] + plante.autres_noms
        genre, espece = M.norm(plante.genre), M.norm(plante.espece)
        res = []
        for p in self._index():
            if p["rubrique"] in RUBRIQUES_EXCLUES:
                continue
            slug = re.sub(r"^\d+-|-\d{8,13}$", "", p["url"].rsplit("/", 1)[-1][:-5]).replace("-", " ")
            tn = M.norm(f"{p['titre']} {slug}")
            mots = tn.split()
            if any(M.contient(tn, n) for n in M.noms_latins(plante)) or M.contient(tn, plante.genre):
                res.append(p)
                continue
            # Genre écrit en français (Passiflore) + espèce
            # (ou + variété de l'onglet Fiches : « Passiflore à fruits flavicarpa »)
            if any(len(w) >= 5 and w[:5] == genre[:5] for w in mots) and (
                    (espece and espece in mots) or M.variete_fiches(plante, tn)):
                res.append(p)
                continue
            # Nom commun, sauf si le titre se termine par un autre genre (« Spirée du Japon …, Spiraea »)
            fin = re.search(r",\s*([A-Z][a-z]+)\s*(?:\||$)", p["titre"])
            if fin and M.norm(fin.group(1))[:5] != genre[:5]:
                continue
            # … ou « Grande / Petite » + nom, écrit avec l'espèce : « Pervenche major » pour « Grande pervenche » (Vinca major)
            if any(M.contient(tn, n) for n in noms_communs) or (espece and espece in mots and any(
                    M.contient(tn, re.sub(r"^(?:grand|petit)e? ", "", M.norm(n))) for n in noms_communs
                    if re.match(r"(?:grand|petit)e? ", M.norm(n)))):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def _page(self, url):
        if url not in self.pages:
            t = self.http.get(url).text
            m = DATA_PRODUIT.search(t)
            d = json.loads(html.unescape(m.group(1))) if m else {}
            car = {f.get("name"): _texte(str(f.get("value") or "")) for f in d.get("features") or []}
            i = t.find('id="product_combinations"')
            j = t.find("</table>", i) if i >= 0 else -1
            lignes = []
            for r in LIGNE.findall(t[i:j]) if i >= 0 else []:
                nom = re.search(r'<span class="combination-name">(.*?)</span>', r, re.S)
                prix = re.search(r'<span class="price">(.*?)</span>', r, re.S)
                barre = re.search(r'class="regular-price[^"]*">(.*?)</', r, re.S)
                lignes.append({"titre": _texte(nom.group(1)) if nom else "",
                               "prix": _prix(_texte(prix.group(1))) if prix else None,
                               "barre": _prix(_texte(barre.group(1))) if barre else None,
                               "dispo": 'class="instock"' in r})
            if not lignes and d.get("price_amount"):
                attr = " ".join(a.get("name", "") for a in (d.get("attributes") or {}).values())
                lignes.append({"titre": attr, "prix": d.get("price_amount"),
                               "barre": d.get("price_without_reduction") if d.get("has_discount") else None,
                               "dispo": d.get("availability") == "available" and (d.get("quantity") or 0) > 0})
            # Lieu d'expédition (20/11/2026) : chaque fiche vient d'une pépinière partenaire (« Angers (49) »,
            # « Orleans (45) »…), avec un port par lieu au panier ; « manufacturer_name » ou la caractéristique
            # « Marque_shopping_feed » le donnent, « Expédition de notre site d'Angers » en secours.
            lieu = _texte(d.get("manufacturer_name") or car.get("Marque_shopping_feed") or "")
            if not lieu:
                m = re.search(r"site d[e’']\s*(.+)$", _texte(d.get("available_now") or ""))
                lieu = m.group(1).strip() if m else ""
            self.pages[url] = {"nom": _texte(d.get("name") or ""), "car": car, "lignes": lignes, "lieu": lieu}
        return self.pages[url]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            url = p["url"]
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
            o, a = self._analyser(plante, url, page, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, url, page, aujourdhui):
        titre, car = page["nom"] or url, page["car"]
        genre, espece, var_site = car.get("Genre", ""), car.get("Espèce", ""), car.get("Variété", "")
        # Fiche où l'épithète est rangée dans « Variété » (ex. Crithmum / maritimum) : la prendre comme espèce
        if not espece and M.norm(var_site) == M.norm(plante.espece) and M.norm(genre) == M.norm(plante.genre):
            espece, var_site = var_site, ""
        latin = " ".join(x for x in (genre, espece) if x)
        notes_page = []
        if not latin:
            return [], [(url, f"Pas de nom latin sur la fiche « {titre} » : aucun prix relevé")]
        if M.latin_sur_fiche(plante, [latin]):
            equiv = M.equivalence_utilisee(plante, [latin])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [latin])
            # « Vinca minor » n'est pas une faute de frappe de Vinca major : c'est une autre plante de la BDD
            autre = M.especes_bdd().get(M.norm(genre), {}).get((M.norm(espece).split() or [""])[0])
            if approche and autre and autre[0] != plante.id:
                approche = None
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif (M.norm(genre) == M.norm(plante.genre) and not M.norm(espece)
                  and M.variete_fiches(plante, f"{var_site} {titre}")):
                notes_page.append(f"Espèce absente de la fiche (« {latin} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                ecrit = f"{latin} {var_site}".strip()
                return [], [(url, f"Nom latin « {ecrit} » (fiche « {titre} ») différent de {plante.nom_latin}")]
        if M.est_melange(titre) or MELANGE.search(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete = M.variete_fiches(plante, var_site) or M.variete_fiches(plante, titre)
        if not variete and var_site:
            variete = var_site.strip(" '\"‘’")
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        lieu = page.get("lieu", "")
        if not lieu:
            notes_page.append("Lieu d'expédition non lu")

        lignes = []
        for v in page["lignes"]:
            notes = list(notes_page)
            brut = v["titre"]
            cont = _contenant(brut, url)
            nb = lot(brut)
            if nb:
                notes.append(f"lot de {nb}")
            if not cont:
                notes.append(f"Format non reconnu : « {brut} »" if brut else "Format non indiqué")
            if v["barre"] and v["prix"] and v["barre"] > v["prix"]:
                notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            # « Pot de 3L - Echelle bambou 60/120 cm » : le tuteur n'est pas une hauteur de plante
            f = _forme(brut)
            if re.search(r"tuteur|[ée]chelle|bambou", brut, re.I):
                h = hauteur(brut) or f
                notes.append(re.sub(r"^.*?[-_]\s*", "", brut, count=1).strip() or brut)
            else:
                # forme et hauteur ensemble : « Double U » et « Demi-tige » de 150/175 cm n'ont pas le même prix
                h = ", ".join(x for x in (f, _hauteur(brut)) if x)
            m = re.search(r"\btronc\s*(\d+)\s*/\s*(\d+)", brut, re.I)
            if m:
                notes.append(f"Hauteur du tronc {m.group(1)}-{m.group(2)} cm")
            m = re.search(r"\b(\d+)\s*ans?\b", brut, re.I)
            if m:
                notes.append(f"Âge : {m.group(1)} an{'s' if int(m.group(1)) > 1 else ''}")
            if re.search(r"label rouge", brut, re.I):
                notes.append("Label Rouge")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(v["prix"]),
                      "EUR", cont, "En stock" if v["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h)
            o.expedie_de = lieu
            o.precision = "Label Rouge" if "Label Rouge" in notes else ""
            o.tri = taille_contenant(cont) * 1000 + float(v["prix"] or 0)
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        # Label Rouge (même arbre, même pot, plus cher) : écrit seulement quand un autre format de la page a le même libellé et un autre prix ;
        # ailleurs le libellé, donc l'historique des prix, ne change pas
        jumelles = [o for o in lignes if getattr(o, "precision", "") and any(
            (x.contenant, x.hauteur_forme) == (o.contenant, o.hauteur_forme) and x.prix != o.prix for x in lignes)]
        for o in jumelles:
            o.hauteur_forme = ", ".join(x for x in (o.hauteur_forme, o.precision) if x)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "", expedie_de=lieu)], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
