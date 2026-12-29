"""Adaptateur Jardin Tropic (https://jardintropic.com), boutique PrestaShop.

Méthode : sitemap public du module ets_seo (/module/ets_seo/sitemap -> /sitemap/product/N.xml,
titres « Nom latin 'Variété' – Nom commun » ou « Nom commun (Nom latin) ») pour trouver les fiches ;
la recherche du site est interdite par robots.txt. Sur chaque fiche, l'attribut data-product
(JSON PrestaShop) donne prix, prix barré, stock et format de la déclinaison choisie ; les autres
déclinaisons (liste déroulante ou boutons group[n]) sont lues avec ?group[n]=<valeur> en GET.
"""
import datetime as dt
import html
import json
import logging
import os
import re
from urllib.parse import quote

import config
from core import matching as M
from core.formatting import (Offre, contenant, forme, hauteur, prix_fr, repartis,
                             taille_contenant)
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Jardin Tropic"
PREFIXE = "JTR"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://jardintropic.com"
SITEMAP = BASE + "/module/ets_seo/sitemap"
CDATA = r"(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?"
EN_STOCK = {"available", "last_remaining_items"}


def _repare(t):
    """Texte déjà mal encodé dans les données du site (UTF-8 lu comme du Windows-1252 : « Ã˜ » pour « Ø »,
    « dâ€™intÃ©rieur » pour « d'intérieur »), rendu tel quel dans les notes et les formats."""
    if re.search(r"Ã|â€|Â", t):
        try:
            return t.encode("cp1252").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return t
    return t


def _txt(x):
    t = _repare(html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or ""))))
    return re.sub(r"\s+", " ", t).replace("\xa0", " ").strip()


def _format(desc):
    """« Pot de 7 litres – 100/120 cm » -> texte compris par core.formatting."""
    d = re.sub(r"(\d+(?:[.,]\d+)?)\s*(?:litres?\b|l\b\.?)", r"\1L", desc, flags=re.I)
    # spécimens : « 180L - 200/250cm », « M.102 cm.- 375 l. coupe haute 400-450 cm. » (M. = diamètre du contenant)
    d = re.sub(r"^\s*M\.\s*\d+\s*cm\.?\s*-?\s*", "", d)
    if not re.search(r"\bpot\b|godet|conteneur|motte", d, re.I):
        d = re.sub(r"(?<![\w.,])(\d+(?:[.,]\d+)?)L\b", r"Pot \1L", d, count=1)
    d = re.sub(r"(\d+)\s*/\s*(\d+)\s*cm", r"hauteur \1-\2 cm", d, flags=re.I)
    if "hauteur" not in d.lower():
        d = re.sub(r"(\d+)\s*-\s*(\d+)\s*cm", r"hauteur \1-\2 cm", d, count=1, flags=re.I)
    return d


def _format_titre(nom):
    """Fiche sans déclinaison : la taille est dans le titre (« Ficus Lyrata - Ø27 cm - H. 100 cm », « … - 80Cm »,
    « … - 50 cm - 70 cm - Ø19 », « Ø14cm - ↕120cm »). Diamètre du pot -> « Pot N cm », hauteur -> « hauteur N cm »
    (sans cela, 704 offres du site restaient sans contenant ni hauteur : « Plusieurs prix sans taille » du comparateur)."""
    d = re.sub(r"\bTaille du pot\s*:?\s*(\d+)\s*cm", r"Pot \1 cm", nom, flags=re.I)
    d = re.sub(r"[Ø⌀]\s*(\d+(?:[.,]\d+)?)\s*(?:cm)?", r"Pot \1 cm", d, flags=re.I)
    # « ↕25-30Cm », « H. 50 - 60 cm », « ↨65Cm »
    d = re.sub(r"(?:[↕↨]|\bH\.?)\s*(\d+)\s*-\s*(\d+)\s*cm", r"hauteur \1-\2 cm", d, flags=re.I)
    d = re.sub(r"[↕↨]\s*(\d+)\s*(?:cm)?", r"hauteur \1 cm", d, flags=re.I)
    d = re.sub(r"\bH\.?\s*(\d+)\s*cm", r"hauteur \1 cm", d, flags=re.I)
    if "hauteur" not in d.lower():
        d2 = re.sub(r"(?<!Pot )(?<![\d.,/])(\d{2,3})\s*(?:cm\s*)?-\s*(\d{2,3})\s*cm\b", r"hauteur \1-\2 cm", d, count=1, flags=re.I)
        if d2 == d:
            d2 = re.sub(r"(?<!Pot )(?<![\d.,/])(\d{2,3})\s*cm\b", r"hauteur \1 cm", d, count=1, flags=re.I)
        d = d2
    return d


def _precision(fmt):
    """Ce qui distingue deux options de même pot et de même hauteur (24/12/2026). « T450-500 cm. Tr. 225-250 cm. » -> « fût
    225-250 cm » ; « tronc A 100-130 cm - tronc B 10-50 cm » -> « 2e fût 10-50 cm » ; « … multi troncs » -> « multitroncs » ;
    « Motte exemplaire unique », « 1Motte exemplaire unique » (sujets numérotés, plus chers) -> « exemplaire unique (numéroté) »."""
    m = re.search(r"\bTr\.?\s*(\d+)\s*[-/]\s*(\d+)\s*cm", fmt)
    if m:
        return f"fût {m.group(1)}-{m.group(2)} cm"
    m = re.search(r"\btronc B\s*(\d+)\s*[-/]\s*(\d+)", fmt, re.I)
    if m:
        return f"2e fût {m.group(1)}-{m.group(2)} cm"
    if re.search(r"\bmulti[ -]?troncs?\b", fmt, re.I):
        return "multitroncs"
    m = re.match(r"\s*(\d*)\s*Motte exemplaire unique\b", fmt, re.I)
    return "exemplaire unique" + (" numéroté" if m.group(1) else "") if m else ""


def _tronc_total(fmt):
    """(hauteur du tronc, hauteur totale) d'un palmier ou d'un olivier (26/12/2026) : « 80L tronc 140/160 cm - total 200/250cm » ->
    (« 140-160 cm », « 200-250 cm ») ; « tronc 90/100 cm - 175/200cm » : la seconde taille est le total ; « Tige de 80 L 200/225 cm -
    total 250/300 cm » aussi. Total vide : la page ne donne que le tronc. (« », « ») : rien à lire. « Tour du tronc », « périmètre de
    tronc » et « Tr. 225-250 » (déjà lus ailleurs) ne sont pas concernés."""
    taille = r"(\d+)\s*[/-]\s*(\d+)\s*cm"
    total = re.search(r"\btotal\s*:?\s*" + taille, fmt, re.I)
    tronc = re.search(r"(?<!de )(?<!du )\b(?:tronc|stipe)(?:\s+(?:de|A))?\s*:?\s*" + taille, fmt, re.I)
    if total and not tronc:
        tronc = re.search(taille, fmt[:total.start()], re.I)
    if tronc and not total and not re.search(r"\btronc B\b", fmt, re.I):
        total = re.search(taille, fmt[tronc.end():], re.I)
    return tuple(f"{m.group(1)}-{m.group(2)} cm" if m else "" for m in (tronc, total))


def _format_option(fmt):
    """Option dont le nom reprend le titre du produit et la taille (« Ficus Lyrata - Ø21cm - ↕100cm ») : même lecture
    que le titre. « Anthurium Red - Ø17cm - ↕55cm - Ø12cm - ↕40cm » : la première taille est celle du titre, la dernière
    celle de l'option (22/12/2026 : ces options restaient sans contenant ni hauteur)."""
    diametres = list(re.finditer(r"[Ø⌀]\s*\d", fmt))
    if len(diametres) > 1:
        fmt = fmt[diametres[-1].start():]
    elif not diametres and not re.search(r"[↕↨]", fmt) and (contenant(_format(fmt)) or hauteur(_format(fmt))):
        return fmt  # « Pot de 7 litres – 100/120 cm » : compris par _format
    return _format_titre(fmt)


def _taille_adresse(url):
    """(contenant, hauteur) écrits en toutes lettres dans l'adresse (« …-pot-19-cm-hauteur-80-85-cm ») : le site coupe
    les titres longs, pas toujours l'adresse. Rien d'autre n'est lu : « -o105cm » est un pot de 10,5 cm dont la virgule
    a disparu, donc jamais « -oNcm », ni un pot de plus de 50 cm ; hauteur coupée (« -hauteur-15-2 ») ignorée."""
    # « …-pot-12-c » : adresse coupée au milieu de « cm », seulement en toute fin et pour deux chiffres (29/12/2026)
    m = (re.search(r"-pot-(\d{1,2})-cm(?:-hauteur-(\d{1,3})(?:-(\d{1,3}))?-cm)?(?=-|$)", url)
         or re.search(r"-pot-(\d\d)-c()()$", url))
    if not m or not 5 <= int(m.group(1)) <= 50:
        return "", ""
    h = f"{m.group(2)}-{m.group(3)} cm" if m.group(3) else f"{m.group(2)} cm" if m.group(2) else ""
    return f"Pot {m.group(1)} cm", h


def _est_bulbe(nom, url):
    """« … - Calibre 11/12 », « … - Bulb Size 6/7 » : bulbes à planter, sans pot (titre coupé : lu dans l'adresse)."""
    return bool(re.search(r"\bcalibre\b|\bbulb size\b", f"{nom} {url.replace('-', ' ')}", re.I))


def _nettoie_latin(t):
    """« Persea americana var.topa topa ADULTE » -> « Persea americana Topa topa » (mentions commerciales ôtées)."""
    q = re.search(r"^(.*?)\s*[‘'’\"]([^‘'’\"]+)[‘'’\"]?", t)
    if q:  # « Musa acuminata × balbisiana ‘Blue Java’ » : la variété est entre guillemets
        return " ".join(q.group(1).split()[:2]) + f" '{q.group(2).strip()}'"
    t = re.sub(r"\b(?:var|cv|subsp|ssp)\.\s*", " ", t, flags=re.I)
    t = re.sub(r"\b(?:ADULTE|SP[EÉ]CIMEN|XXL|de greffe|greff[ée]e?(?: et clon[ée]e?)?|clon[ée]e?)\b", " ", t, flags=re.I)
    t = re.sub(r"\s+(?:à|aux?|avec|pour)\s.*$", "", t)
    return re.sub(r"\s+", " ", t).strip()



def lot_jardintropic(fmt, nom, url):
    """Vrai lot chez Jardin Tropic, lu dans l'option, le titre puis l'adresse (le site coupe les titres longs) :
    « lot de 3 », « Lot de 8 X 6 » (= 48), « 24X Tulipa… », « … - 12 plantes », « … - 2 pièces », « 6 X Ø12 cm ».
    « Par 14/15cm » (circonférence) et « 2 pieds » (même pot) ne sont pas des lots. Duo de deux espèces
    (« Aloe Spider/Hylocereus - 2 pièces ») : pas de prix par plante, rien n'est noté."""
    for t in (fmt, nom, url.rsplit("/", 1)[-1].replace("-", " ")):
        t = t or ""
        m = re.search(r"\blots?\s+de\s+(\d+)(?:\s*x\s*(\d+)\b(?!\s*cm))?", t, re.I)
        if m:
            n = int(m.group(1)) * int(m.group(2) or 1)
        else:
            m = (re.search(r"\b(\d+)\s*x\s*Ø\s*\d", t, re.I)                    # « 1X 6 Pack … - 6 X Ø7 Cm »
                 or re.match(r"\s*(\d+)\s*x\s+(?!\d)", t, re.I)                 # « 24X Tulipa … », « 12 x - … »
                 or re.search(r"(?:^|[-–|]\s*|(?<=[a-z]) )(\d+)\s+(?:plantes|pi[eè]ces)\b", t, re.I))
            if m and re.search(r"[a-z]/[a-z]|\bterrarium\b", nom, re.I):
                return None
            n = int(m.group(1)) if m else 0
        if n > 1:
            return n
    return None


# Coloris variés d'une même plante, écartés partout (décision du propriétaire, 22/12/2026) : « Tulipa Ballade en mélange »,
# « Narcissus Double Mix - … », « Assortiment de Fritillaria » ; de même les arbres fruitiers 'Duo Cherry', 'Duo-Plum',
# 'Duo-Pear' et l'Hibiscus TRIO (« Peperomia Duo Rosso » est une seule variété, gardée). Un nom de variété qui contient « Mix » ('Mix Max') est gardé.
MELANGE = re.compile(r"\ben m[ée]lange\b|\bassortiment de\b|\bvari[ée]e?s\b|\bmix\b(?=\s*(?:-|$))"
                     r"|\bduo\b(?! rosso)|\btrio\b", re.I)


def kit_jardintropic(nom):
    """Terrarium à monter ou assortiment de plantes DIFFÉRENTES (écartés, décision du propriétaire du 22/12/2026) : le
    prix n'est celui d'aucune des plantes. Gardés : lots d'une même plante, « Assortiment de Thunbergia », plante seule
    avec pot, panier ou système d'arrosage (« Easyplant »), petite plante « Terrarium Plant »."""
    if re.search(r"\bterrarium\b|\bbocaux\b", nom, re.I) and \
            re.search(r"\b(?:kit|set|diy|recharge|duo)\b|faire soi-m[eê]me", nom, re.I):
        return True
    if re.search(r"\bplant set\b.*\b\d+ plants\b|(?:&|\+|\bet)\s*plantes? (?:succulente|verte)", nom, re.I):
        return True
    if re.search(r"\w{4,}/[A-Z]\w{3,} .*\b\d+ pi[eè]ces\b", nom):  # « Aloe Spider/Hylocereus Undatus Duo - 2 pièces »
        return True
    if re.search(r"\b[Ll]ot de plantes\b.*&\s*[A-Z][a-z]{3,}", nom):  # « … Orchidée Phalaenopsis … & Calathea Makoyana »
        return True
    # cas tranchés le 22/12/2026 : lots de 3 mini-plantes « Love » (mélange), plantes en « Bolglas », un prix pour 3 tailles
    if re.search(r"\b(?:lot de|set of) \d+\b.*\bmini[- ]pot\b|\bbolglas\b|^\s*kit\b.*\b\d+ tailles\b", nom, re.I):
        return True
    # « Lot avantageux XXL - Kentia 200 cm, Strelitzia Nicolai 225 cm, … » (mais « Lot avantageux - 2 orchidées … » gardé)
    separateurs = r"(?:\+|/|&|,)" if re.match(r"\s*lot avantageux", nom, re.I) else r"(?:\+|/|&)"
    # « Strelitzia Nicolai … + Monstera Deliciosa … » : un autre nom de genre après + / &
    return any(M.norm(g) in M.especes_bdd() for g in re.findall(separateurs + r"\s*([^\W\d_]+)", nom))


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("jardintropic", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.entrees = None

    # ---------- sitemap ----------
    def _sitemap(self):
        if self.entrees is not None:
            return self.entrees
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        cache = os.path.join(config.DOSSIER_CACHE, f"sitemap_jardintropic_{dt.date.today():%Y-%m-%d}.json")
        if os.path.exists(cache):
            with open(cache, encoding="utf-8") as f:
                self.entrees = json.load(f)
            return self.entrees
        index = self.http.get(SITEMAP).text
        entrees, vus = [], set()
        for loc in re.findall(rf"<loc>{CDATA}</loc>", index, re.S):
            loc = html.unescape(loc.strip())
            if "/sitemap/product/" not in loc:
                continue
            xml = self.http.get(loc).text
            for bloc in re.findall(r"<url>(.*?)</url>", xml, re.S):
                u = re.search(rf"<loc>{CDATA}</loc>", bloc, re.S)
                t = re.search(rf"<image:title>{CDATA}</image:title>", bloc, re.S)
                if u and u.group(1).strip() not in vus:
                    vus.add(u.group(1).strip())
                    entrees.append([u.group(1).strip(), _txt(t.group(1)) if t else ""])
        with open(cache, "w", encoding="utf-8") as f:
            json.dump(entrees, f, ensure_ascii=False)
        log.info("Sitemap : %d fiches", len(entrees))
        self.entrees = entrees
        return entrees

    def candidats(self, plante):
        vus, res = set(), []
        for url, titre in self._sitemap():
            mode = M.est_candidat(plante, titre, url)
            if mode and url not in vus:
                vus.add(url)
                res.append((url, titre, mode))
        if not res:  # repli : nom commun et autres noms (le nom latin est vérifié sur la fiche)
            for url, titre in self._sitemap():
                if titre and M.candidat_nom_commun(plante, titre) and url not in vus:
                    vus.add(url)
                    res.append((url, titre, "nom commun"))
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche produit ----------
    @staticmethod
    def _donnees(page):
        for x in re.findall(r'data-product="([^"]+)"', page):
            try:
                d = json.loads(html.unescape(x))
            except ValueError:
                continue
            if isinstance(d, dict) and "price_amount" in d:
                return d
        return None

    @staticmethod
    def _choix(page):
        """[(groupe, valeur)] de toutes les déclinaisons proposées (listes et boutons)."""
        m = re.search(r'class="[^"]*\bproduct(?:-|__)variants\b', page)  # « product-variants » ou « product__variants » (2026-11)
        if not m:
            return []
        i = m.start()
        f = re.compile(r'class="[^"]*\bproduct(?:-|__)add-to-cart\b').search(page, i)
        bloc = page[i: f.start() if f else i + 30000]
        res = []
        for s in re.finditer(r'<select[^>]*name="group\[(\d+)\]"[^>]*>(.*?)</select>', bloc, re.S):
            for v in re.findall(r'<option value="(\d+)"', s.group(2)):
                res.append((s.group(1), v))
        for m in re.finditer(r'<input[^>]*name="group\[(\d+)\]"[^>]*value="(\d+)"', bloc):
            res.append((m.group(1), m.group(2)))
        return res

    def _lire(self, url):
        try:
            return self.http.get(url).text, None
        except InterditParRobots:
            return None, "Interdit par robots.txt, non lu"
        except Exception as e:
            if e.__class__.__name__ == "Bloque":
                raise
            code = getattr(getattr(e, "response", None), "status_code", None)
            if code in (404, 410):
                return None, f"Fiche retirée du site (HTTP {code})"
            return None, f"Erreur de lecture : {e.__class__.__name__}"

    def releve(self, plante, aujourdhui):
        """Renvoie (offres, anomalies)."""
        offres, anomalies = [], []
        cands = self.candidats(plante)
        log.info("%s %s : %d fiche(s) candidate(s)", plante.id, plante.nom_latin, len(cands))
        for url, _titre, mode in cands:
            page, err = self._lire(url)
            if err:
                anomalies.append((url, err))
                continue
            o, a = self._analyser(plante, url, page, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        elif config.MAX_LIGNES_PAR_PLANTE:
            offres, coupe = repartis(offres, config.MAX_LIGNES_PAR_PLANTE)
            if coupe:
                offres[-1].notes = "; ".join(x for x in [offres[-1].notes, "autres formats disponibles"] if x)
        return offres, anomalies

    @staticmethod
    def _complete(cont, h, nom, url, desc=""):
        """Fiche à un seul format : ce que le titre (coupé par le site) ne dit pas, lu dans l'adresse, puis à la ligne
        « Taille du pot : Ø 7 cm » de la description ; bulbes."""
        cont_a, h_a = _taille_adresse(url)
        if cont in ("", "Pot") and cont_a:
            cont = cont_a
        if not h and cont == cont_a:
            h = h_a or None
        if cont in ("", "Pot"):
            m = re.search(r"Taille du pot\s*:\s*Ø?\s*(\d+(?:[.,]\d+)?)\s*cm", desc, re.I)
            cont = f"Pot {m.group(1)} cm" if m else cont
        if not cont and _est_bulbe(nom, url):
            cont = "Bulbe"
        return cont, h

    def _analyser(self, plante, url, page, aujourdhui):
        d = self._donnees(page)
        if not d:
            return [], [(url, "Pas de données produit (data-product) : page catégorie ou article")]
        nom = _txt(d.get("name", ""))
        h1 = _txt(" ".join(re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S)[:3]))
        sci = re.search(r"Nom scientifique\s*:?\s*</strong>(.*?)</p>", html.unescape(d.get("description") or ""), re.S)
        textes = [nom, h1, _txt(d.get("description_short", "")), _txt(sci.group(1)) if sci else ""]
        if re.search(r"artificiel|artificial|kunst", f"{nom} {url}", re.I):
            return [], [(url, f"Plante artificielle (« {nom} ») : aucun prix relevé")]
        if kit_jardintropic(nom):
            return [], [(url, f"Terrarium ou kit de plantes différentes (« {nom} ») : aucun prix relevé")]
        if MELANGE.search(nom):
            return [], [(url, f"Coloris ou variétés en mélange (« {nom} ») : aucun prix relevé")]
        notes_prod = []

        var_fiches = M.variete_fiches(plante, nom)
        if not M.latin_sur_fiche(plante, textes, url=url, titre=nom):
            approche = M.latin_approche(plante, textes)
            if approche:
                notes_prod.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(" ".join(textes)), plante.genre) and var_fiches:
                notes_prod.append(f"Espèce absente de la fiche (genre {plante.genre} seul) ; "
                                  f"rapproché par la variété {var_fiches} de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {nom} » : aucun prix relevé")]
        eq = M.equivalence_utilisee(plante, textes)
        if eq:
            notes_prod.append(f"Nom latin écrit {eq} sur le site")
        if re.search(r"seconde vie", nom, re.I):
            notes_prod.append("Offre « Seconde vie » (plante déclassée vendue moins cher)")

        # partie latine du titre : « Latin 'Var' – Nom commun », « Nom (Latin) » ou « NOM : Latin var. X »
        nom_v = re.sub(r"^seconde vie\s+", "", nom, flags=re.I)
        morceaux = [x.strip() for x in re.split(r"\s+[–—-]\s+|\s*:\s+|[()]", nom_v) if x.strip()]
        latin = _nettoie_latin(next((x for x in morceaux if M.contient(M.norm(x), plante.genre)), nom_v))
        if M.est_melange(nom):
            notes_prod.append(f"Lot/mélange de la même espèce (« {nom} »)")
            variete, connue = "Mélange", False
        else:
            variete, connue = M.variete_du_titre(plante, latin)
            # « var. Lamb Hass » ne doit pas devenir « Hass » (variété de l'onglet Fiches contenue dans le nom)
            brut = next((r for n in M.noms_latins(plante) for r in [M._apres(latin, n)] if r), "")
            brut = brut.strip(" '\"‘’")
            if connue and brut and M.norm(brut) != M.norm(variete):
                variete, connue = brut, False
            variete = re.sub(r"[®™*]", "", variete)
            variete = re.sub(r"^(?:var\.?|ssp\.?|subsp\.?|cv\.?)\s+", "", variete.strip(" '\"‘’"),
                             flags=re.I).strip(" '\"‘’")
        if variete and variete != "Mélange" and not connue:
            notes_prod.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete and variete != "Mélange" else plante.nom_latin
        variete_col = variete or "Espèce type"

        # une donnée par déclinaison : celle de la page, puis chaque autre valeur de chaque groupe
        donnees, ids = [d], {d.get("id_product_attribute")}
        choisis = {str(a.get("id_attribute")) for a in (d.get("attributes") or {}).values()}
        for g, v in self._choix(page):
            if v in choisis:
                continue
            p2, err = self._lire(f"{url}?{quote(f'group[{g}]')}={v}")
            d2 = self._donnees(p2) if p2 else None
            if d2 and d2.get("id_product_attribute") not in ids:
                ids.add(d2.get("id_product_attribute"))
                donnees.append(d2)

        lignes = []
        for x in donnees:
            attrs = list((x.get("attributes") or {}).values())
            fmt = " - ".join(a.get("name", "") for a in attrs if not re.search(r"couleur", a.get("group", ""), re.I))
            couleurs = [a.get("name", "") for a in attrs if re.search(r"couleur", a.get("group", ""), re.I)]
            option = bool(fmt.strip())
            if not option:  # fiche sans déclinaison : format écrit dans le titre
                fmt = _format_titre(nom)
            dispo = "En stock" if x.get("availability") in EN_STOCK and (x.get("quantity") or 0) > 0 else "Rupture"
            notes = list(notes_prod)
            tronc = re.search(r"p[ée]rim[eè]tre de tronc\s*([\d/ -]+)\s*cm", fmt, re.I)
            if tronc:
                notes.append(f"Circonférence du tronc {tronc.group(1).strip()} cm")
                fmt = fmt.replace(tronc.group(0), "")
            # « Per. 025/030 cm » ou « Par 14/15cm » : tour du tronc, jamais un lot (relevé du 23/11/2026 :
            # « Par 14/15cm » lu comme un lot de 14, hibiscus de 2,5 m à 17,79 € au lieu de 249,05 €)
            per = re.search(r"\bP[ae]r\.?\s*0*(\d+)\s*/\s*0*(\d+)\s*cm\.?", fmt, re.I)
            if per:
                notes.append(f"Circonférence du tronc {per.group(1)}/{per.group(2)} cm")
                fmt = fmt.replace(per.group(0), "")
            # « 2 pieds », « plusieurs pieds » : plusieurs pieds dans le même pot, une seule plante achetée
            pieds = re.search(r"\b(\d+|plusieurs)\s*pieds\b", f"{fmt} {nom}", re.I)
            if pieds:
                notes.append(f"{pieds.group(1).capitalize()} pieds dans le même pot")
            # « Péri 50/60 », « peri de tronc 60/70cm » : même tour du tronc, écrit autrement
            peri = re.search(r"\bp[ée]ri\b\.?(?:\s*de\s*tronc)?\s*(\d+)\s*/\s*(\d+)(?:\s*cm)?", fmt, re.I)
            if peri:
                notes.append(f"Circonférence du tronc {peri.group(1)}/{peri.group(2)} cm")
                fmt = fmt.replace(peri.group(0), "")
            df = _format(_format_option(fmt) if option else fmt)
            cont, h, f = contenant(df), hauteur(df), forme(df)
            if not option:
                cont, h = self._complete(cont, h, nom, url, _txt(d.get("description")))
            tronc_h, total_h = _tronc_total(fmt) if option else ("", "")
            if tronc_h:   # le tronc n'est pas la hauteur de la plante
                h = total_h or f"tronc {tronc_h}"
                f = None if f == "Tige" else f   # « Tige de 80 L » : le stipe
                if total_h:
                    notes.append(f"Hauteur du tronc : {tronc_h}")
            if h and f:
                notes.append(f"Forme : {f}")
            if couleurs:
                notes.append("Couleur : " + ", ".join(couleurs))
            n_lot = lot_jardintropic(fmt, nom, url)
            if n_lot:
                notes.append(f"lot de {n_lot}")
            prix = x.get("price_amount")
            avant = x.get("price_without_reduction")
            if x.get("has_discount") and avant and float(avant) > float(prix) + 0.005:
                notes.append(f"Prix barré avant promotion : {prix_fr(avant)}")
            if dispo == "En stock" and x.get("availability") == "last_remaining_items":
                notes.append("Derniers articles en stock")
            if re.search(r"importation", x.get("availability_message") or "", re.I):
                notes.append("Délai d'importation annoncé : 15/20 jours ouvrables")
            if not cont:
                notes.append(f"Format non reconnu : « {fmt} »")
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix), "EUR", cont,
                      dispo, "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin, h or f or "")
            o.precision = _precision(fmt) or (f"fût {tronc_h}" if tronc_h and total_h else "")
            o.tri = taille_contenant(cont) * 1000 + float(prix or 0)
            lignes.append(o)

        # Précision ajoutée seulement aux options qui se ressemblent (même pot, même hauteur, prix différents), en rupture comprises :
        # ailleurs le libellé ne change pas. « fût » et non « tronc » : ce mot ferait perdre au site la hauteur de la plante (PMP.taille)
        for o in lignes:
            o.jumelle = any(x is not o and (x.contenant, x.hauteur_forme) == (o.contenant, o.hauteur_forme) and x.prix != o.prix
                            for x in lignes)
        for o in lignes:
            if o.jumelle and o.precision:
                o.hauteur_forme = ", ".join(x for x in (o.hauteur_forme, o.precision) if x)

        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            n = " ; ".join(notes_prod + ["Aucun format en stock"])
            cont, h = "", ""  # plusieurs formats : aucun n'est retenu
            if len(lignes) == 1 and not d.get("attributes"):
                cont, h = lignes[0].contenant, lignes[0].hauteur_forme
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", cont, "Rupture", "",
                          aujourdhui, "", "À vérifier", n, nom_latin, h)], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
