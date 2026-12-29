"""Adaptateur Le Châtel des Vivaces (https://www.le-chatel-des-vivaces.com, PrestaShop, vivaces, arbustes, bambous).

Méthode : pas de robots.txt (404, tout est permis) ni de sitemap public ; la recherche du site (/recherche?s=)
est utilisée, avec le genre puis le nom commun. Elle est très tolérante (un mot inconnu renvoie tout le
catalogue) : seule la première page (100 fiches) est lue, et une fiche n'est candidate que si son titre ou son
adresse contient le genre, un nom latin ou un nom commun de la BDD.
Chaque fiche candidate est ouverte : le nom latin vient de la première ligne en gras de l'encadré
« fiche-variété » (« Geranium wallichianum ‘Rozanne’ — géranium vivace… »), sinon du titre <h1>.
Les formats (« Godet 9x9x10cm », « Lot de 3 godets », « Pot 3 L »), prix, prix barrés et disponibilités
viennent des cartes de déclinaisons (product-variants__card, « --out » = épuisé) ; une fiche sans déclinaison
prend le prix et la disponibilité des données produit (data-product).

Frais de port (confirmés au panier les 29/11 et 05/12/2026, France continentale, 69001) : chaque ligne porte le port à domicile le
moins cher (GLS ou Geodis) d'un panier ne contenant que ce format. La page Livraison (11,76 € de 1 à 3 godets, Geodis
seul au-delà de 24) n'est plus à jour. Offert dès 400 € (211 € de godets : 8,90). Voir data/frais_port.csv.
Formats sans achat en ligne (retrait à la pépinière seulement, constaté au panier ou écrit dans le nom du format) :
non relevés, signalés dans les anomalies.
Retrait sur place (26/12/2026) : la ligne de disponibilité du format choisi dit maintenant « En stock, uniquement disponible à la
pépinière ». L'offre est relevée sans port, avec « Retrait sur place » dans Notes (lu par le site). La ligne ne vaut que pour le format
choisi : les autres grands sujets en stock sont ouverts un à un (?group[N]=valeur). Le pied de toutes les pages parle aussi de
« retrait à la pépinière » : ne lire que cette ligne.
"""
import html
import json
import logging
import re
from urllib.parse import quote_plus

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, lot, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Le Châtel des Vivaces"
PREFIXE = "CDV"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.le-chatel-des-vivaces.com"
# Fiches sans plante (outils, terreaux, cartes cadeaux…), reconnues à leur titre
EXCLUS = re.compile(r"\b(carte cadeau|ch[eè]que cadeau|terreau|engrais|sécateur|secateur|gant|tuteur|paillage|"
                    r"arrosoir|livre)\b", re.I)
MINIATURE = re.compile(r'<a class="product-miniature__title" href="([^"]+)"[^>]*>(.*?)</a>', re.S)
# Port à domicile le moins cher (GLS ou Geodis), panier ne contenant que ce format, confirmé au panier (29/11 et 05/12/2026)
PORT_PETIT = 11.90       # 1 à 3 godets, lot de 3 ou pot 1,3 L : Geodis 11,90 (GLS 12,90)
PORT_LOT_GODETS = 11.30  # lot de 10 godets : Geodis seulement (4 godets à l'unité : GLS 8,90)
PORT_PAR_FORMAT = {      # arbustes, vivaces, palmiers (hors bambous)
    "Pot 2 L": 10.80, "Pot 2 à 3 L": 10.80, "Pot 3 L": 10.80, "Pot 3 à 4 L": 10.80,  # GLS (Geodis 16,30)
    "Pot 5 L": 10.08,         # GLS (Geodis 18,70), Laurus et Hydrangea (confirmé deux fois, moins que le pot 3 L)
    "Pot 7 L": 12.60, "Pot 7,5 L": 12.60, "Pot 7 à 10 L": 12.60, "Pot 10 L": 12.60, "Pot 12 L": 12.60,
    # 7-10 L (Elaeagnus) et 7,5 L (Cupressus) confirmés : GLS 12,60 (Geodis 18,70) ; 7, 10 et 12 L déduits
    "Pot 10 à 12 L": 12.60,   # GLS (Geodis 18,70), Nandina
    "Pot 15 L": 12.60,        # GLS (Geodis 21,10), Trachycarpus
    "Pot 15 à 18 L": 17.16,   # GLS (Geodis 23,16), Nandina
}
# Bambous (05/12/2026) : le port dépend de la plante. Phyllostachys (grands bambous traçants) : Geodis seulement,
# pot 5 L 18,70 et pot 10 L 21,10. Autres bambous (Fargesia, Pseudosasa, Arundinaria…) : comme les autres plantes, par GLS.
PORT_PHYLLOSTACHYS = {5.0: 18.70, 10.0: 21.10}
PORT_BAMBOU = {          # taille du pot (L) -> port
    0.12: 8.90,          # pot de 12 cm (Fargesia rufa) : GLS (Geodis 11,30)
    2.0: 10.08, 3.0: 10.08, 4.0: 10.08,  # GLS (Geodis 16,30)
    5.0: 10.08,          # déduit (10,08 constaté à 4 L et à 7,5 L)
    7.5: 10.08,          # GLS (Geodis 18,70), Fargesia 'Red Zebra'
    15.0: 12.60,         # GLS (Geodis 18,70), Arundinaria
}
LOT_HAIE_6_BAMBOUS = 23.16  # « 5 m de haie 6 bambous » : Geodis seulement
SEUIL_GRATUIT = 400      # port offert dès 400 € d'achat (indiqué par l'utilisatrice le 05/12/2026)
LOT_5_POTS_3L = 12.60    # « 5 pots de 3L pour 5 m de haie » : GLS (Geodis 21,10)
# Le port des grands pots dépend de la plante (poids réglé fiche par fiche) : valeurs constatées au panier,
# clé = (numéro de fiche, contenant). None = pas d'achat en ligne (retrait à la pépinière seulement).
PORT_FICHE = {
    ("2317", "Pot 18 à 20 L"): 17.16,  # Elaeagnus 'Gilt Edge' : GLS (Geodis 23,16)
    ("2278", "Pot 18 à 20 L"): 26.76,  # Trachycarpus : Geodis seulement
    ("2298", "Pot 35 L"): 26.76,       # Nandina : Geodis seulement
    ("1447", "Pot 20 L"): None,        # Acer 'Bloodgood'
    ("2285", "Pot 18 à 20 L"): None,   # Cupressus 'Totem'
    ("2285", "Pot 25 L"): None,
    ("2285", "Pot 30 L"): None,
}
# Gros sujets en conteneur « C25L », « C150L »… (Trachycarpus) : retrait à la pépinière seulement (panier, 05/12/2026)
GROS_SUJET = re.compile(r"\s*C(?:[2-9]\d|\d{3})\s*L\b", re.I)  # C20L et plus (« C3L » est un pot de 3 L ordinaire)
# Formats courts des bambous (« 2L- 30-40cm », « 7.5L- 100-120cm », « C3L 80-100 cm ») que contenant() ne lit pas
POT_COURT = re.compile(r"^\s*C?(\d+(?:[.,]\d+)?)\s*L\b", re.I)
# Format dont le nom dit qu'il n'est pas vendu en ligne (« Pot 18L … vendu uniquement à la pépinière ou transport spécial »)
PEPINIERE_SEULEMENT = re.compile(r"uniquement (?:à|a) la p[ée]pini[èe]re|vendue?s? uniquement|transport sp[ée]cial|appelez[- ]nous", re.I)
BAMBOUS = {"arundinaria", "bambusa", "phyllosasa", "borinda", "chimonobambusa", "chusquea", "fargesia", "hibanobambusa", "himalayacalamus",
           "indocalamus", "phyllostachys", "pleioblastus", "pseudosasa", "sasa", "sasaella", "semiarundinaria",
           "shibataea", "thamnocalamus", "yushania"}
SUR_PLACE = re.compile(r"(?:uniquement|seulement|exclusivement)\s+(?:dispo(?:nible)?s?|en vente)\s+(?:à|a|en)\s+(?:la\s+)?p[ée]pini[èe]re", re.I)
MESSAGE = re.compile(r'<span class="product-stock__message">(.*?)</span>', re.S)
CARTE = re.compile(r'<div class="product-variants__card([^"]*)">(.*?)</label>', re.S)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _prix(txt):
    m = re.search(r"(\d[\d\s.]*,\d{2}|\d+(?:\.\d+)?)\s*€", txt or "")
    if not m:
        return None
    v = m.group(1).replace(" ", "")
    return float(v.replace(".", "").replace(",", ".") if "," in v else v)


def _port(url, cont, nb, brut, bambou):
    """(port, note) d'un panier ne contenant qu'un exemplaire de ce format ; port None = pas d'achat en ligne."""
    fiche = re.search(r"/(\d+)-", url)
    cle = (fiche.group(1) if fiche else "", cont)
    if cle in PORT_FICHE:
        port = PORT_FICHE[cle]
        return (None, "") if port is None else (prix_fr(port), "")
    if GROS_SUJET.match(brut):
        return None, ""
    if nb == 5 and re.search(r"pots? de 3\s*L", brut, re.I):
        return prix_fr(LOT_5_POTS_3L), ""
    if re.search(r"\b6 bambous\b", brut, re.I):
        return prix_fr(LOT_HAIE_6_BAMBOUS), ""
    if not cont:
        return "", ""  # « Format non reconnu » déjà noté
    t = taille_contenant(cont)
    if bambou:
        table = PORT_PHYLLOSTACHYS if bambou == "phyllostachys" else PORT_BAMBOU
        if cont == "Pot 12 cm" and bambou != "phyllostachys":
            return prix_fr(PORT_BAMBOU[0.12]), ""
        if t in table:
            return prix_fr(table[t]), ""
    elif cont == "Godet":
        return prix_fr(PORT_LOT_GODETS if (nb or 1) >= 4 else PORT_PETIT), ""
    elif cont == "Pot 1,3 L":
        return prix_fr(PORT_PETIT), ""
    elif cont in PORT_PAR_FORMAT:
        return prix_fr(PORT_PAR_FORMAT[cont]), ""
    if t >= 18:
        return "", "Grand sujet : livraison non vérifiée au panier (parfois retrait à la pépinière seulement)"
    return "", f"Port du format « {cont} » non vérifié au panier"


def message_stock(page):
    """Ligne de disponibilité du format choisi (« En stock, uniquement disponible à la pépinière »)."""
    m = MESSAGE.search(page)
    return _texte(m.group(1)) if m else ""


def grand_sujet(brut):
    """Format que le site ne livre pas toujours : pot de 18 L et plus, ou sans contenant lisible."""
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:-\s*(\d+(?:[.,]\d+)?)\s*)?L\b", brut, re.I)
    return not m or float((m.group(2) or m.group(1)).replace(",", ".")) >= 18


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("chateldesvivaces", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.recherches = {}
        self.pages = {}

    # ---------- recherche ----------
    def _recherche(self, mots):
        cle = M.norm(mots)
        if cle not in self.recherches:
            t = self.http.get(f"{BASE}/recherche?s={quote_plus(mots)}&resultsPerPage=100").text
            self.recherches[cle] = [{"url": u.split("#")[0], "titre": _texte(n)} for u, n in MINIATURE.findall(t)]
        return self.recherches[cle]

    def candidats(self, plante):
        noms_communs = [n for n in [plante.nom_commun] + plante.autres_noms if n]
        genre = M.norm(plante.genre)
        res, vus = [], set()
        for q in [plante.genre, plante.nom_commun]:
            if not q:
                continue
            for p in self._recherche(q):
                if p["url"] in vus or EXCLUS.search(p["titre"]):
                    continue
                slug = re.sub(r"^\d+-", "", p["url"].rsplit("/", 1)[-1][:-5]).replace("-", " ")
                tn = M.norm(f"{p['titre']} {slug}")
                if (any(M.contient(tn, n) for n in M.noms_latins(plante)) or (genre and M.contient(tn, plante.genre))
                        or any(M.contient(tn, n) for n in noms_communs)):
                    vus.add(p["url"])
                    res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _page(self, url):
        if url not in self.pages:
            t = self.http.get(url).text
            h1 = re.search(r'<h1 class="product-hero__title">(.*?)</h1>', t, re.S)
            fv = re.search(r'class="fiche-vari[^"]*">\s*<p>\s*<strong>(.*?)</strong>', t, re.S)
            latin = _texte(fv.group(1)) if fv else ""
            latin = re.split(r"\s+[—–-]\s+", latin)[0].strip()
            lignes, message = [], message_stock(t)
            for classes, c in CARTE.findall(t):
                choix = re.search(r'name="(group\[\d+\])"\s*value="(\d+)"', c)
                nom = re.search(r'<span class="product-variants__name">(.*?)</span>', c, re.S)
                prix = re.search(r'<span class="product-variants__price">(.*?)</span>', c, re.S)
                barre = re.search(r'<s class="product-variants__old">(.*?)</s>', c, re.S)
                lignes.append({"titre": _texte(nom.group(1)).lstrip("⭐ ").strip() if nom else "",
                               "prix": _prix(_texte(prix.group(1))) if prix else None,
                               "barre": _prix(_texte(barre.group(1))) if barre else None,
                               "dispo": "--out" not in classes and "Épuisé" not in c,
                               "message": message if "--selected" in classes else None,
                               "choix": choix.groups() if choix else None})
            for v in lignes:   # autres grands sujets en stock : leur propre ligne de disponibilité
                if v["dispo"] and v["message"] is None and v["choix"] and not SUR_PLACE.search(v["titre"]) \
                        and (grand_sujet(v["titre"]) or SUR_PLACE.search(message)):
                    v["message"] = message_stock(self.http.get(f"{url}?{quote_plus(v['choix'][0])}={v['choix'][1]}").text)
            if not lignes:
                d = re.search(r'js-product-details" data-product="([^"]*)"', t)
                d = json.loads(html.unescape(d.group(1))) if d else {}
                if d.get("price_amount"):
                    attr = " ".join(a.get("name", "") for a in (d.get("attributes") or {}).values())
                    lignes.append({"titre": attr, "prix": d.get("price_amount"),
                                   "barre": d.get("price_without_reduction") if d.get("has_discount") else None,
                                   "dispo": d.get("availability") == "available", "message": message})
            self.pages[url] = {"nom": _texte(h1.group(1)) if h1 else "", "latin": latin, "lignes": lignes}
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

    def _variete(self, plante, latin, titre):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        v = M.variete_fiches(plante, latin) or M.variete_fiches(plante, titre)
        if v:
            return v, True
        for n in M.noms_latins(plante) + [plante.genre]:
            reste = M._apres(latin, n)
            if reste is not None:
                reste = re.sub(r"[®™]", "", reste).strip(" '\"‘’()")
                return reste, not reste
        return "", True

    def _analyser(self, plante, url, page, aujourdhui):
        titre = page["nom"] or url
        latin = page["latin"] or titre
        notes_page = []
        if M.latin_sur_fiche(plante, [latin]):
            equiv = M.equivalence_utilisee(plante, [latin])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [latin])
            mots = M.norm(latin).split()
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif mots[:1] == [M.norm(plante.genre)] and M.variete_fiches(plante, f"{latin} {titre}"):
                notes_page.append(f"Espèce absente de la fiche (« {latin} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin « {latin} » (fiche « {titre} ») différent de {plante.nom_latin}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, latin, titre)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        bambou = M.norm(plante.genre) if M.norm(plante.genre) in BAMBOUS else ""
        lignes, retraits = [], []
        for v in page["lignes"]:
            notes = list(notes_page)
            brut = v["titre"]
            cont = contenant(brut)
            court = POT_COURT.match(brut)
            if not cont and court and not GROS_SUJET.match(brut):
                cont = contenant(f"Pot {court.group(1).replace('.', ',')} L")
            nb = lot(brut)
            if nb:
                notes.append(f"lot de {nb}")
            if not cont:
                notes.append(f"Format non reconnu : « {brut} »" if brut else "Format non indiqué")
            if v["barre"] and v["prix"] and v["barre"] > v["prix"]:
                notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            sur_place = next((x for x in (v.get("message") or "", brut) if SUR_PLACE.search(x)), "")
            if sur_place:
                notes = [x for x in notes if not (x.startswith("Format non reconnu") and SUR_PLACE.search(x))]
                notes.append(f"Retrait sur place : « {sur_place} »")
            elif PEPINIERE_SEULEMENT.search(brut):
                retraits.append(brut)
                continue
            port, note_port = ("", "") if sur_place else _port(url, cont, nb, brut, bambou)
            if note_port.startswith("Grand sujet") and re.search(r"\ben stock\b", v.get("message") or "", re.I):
                note_port = "Port du format non vérifié au panier"   # le site le dit en stock, sans retrait imposé
            if port is None:
                retraits.append(brut)
                continue
            if not sur_place and float(v["prix"] or 0) >= SEUIL_GRATUIT and not note_port.startswith("Grand sujet"):
                port, note_port = "0,00", ""  # offert dès 400 €, GLS comme Geodis (haie de 18 bambous : 0)
            if note_port:
                notes.append(note_port)
            h = hauteur(brut) or forme(brut) or ""
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(v["prix"]),
                      "EUR", cont, "En stock" if v["dispo"] else "Rupture", port, aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h)
            o.tri = taille_contenant(cont) * 1000 + float(v["prix"] or 0)
            lignes.append(o)
        anomalies = [(url, f"Pas d'achat en ligne (retrait à la pépinière seulement), non relevé : « {r} »") for r in retraits]
        if not lignes:
            return [], anomalies or [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], anomalies
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, anomalies
