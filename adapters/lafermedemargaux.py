"""Adaptateur La Ferme de Margaux (https://lafermedemargaux.fr, WooCommerce), fruitiers bio en racines nues
(Puy-de-Dôme), scions d'un an.

Étude du 12/12/2026 : robots.txt n'interdit que /wp-admin/, les journaux WooCommerce et les filtres (?espce=…).
Méthode : l'API publique Store (/wp-json/wc/store/v1/products, ~208 produits, 3 pages de 100) donne la liste
(nom, lien, rubriques) ; la fiche HTML des produits retenus donne les déclinaisons (`data-product_variations` :
porte-greffe, prix, stock par porte-greffe) et la hauteur livrée (« mesure entre 90 et 142 cm »).

Particularités :
- le nom latin n'est presque jamais écrit : l'espèce vient du début du titre (Pommier, Poirier, Nashi…),
  avec quelques exceptions (griottes = Prunus cerasus, Noisetier Purpurea = Corylus maxima) ;
- une seule déclinaison : le porte-greffe, présenté comme la taille adulte de l'arbre (noté) ;
- contenant : racines nues pour tout le catalogue ; scion d'un an et hauteur livrée (90-142 cm, texte type)
  seulement pour les fruitiers greffés (les petits fruits et noisetiers peuvent être plus petits) ;
- « Déclassé Surprise » (variété non dite) et porte-greffes de semis : écartés ;
- frais de port non publiés (calculés au panier).
"""
import html
import json
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "La Ferme de Margaux"
PREFIXE = "LFM"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://lafermedemargaux.fr"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
GREFFES = {"Malus", "Pyrus", "Prunus", "Cydonia"}  # fruitiers greffés (porte-greffe au choix)
EXCLUS = re.compile(r"(?i)porte[ -]greffe|d[ée]class[ée] surprise")
# Début du titre -> (espèce, mots du titre à retirer pour garder la variété) ; le premier motif trouvé l'emporte
PAR_TITRE = [
    (r"griotte", "Prunus cerasus", r"cerisier|griotte(?: de| du)?"),
    (r"^noisetier purpurea", "Corylus maxima", r"noisetier"),
    (r"^(?:poirier )?nashi", "Pyrus pyrifolia", r"(?:poirier )?nashi(?: poire)?"),
    (r"^pommier", "Malus domestica", r"pommier"),
    (r"^poirier", "Pyrus communis", r"poirier"),
    (r"^cerisier", "Prunus avium", r"cerisier"),
    (r"^(?:p[êe]cher|nectarinier)", "Prunus persica", r"p[êe]cher(?: nectarine)?|nectarinier"),
    (r"^prun", "Prunus domestica", r"prunier|prune"),
    (r"^abricotier", "Prunus armeniaca", r"abricotier(?: abricot)?"),
    (r"^groseillier\s+[àa] maquereau", "Ribes uva-crispa", r"groseillier\s+[àa] maquereaux?"),
    (r"^groseillier", "Ribes rubrum", r"groseillier(?:\s+[àa] grappes)?"),
    (r"^cassissier", "Ribes nigrum", r"cassissier"),
    (r"^framboisier", "Rubus idaeus", r"framboisier"),
    (r"^noisetier", "Corylus avellana", r"noisetier"),
    (r"^cognassier", "Cydonia oblonga", r"cognassier"),
    (r"^am[ée]lanchier", "Amelanchier alnifolia", r"am[ée]lanchier"),
]


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _variete(titre, retirer):
    v = re.sub(rf"^\s*(?:{retirer})\b\s*", "", titre, flags=re.I) if retirer else titre
    v = v.strip(" -'’‘«»")
    return v[:1].upper() + v[1:] if v else ""


def _porte_greffe(libelle):
    """« 🌱 Petit arbre (2 à 3 m) → peu vigoureux … (m26) » -> « M26 (petit arbre 2 à 3 m) »."""
    t = _texte(libelle)
    pg = re.search(r"\(([^()]*)\)\s*$", t)
    taille = re.search(r"(petit|moyen|grand)[^()]*\(([^()]*m[^()]*)\)", t, re.I)
    nom = pg.group(1).strip() if pg else re.sub(r"^\W+", "", t)
    nom = nom.upper() if re.fullmatch(r"m+\d+", nom, re.I) else nom[:1].upper() + nom[1:]
    if taille:
        mot = {"petit": "petit arbre", "moyen": "arbre moyen", "grand": "grand arbre"}[taille.group(1).lower()]
        return f"{nom} ({mot}, {taille.group(2)} adulte)"
    return nom


def _nom_greffe(pg):
    """« Franc bit. (grand arbre, 5 à 6 m et + adulte) » -> « Franc bit. »."""
    return re.split(r"\s*\(", pg or "", maxsplit=1)[0].strip()


def distinguer_greffes(lignes):
    """lignes : [(offre, porte-greffe)] de toutes les déclinaisons d'une fiche, ruptures comprises (libellé stable). Même
    taille sur plusieurs porte-greffes : « 90-142 cm, greffé sur M26 » (décision du propriétaire, 22/12/2026)."""
    tailles = [(o.contenant, o.hauteur_forme) for o, _ in lignes]
    greffes = {}
    for t, (_, g) in zip(tailles, lignes):
        greffes.setdefault(t, set()).add(g)
    for t, (o, g) in zip(tailles, lignes):
        if g and len(greffes[t]) > 1:
            o.hauteur_forme = f"{o.hauteur_forme}, greffé sur {g}" if o.hauteur_forme else f"Greffé sur {g}"


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lafermedemargaux", (None, None))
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
                if not titre or EXCLUS.search(titre):
                    continue
                latin, retirer = None, ""
                for motif, lat, ret in PAR_TITRE:
                    if re.search(motif, titre, re.I):
                        latin, retirer = lat, ret
                        break
                if not latin:
                    log.info("La Ferme de Margaux : espèce inconnue pour « %s »", titre)
                    continue
                pr = p.get("prices") or {}
                try:
                    prix = int(pr["price"]) / 10 ** int(pr.get("currency_minor_unit", 2))
                except (KeyError, TypeError, ValueError):
                    prix = None
                self.catalogue.append({
                    "url": p.get("permalink", ""), "titre": titre, "latin": latin,
                    "variete": _variete(titre, retirer), "type": p.get("type"),
                    "rubriques": [c.get("slug", "") for c in p.get("categories") or []],
                    "prix": prix, "devise": pr.get("currency_code") or "EUR",
                    "stock": bool(p.get("is_in_stock")) and bool(p.get("is_purchasable", True)),
                })
            if len(lot_api) < 100:
                break
            page += 1
        log.info("La Ferme de Margaux : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        latins = {M.norm(n) for n in M.noms_latins(plante)}
        try:
            cands = [c for c in self._catalogue() if M.norm(c["latin"]) in latins]
        except InterditParRobots:
            return [], [(API % 1, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for c in cands:
            try:
                page = self.http.get(c["url"]).text
            except InterditParRobots:
                anomalies.append((c["url"], "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((c["url"], f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, c, page, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    @staticmethod
    def _variations(page):
        m = re.search(r'data-product_variations="([^"]*)"', page)
        if not m:
            return None
        try:
            v = json.loads(html.unescape(m.group(1)))
        except ValueError:
            return None
        return v if isinstance(v, list) else None

    @staticmethod
    def _libelles(page):
        res = {}
        for nom, corps in re.findall(r'<select[^>]*name="(attribute_[^"]+)"[^>]*>(.*?)</select>', page, re.S):
            res[nom] = {v: _texte(t) for v, t in re.findall(r'<option value="([^"]+)"[^>]*>(.*?)</option>', corps, re.S)}
        return res

    def _analyser(self, plante, c, page, aujourdhui):
        titre, url = c["titre"], c["url"]
        texte = _texte(page)
        notes_page = []
        if not M.latin_sur_fiche(plante, [texte[:20000]]):
            notes_page.append("Nom latin absent de la fiche ; espèce déduite du titre")
        variete = M.variete_fiches(plante, titre) or ""
        if not variete and c["variete"]:
            variete = c["variete"]
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if variete and M.norm(variete) != M.norm(titre):
            notes_page.append(f"Nom sur le site : « {titre} »")
        if re.search(r"(?i)nectarin", titre):
            notes_page.append("Nectarine")
        if c["latin"] == "Pyrus pyrifolia" and re.search(r"Pyrus\s+bretschneideri", texte, re.I):
            notes_page.append("Fiche : Pyrus bretschneideri (nashi chinois)")
        if any(r.endswith("-archives") for r in c["rubriques"]):
            notes_page.append("Rubrique « archivés » du site")
        # « Scions d'un an » et « mesure entre 90 et 142 cm » : texte type du site, valable pour les fruitiers greffés ;
        # « les petits fruits, noisetiers et arbres non greffés peuvent avoir une taille inférieure » (site, 12/12/2026)
        h = re.search(r"mesure entre\s*(\d+)\s*(?:cm)?\s*et\s*(\d+)\s*cm", texte, re.I)
        hauteur = ""
        if c["latin"].split()[0] in GREFFES:
            notes_page.append("Scion d'un an")
            hauteur = f"{h.group(1)}-{h.group(2)} cm" if h else ""
        elif h:
            notes_page.append(f"Hauteur non précisée (texte type du site : {h.group(1)}-{h.group(2)} cm pour les greffés, "
                              "parfois moins pour les petits fruits et noisetiers)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        variete_col = variete or "Espèce type"

        formats = []  # (porte-greffe, prix, prix régulier, en stock)
        variations = self._variations(page)
        if variations:
            lib = self._libelles(page)
            for v in variations:
                if not v.get("variation_is_active", True):
                    continue
                pg = " ; ".join(_porte_greffe(lib.get(k, {}).get(val, val)) for k, val in
                                (v.get("attributes") or {}).items() if val)
                formats.append((pg, v.get("display_price"), v.get("display_regular_price"), bool(v.get("is_in_stock"))))
        elif c["prix"]:
            formats.append(("", c["prix"], None, c["stock"]))
        if not formats:
            return [], [(url, f"Aucun prix lisible sur « {titre} »")]

        lignes = []
        for pg, prix, regulier, stock in formats:
            if not prix:
                continue
            notes = list(notes_page)
            if pg:
                notes.append(f"Porte-greffe : {pg}")
            try:
                if regulier and float(regulier) > float(prix) + 0.005:
                    notes.append(f"Promotion (prix barré {prix_fr(regulier)} €)")
            except (TypeError, ValueError):
                pass
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix), c["devise"],
                      "Racines nues", "En stock" if stock else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, hauteur)
            o.tri = float(prix)
            lignes.append(o)
        distinguer_greffes([(o, _nom_greffe((re.search(r"Porte-greffe : ([^;]*)", o.notes) or ["", ""])[1])) for o in lignes])
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", c["devise"], "Racines nues",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun porte-greffe en stock" if variations else "En rupture de stock"]), nom_latin, hauteur)], []
        en_stock.sort(key=lambda o: o.tri)
        return en_stock[: config.MAX_LIGNES_PAR_PRODUIT], []
