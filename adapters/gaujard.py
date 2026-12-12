"""Adaptateur Pépinière Gaujard (https://www.gaujard.fr, PrestaShop 1.6, rosiers et arbres fruitiers bio, Allier).

Périmètre : la catégorie « Fruitiers rares et originaux » (/50-fruitiers-rares-et-originaux, ≈ 100 fiches sur une seule
page, sans pagination) ; d'autres catégories peuvent être ajoutées à CATEGORIES. Pas de sitemap déclaré dans robots.txt.
robots.txt impose Crawl-delay: 120 (respecté par ClientPoli) : 2 minutes par page. La liste des fiches est mise en cache
7 jours, ainsi que les données lues sur chaque fiche (cache/), pour ne pas relire une fiche déjà vue.
La liste ne donne que le nom français (« Asiminier (PAWPAW) Prima ») : pré-sélection par nom commun, autres noms ou genre,
puis le nom latin est vérifié sur la fiche, tableau « Fiche technique », ligne « Nom botanique ou variétale »
(« Asiminia triloba », « Acca sellowiana »).
Formats : tableau du module « displaycombinations » (une ligne par format : « Scion 1 an AB », « Touffe conventionnel »,
prix TTC, « En stock » ou non) ; la bulle d'aide du format précise souvent « livré en racines nues ».
Expédition (page « Livraison » lue le 12/12/2026) : aucun tarif publié (frais selon le prix ou le poids, au panier).
"""
import datetime as dt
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

NOM = "Pépinière Gaujard"
PREFIXE = "GAU"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.gaujard.fr"
CATEGORIES = [BASE + "/50-fruitiers-rares-et-originaux"]
DUREE_CACHE_JOURS = 7
NOTE_PORT = "port non publié (calculé au panier selon le prix ou le poids)"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix(txt):
    m = re.search(r"([\d\s.]+,\d{2}|[\d.]+)\s*€", txt or "")
    return m.group(1).replace(" ", "").replace(" ", "").replace(".", "").replace(",", ".") if m else ""


def lire_fiche(page):
    """Données utiles d'une fiche : titre, nom botanique, formats [(libellé, détail, prix TTC, en stock, texte stock)]."""
    titre = _texte((re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S) or [None, ""])[1])
    techn = {}
    t = re.search(r'class="table-data-sheet".*?</table>', page, re.S)
    for cle, val in re.findall(r"<tr[^>]*>\s*<td>(.*?)</td>\s*<td>(.*?)</td>", t.group(0) if t else "", re.S):
        techn[_texte(cle)] = _texte(val)
    formats = []
    for ligne in re.findall(r'<tr class="combi_.*?</tr>', page, re.S):
        lib = _texte((re.search(r'<p class="d_c_datas bulle">(.*?)</p>', ligne, re.S) or [None, ""])[1])
        detail = _texte((re.search(r'<div class="infos-bulle">(.*?)</div>', ligne, re.S) or [None, ""])[1])
        prix = _prix(_texte((re.search(r'<td class="td_price[^"]*">(.*?)</td>', ligne, re.S) or [None, ""])[1]))
        stock = _texte((re.search(r'<p class="availability_value">(.*?)</p>', ligne, re.S) or [None, ""])[1])
        vert = "bullet-green" in ligne
        formats.append({"libelle": lib, "detail": detail, "prix": prix,
                        "en_stock": vert or stock.lower().startswith("en stock"), "stock": stock})
    if not formats:  # produit sans déclinaison
        m = re.search(r'id="our_price_display"[^>]*>(.*?)</span>', page, re.S)
        dispo = re.search(r'itemprop="availability"[^>]*href="[^"]*/(\w+)"', page)
        formats.append({"libelle": "", "detail": "", "prix": _prix(_texte(m.group(1))) if m else "",
                        "en_stock": bool(dispo and dispo.group(1).lower() == "instock"), "stock": ""})
    desc = _texte((re.search(r'id="short_description_content"[^>]*>(.*?)</div>', page, re.S) or [None, ""])[1])
    return {"titre": titre, "botanique": techn.get("Nom botanique ou variétale", ""),
            "synonymes": techn.get("Synonymes", ""), "description": desc, "formats": formats}


def _latin_genre_approche(plante, texte):
    """Genre écrit à une lettre près, espèce exacte (« Asiminia triloba » pour Asimina triloba)."""
    mots = M.norm(texte).split()
    g, e = M.norm(plante.genre), M.norm(plante.espece)
    for i in range(len(mots) - 1):
        if mots[i + 1] == e and mots[i] != g and M._distance(mots[i], g) <= 1:
            return f"{mots[i].capitalize()} {mots[i + 1]}"
    return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("gaujard", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.fiches = None
        self.f_cache = os.path.join(config.DOSSIER_CACHE, "fiches_gau.json")
        self.cache = {}
        if os.path.exists(self.f_cache):
            with open(self.f_cache, encoding="utf-8") as fh:
                limite = (dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)).isoformat()
                self.cache = {u: d for u, d in json.load(fh).items() if d.get("lu_le", "") >= limite}

    # ---------- index (pages de catégorie) ----------
    def _index(self):
        if self.fiches is not None:
            return self.fiches
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        f = os.path.join(config.DOSSIER_CACHE, "index_gau.json")
        if os.path.exists(f):
            with open(f, encoding="utf-8") as fh:
                d = json.load(fh)
            if d.get("lu_le", "") >= (dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)).isoformat() \
                    and d.get("categories") == CATEGORIES:
                self.fiches = d["fiches"]
                log.info("Index lu depuis le cache %s (%d fiches)", f, len(self.fiches))
                return self.fiches
        fiches, vus = [], set()
        for cat in CATEGORIES:
            page = self.http.get(cat).text
            for url, nom in re.findall(r'class="product-name"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page, re.S):
                ident = (re.search(r"/(\d+)-[^/]*\.html", url) or [None, url])[1]
                if ident in vus:
                    continue
                vus.add(ident)
                fiches.append({"url": url, "nom": _texte(nom)})
        with open(f, "w", encoding="utf-8") as fh:
            json.dump({"lu_le": dt.date.today().isoformat(), "categories": CATEGORIES, "fiches": fiches}, fh,
                      ensure_ascii=False)
        log.info("Index du catalogue : %d fiches", len(fiches))
        self.fiches = fiches
        return fiches

    def candidats(self, plante):
        """Nom commun ou autre nom dans le nom du produit, genre ou nom latin dans le nom ou l'adresse, ou même début
        de mot (6 lettres) que le nom commun (« Myrtille » pour « Myrtillier américain »)."""
        noms = [plante.nom_commun] + plante.autres_noms
        prefixes = {M.norm(n).split()[0][:6] for n in noms if len(M.norm(n).split()[0] if M.norm(n) else "") >= 6}
        res = []
        for p in self._index():
            tn = M.norm(p["nom"] + " " + p["url"].rsplit("/", 1)[-1].replace("-", " "))
            premier = (M.norm(p["nom"]).split() or [""])[0]
            if M.candidat_nom_commun(plante, p["nom"]) or M.contient(tn, plante.genre) \
                    or any(M.contient(tn, n) for n in M.noms_latins(plante)) or premier[:6] in prefixes:
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def _fiche(self, url):
        if url not in self.cache:
            d = lire_fiche(self.http.get(url).text)
            d["lu_le"] = dt.date.today().isoformat()
            self.cache[url] = d
            with open(self.f_cache, "w", encoding="utf-8") as fh:
                json.dump(self.cache, fh, ensure_ascii=False)
        return self.cache[url]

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

    def _variete(self, plante, titre, botanique):
        """Variété : celle de l'onglet Fiches citée, sinon un cultivar entre guillemets, sinon ce qui suit le nom
        commun dans le titre (« Asiminier (PAWPAW) Prima » -> « Prima », parenthèses et ® retirés)."""
        for txt in (titre, botanique):
            v = M.variete_fiches(plante, txt)
            if v:
                return v, True
        for txt in (botanique, titre):
            c = M.cultivar_cite(txt)
            if c:
                return c, False
        v, connue = M.variete_du_titre(plante, titre)
        if not v:  # le nom commun du produit n'est pas celui de la BDD (« Kiwi/Kiwaï Ken's red ») : on retire le 1er mot
            v = " ".join(titre.split()[1:])
        v = re.sub(r"\(.*?\)|[®™]", " ", v)
        v = re.sub(r"\s+", " ", v).strip(" -/'\"‘’")
        return v, connue and not v

    def _analyser(self, plante, url, aujourdhui):
        d = self._fiche(url)
        titre, bot = d["titre"], d["botanique"]
        textes = [bot, d["synonymes"], titre]
        notes_page = []
        if M.latin_sur_fiche(plante, textes, url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [bot]) or _latin_genre_approche(plante, bot)
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif bot and M.autre_espece(plante, bot):
                return [], []  # autre espèce (dans la BDD) : écartée sans anomalie
            elif not M.contient(M.norm(bot), plante.genre):
                return [], []  # autre genre (pré-sélection par nom commun trop large) : écarté sans anomalie
            elif M.variete_fiches(plante, titre):
                notes_page.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Fiche « {titre} » : nom botanique « {bot} », {plante.nom_latin} absent")]
        sexe = re.search(r"\((m[âa]le|femelle)\)", titre, re.I)
        if sexe:
            notes_page.append(f"Plant {sexe.group(1).lower()}")
        variete, connue = self._variete(plante, titre, bot)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for f in d["formats"]:
            lib = re.sub(r"\s+", " ", f["libelle"]).strip()
            cont = contenant(f"{lib} {f['detail']}")
            notes = list(notes_page)
            if re.search(r"\bAB\b|\bbio\b", lib, re.I):
                notes.append("Agriculture biologique (AB)")
            if f["detail"]:
                notes.append(f"Format : {f['detail'][:150]}")
            if not cont:
                notes.append(f"Format non reconnu (« {lib or titre} »)")
            notes.append(NOTE_PORT)
            forme = re.sub(r"\b(AB|bio|conventionnel)\b", "", lib, flags=re.I).strip(" -")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(f["prix"] or None),
                      "EUR", cont, "En stock" if f["en_stock"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, forme)
            o.tri = taille_contenant(cont) * 1000 + float(f["prix"] or 0) / 1000
            lignes.append(o)
        en_stock = [o for o in lignes if o.disponibilite == "En stock" and o.prix]
        if not en_stock:
            o = lignes[0]
            stock = next((f["stock"] for f in d["formats"] if f["stock"]), "")
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", o.contenant,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock" + (f" (« {stock} »)" if stock else "")]),
                          nom_latin, o.hauteur_forme)], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
