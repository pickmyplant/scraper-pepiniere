"""Adaptateur Alsagarden (https://www.alsagarden.com, WooCommerce), jardinerie alsacienne : surtout des graines
biologiques de légumes anciens et de plantes comestibles, plus des plants, bulbes et caïeux.

Méthode : l'API publique Store de WooCommerce (/wp-json/wc/store/v1/products, robots.txt vide) donne tout le
catalogue (~920 produits, 10 pages de 100) : nom, lien, prix en centimes, prix barré, stock, description et
attributs (« Nom botanique : », « Nombre de graines biologiques : », « Nombre de plants : »). Aucune fiche HTML
n'est ouverte. Les produits à plusieurs déclinaisons (rares pour une plante) sont relus déclinaison par
déclinaison (/products/<id de la déclinaison>), une offre par format.

Particularités :
- titre « Nom commun ‘Variété’ (Variété ancienne) Graines » ou « Nom commun (Genre espèce) Plant » : le nom latin
  est dans la parenthèse du titre ou dans l'attribut « Nom botanique », souvent absent (tomates, piments,
  courges…) : rapprochement alors par le nom commun en tête du titre ;
- les parenthèses sans cultivar (« (Variété ancienne rare) », « (Légume ancien vivace) ») sont retirées avant de
  chercher la variété ;
- format : déclinaison « 10 Graines (AB) » -> Sachet de graines (nombre en note) ; « 1 Plant (Prêt à planter) » ->
  pot lu dans la description (« pot de 12 cm ») ; bulbes et caïeux -> Bulbe ;
- ateliers, livres, outils, tisanes, coffrets et assortiments écartés (pas de graines, de plant ni de bulbe en
  déclinaison ni dans le titre, ou mot de mélange) ;
- port constaté au panier (13/12/2026) : 4,95 € pour des graines, 9,50 € avec un plant ; offert dès 59 €.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Alsagarden"
PREFIXE = "ALS"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.alsagarden.com"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
API_UN = BASE + "/wp-json/wc/store/v1/products/%d"
# Produit vivant : un de ces mots dans la déclinaison ou à la fin du titre
VIVANT = re.compile(r"(?i)\b(graines?|semences?|plants?|bulbes?|ca[iï]eux|tubercules?|rhizomes?|grammes)\b")
EXCLUS = re.compile(r"(?i)\b(atelier|sortie botanique|livre|tisane|coffret|assortiment|carte cadeau|club|"
                    r"sac de culture|engrais|couteau|s[ée]cateur|attrape)\b")
# Parenthèse sans cultivar : qualificatif du site, retiré avant de chercher la variété
QUALIFICATIF = re.compile(r"\s*\((?![^)]*['‘’“”\"])[^)]*\)")
FORMAT_FIN = re.compile(r"(?i)\s+(?:\d+\s+)?(?:jeunes? )?(?:graines|plants?|bulbes|ca[iï]eux|grammes)(?:\s+bio)?\s*$")


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix(prices, cle):
    try:
        return int(prices[cle]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


def _attribut(p, debut):
    for a in p.get("attributes") or []:
        if _texte(a.get("name")).lower().startswith(debut.lower()):
            return " ".join(_texte(t.get("name")) for t in a.get("terms") or []).strip()
    return ""


def _declinaison(p):
    """Texte de la déclinaison vendue (« 10 Graines (AB) », « 1 Plant (Prêt à planter) »)."""
    for a in p.get("attributes") or []:
        if a.get("has_variations"):
            return " / ".join(_texte(t.get("name")) for t in a.get("terms") or [])
    return ""


def _titre_court(titre):
    """« Tomate ‘Marmande’ (Variété ancienne) Graines » -> « Tomate ‘Marmande’ »."""
    return FORMAT_FIN.sub("", QUALIFICATIF.sub("", titre)).strip()


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("alsagarden", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        self.catalogue, page = [], 1
        while True:
            lot_api = self.http.get(API % page).json()
            if not lot_api:
                break
            for p in lot_api:
                titre = _texte(p.get("name"))
                decl = _declinaison(p)
                if p.get("type") == "external" or EXCLUS.search(titre) or not VIVANT.search(f"{decl} {titre}"):
                    continue
                pr = p.get("prices") or {}
                self.catalogue.append({
                    "url": p.get("permalink", ""),
                    "titre": titre,
                    "court": _titre_court(titre),
                    "latin_fiche": _attribut(p, "Nom botanique"),
                    "declinaison": decl,
                    "variations": [v.get("id") for v in p.get("variations") or [] if v.get("id")],
                    "desc": _texte((p.get("short_description") or "") + " " + (p.get("description") or "")),
                    "prix": _prix(pr, "price"),
                    "barre": _prix(pr, "regular_price"),
                    "devise": pr.get("currency_code") or "EUR",
                    "stock": bool(p.get("is_in_stock")),
                    "achetable": bool(p.get("is_purchasable", True)),
                    "statut": _texte((p.get("stock_availability") or {}).get("text")),
                })
            if len(lot_api) < 100:
                break
            page += 1
        log.info("Alsagarden : %d produits vivants (API Store)", len(self.catalogue))
        return self.catalogue

    def _formats(self, p):
        """Une entrée par format vendu : le produit lui-même, ou chacune de ses déclinaisons s'il en a plusieurs."""
        if len(p["variations"]) < 2:
            return [(p["declinaison"], p["prix"], p["barre"], p["stock"] and p["achetable"], p["statut"])]
        res = []
        for vid in p["variations"]:
            v = self.http.get(API_UN % vid).json()
            pr = v.get("prices") or {}
            # « Nombre de graines biologiques :: 10 Graines (AB) » -> « 10 Graines (AB) »
            decl = _texte(v.get("variation")).split("::")[-1].strip()
            res.append((decl or _texte(v.get("name")), _prix(pr, "price"), _prix(pr, "regular_price"),
                        bool(v.get("is_in_stock")) and bool(v.get("is_purchasable", True)),
                        _texte((v.get("stock_availability") or {}).get("text"))))
        return res

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            mode = M.est_candidat(plante, f"{p['titre']} {p['latin_fiche']}", p["url"].rstrip("/"))
            if not mode and not M.autre_espece(plante, f"{p['titre']} {p['latin_fiche']}"):
                tete = re.split(r"[‘'’“\"(]", p["court"])[0]
                if M.candidat_nom_commun(plante, tete) and not self._autre_latin(plante, p):
                    mode = "nom commun"  # « Tomate ‘Marmande’ (Variété ancienne) Graines »
            if mode:
                res.append((p, mode))
        return res[: config.MAX_FICHES_PAR_PLANTE]

    @staticmethod
    def _autre_latin(plante, p):
        """Nom latin d'un autre genre écrit sur le produit (« Patate douce (Ipomoea batatas) » n'est pas une pomme
        de terre, même si « patate » est un autre nom de la fiche)."""
        latins = [p["latin_fiche"]] + re.findall(r"\(([^)]*)\)", p["titre"])
        for t in latins:
            m = re.search(r"\b([A-Z][a-z]{2,})\s+(?:[x×]\s+)?[a-z]{3,}\b", t or "")
            if m and M.norm(m.group(1)) != M.norm(plante.genre) and M.norm(m.group(1)) in M.especes_bdd():
                return True
        return False

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        try:
            cands = self.candidats(plante)
        except InterditParRobots:
            return [], [(API % 1, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for p, mode in cands:
            o, a = self._analyser(plante, p, mode, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    @staticmethod
    def _variete(plante, court):
        """Variété du titre court (« Tomate ‘Marmande’ », « Fraise Ananas (Fragaria ananassa ‘Pineberry’) »)."""
        v, connue = M.variete_du_titre(plante, court)
        v = (v or "").strip(" '‘’‛\"“”-–()")
        if v and not connue:
            v2 = M.variete_fiches(plante, v)
            if v2:
                return v2, True
            # reste sans guillemets après un nom latin (« Hylocereus undatus ») ou un nom commun composé : pas un cultivar
            if not M.cultivar_cite(court):
                return "", True
        return v, connue

    def _analyser(self, plante, p, mode, aujourdhui):
        url, titre = p["url"], p["titre"]
        textes = [titre] + ([p["latin_fiche"]] if p["latin_fiche"] else [])
        notes = []
        if M.latin_sur_fiche(plante, textes, url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif mode == "nom commun":
            notes.append(f"Nom latin non écrit (« {titre} ») : rapproché par le nom commun")
        elif mode == "genre+variete":
            notes.append(f"Espèce non écrite (« {titre} ») : rapproché par la variété de l'onglet Fiches")
        else:
            return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        if M.autre_espece(plante, " ".join(textes)):
            return [], [(url, f"Autre espèce du genre sur « {titre} » : aucun prix relevé")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]

        variete, connue = self._variete(plante, p["court"])
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        offres, anomalies = [], []
        for decl, prix, barre, dispo, statut in self._formats(p):
            if not prix:
                anomalies.append((url, f"Prix absent ({decl or titre})"))
                continue
            n = list(notes)
            fmt = f"{decl} {titre}"
            if re.search(r"(?i)graines?|semences?", fmt) and not re.search(r"(?i)\bplants?\b", decl):
                cont = "Sachet de graines"
                if decl:
                    n.append(decl)
            elif re.search(r"(?i)bulbes?|ca[iï]eux", fmt):
                cont = "Bulbe"
                if decl:
                    n.append(decl)
            else:
                cont = contenant(p["desc"]) or contenant(decl)
                if not cont:
                    n.append("Contenant non précisé")
                if decl and not re.fullmatch(r"(?i)1 plant.*", decl):
                    n.append(decl)
            nb = lot(f"{titre} {decl}")
            if nb:
                n.append(f"lot de {nb}")
            if re.search(r"(?i)\d+\s*grammes", titre):
                n.append("Vendu au poids (« " + re.search(r"(?i)\d+\s*grammes", titre).group(0) + " »)")
            if barre and barre > prix + 0.005:
                n.append(f"Promotion (prix barré {prix_fr(barre)} €)")
            if not dispo and statut:
                n.append(f"Site : « {statut} »")
            offres.append(Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(prix),
                                p["devise"], cont, "En stock" if dispo else "Rupture", "", aujourdhui, "",
                                "À vérifier", " ; ".join(n), nom_latin, ""))
        return offres, anomalies
