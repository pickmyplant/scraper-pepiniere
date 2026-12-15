"""Adaptateur Pépinière Jardin Forêt (https://pepinierejardinforet.fr, WooCommerce, arbres fruitiers BIO,
agrumes rustiques et petits fruits).

Étude du 13/12/2026 : robots.txt n'interdit que le panier et l'administration ; l'API Store publique de
WooCommerce (/wp-json/wc/store/v1/products, 100 fiches par page, environ 364 fiches) donne tout le
catalogue en 4 requêtes (index mis en cache 1 jour). Titres « Pommier Cox Orange Pippin », « Kaki Jiro »,
« Nashi Hosui – poirier asiatique » (nom commun + variété, sans guillemets) ; quelques titres sans nom commun
(« Nadia », « Juanita », « Blush Rosette ») : la catégorie (« Pommier BIO », « Cerisiers BIO »…) dit l'espèce.
Déclinaisons (porte-greffe x taille « petit sujet / Standard / sujet fort », âge, quantité) lues par lots
de 40 fiches avec ?type=variation&parent[]=… ; les combinaisons non achetables (prix 0) sont ignorées.
Arbres expédiés en racines nues d'octobre à mars (bandeau du site) ; agrumes « en motte, à repiquer en pot »
(description). Catégories écartées : porte-greffes vendus seuls ; abricots-prunes (plumcots, hybrides sans fiche).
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
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Pépinière Jardin Forêt"
PREFIXE = "JFO"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://pepinierejardinforet.fr"
API = BASE + "/wp-json/wc/store/v1/products"
DUREE_CACHE_JOURS = 1
PAR_LOT = 40  # fiches par requête de déclinaisons
CATEGORIES_EXCLUES = {"porte-greffe-2", "abricotprune-bio"}
# Catégories qui ne contiennent qu'une espèce : nom latin (genre espèce) de la fiche BDD attendue
CATEGORIE_ESPECE = {
    "pommier-bio": "malus domestica", "pommier-classique-pommier-bio-arbres-frutiers-bio": "malus domestica",
    "pommier-a-chair-rouge": "malus domestica", "poiriers-bio": "pyrus communis", "nashi-bio": "pyrus pyrifolia",
    "kaki-plaqueminier-bio": "diospyros kaki", "pechers-bio": "prunus persica", "cerisiers-bio": "prunus avium",
    "prunier-bio-arbres-frutiers-bio": "prunus domestica", "abricotier": "prunus armeniaca",
    "amandier-bio": "prunus amygdalus", "grenadier-bio": "punica granatum", "figuier-bio": "ficus carica",
    "asiminiers-bio": "asimina triloba", "groseilliers-a-maquereau-bio": "ribes uva-crispa",
    "mures-bio-rubus-fruticosus-bio": "rubus fruticosus", "camerisiers-lonicera-caerulea-bio": "lonicera caerulea",
    "muriers-fruitiers-bio": "morus alba", "vigne-bio": "vitis vinifera",
    "amelanchiers-bio": "amelanchier alnifolia",  # amélanchiers de Saskatoon (Smoky, Thiessen, Martin…)
}
# Titre qui désigne une espèce précise (autre que celle de sa catégorie, ou catégorie sans espèce)
TITRE_ESPECE = [(re.compile(r"(?i)\bgriott"), "prunus cerasus"),
                (re.compile(r"(?i)\bm[ûu]re-framboise|\btayberry|\bloganberry"), "rubus loganobaccus"),
                (re.compile(r"(?i)\bjosta\b"), "ribes nidigrolaria"),
                (re.compile(r"(?i)\bprince william\b"), "amelanchier canadensis")]
# Espèces citées sur le site mais absentes de la BDD : la fiche n'est pas celle de la plante cherchée
LATINS_HORS_BDD = ["diospyros virginiana", "citrus ichangensis", "toona sinensis"]
LOT = re.compile(r"^(?:lot|pack|collection)\b|\blot de\b|frais de port", re.I)
# Mots de tête des titres qui ne sont pas un nom de la BDD (« Grosseiler à Maquereau Hinnonmaki », « Éléagnus Amber »)
TETE = re.compile(r"(?i)^(?:gros+eil+[ie]?e?r?s? (?:à|a) maquereaux?|caiseille|m[ûu]rier|[ée]l[ée]agnus(?: umbellata)?|"
                  r"am[ée]lanchier(?: alnifolia)?|bigarreau|kaki(?: plaqueminier)?|agrume|citrus|prunier|cerisier|"
                  r"pommier|poirier|abricotier|amandier|grenadier|figuier|asiminier|camerisier|vigne|orange)\s+")
SEPARATEURS = re.compile(r"\s+(?:[–—-]|/|//)\s+|\s*\(|\s*,\s*")


def _texte(x):
    t = html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))
    return re.sub(r"\s+", " ", t).replace("\xa0", " ").strip()


def _sep(t):
    """« d’Elaeagnus umbellata » : l'apostrophe est suivie d'une espace, sinon M.norm colle les mots."""
    return re.sub(r"([’'])(?=\w)", r"\1 ", t)


GREFFE = re.compile(r"(?i)\bporte[- ]greffes?\b[^.]{0,120}|\bgreff[ée]e?s? sur\b[^.]{0,80}")


def _sans_greffe(t):
    """Texte sans les mentions de porte-greffe (« Porte-greffes : FA5, Poncirus trifoliata ») : le Poncirus
    ou le D. lotus d'un porte-greffe ne fait pas de la fiche une offre de cette espèce."""
    return GREFFE.sub(" ", t)


def _prix(p):
    """Montants de l'API (en centimes) -> (« 29.00 », prix barré ou « »)."""
    pr = p.get("prices") or {}
    try:
        d = 10 ** int(pr.get("currency_minor_unit", 2))
        v = int(pr.get("price") or 0) / d
        r = int(pr.get("regular_price") or 0) / d
    except (TypeError, ValueError):
        return "", ""
    return (f"{v:.2f}" if v else ""), (f"{r:.2f}" if r > v + 0.005 else "")


def _latin(x):
    return re.sub(r"\s+", " ", M.norm(x).replace("×", " ").replace(" x ", " ")).strip()


def _graphie(titre, v):
    """Variété telle qu'écrite dans le titre (« Reinette de l’Ariège », non « Reinette de l Ariège »)."""
    motif = r"[\s’'\-]*".join(re.escape(w) for w in re.split(r"[\s’'\-]+", v) if w)
    m = re.search(motif, titre, re.I)
    v = m.group(0) if m else v
    return v[:1].upper() + v[1:]


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinierejardinforet", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.declinaisons = {}  # id de la fiche -> [déclinaisons]

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS - 1)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_jfo_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for n in range(1, 100):
            lot = self.http.get(f"{API}?per_page=100&page={n}").json()
            if not lot:
                break
            for p in lot:
                produits.append({
                    "id": p["id"], "titre": _texte(p.get("name")), "url": p.get("permalink"),
                    "court": _sans_greffe(_sep(_texte(p.get("short_description")))),
                    "texte": _sans_greffe(_sep(_texte(p.get("description"))))[:20000],
                    "categories": [c.get("slug") or "" for c in p.get("categories") or []],
                    "prix": _prix(p), "stock": bool(p.get("is_in_stock")),
                    "achetable": bool(p.get("is_purchasable")), "variable": bool(p.get("variations")),
                })
            if len(lot) < 100:
                break
        f = os.path.join(config.DOSSIER_CACHE, f"index_jfo_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def _noms(self, plante):
        return sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)

    @staticmethod
    def _en_tete(titre_norm, nom):
        n = M.norm(nom)
        return bool(n) and (titre_norm == n or titre_norm.startswith(n + " "))

    @staticmethod
    def _especes_categorie(p):
        """Noms latins que la catégorie (et le titre) donnent au produit ; vide = catégorie sans espèce."""
        res = {_latin(CATEGORIE_ESPECE[c]) for c in p["categories"] if c in CATEGORIE_ESPECE}
        for motif, latin in TITRE_ESPECE:
            if motif.search(p["titre"]):
                return {_latin(latin)}
        return res

    def _latins(self, plante):
        return {_latin(n) for n in M.noms_latins(plante) if n}

    def candidats(self, plante):
        noms, latins = self._noms(plante), self._latins(plante)
        res = []
        for p in self._index():
            if set(p["categories"]) & CATEGORIES_EXCLUES or LOT.search(p["titre"]):
                continue
            esp = self._especes_categorie(p)
            if esp and not esp & latins:
                continue  # catégorie d'une autre espèce (« Mûrier Loch Ness » dans les mûres Rubus)
            tn = M.norm(p["titre"])
            if (any(self._en_tete(tn, n) for n in noms) or (len(esp) == 1 and esp & latins)
                    or any(M.contient(M.norm(f"{p['titre']} {p['court']} {p['texte']}"), n)
                           for n in M.noms_latins(plante))):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    def _charger_declinaisons(self, fiches):
        """Prix et stock de toutes les déclinaisons des fiches, PAR_LOT fiches par requête."""
        ids = [p["id"] for p in fiches if p["variable"] and p["id"] not in self.declinaisons]
        for i in range(0, len(ids), PAR_LOT):
            paquet = ids[i:i + PAR_LOT]
            for pid in paquet:
                self.declinaisons[pid] = []
            par = "&".join(f"parent[]={x}" for x in paquet)
            for n in range(1, 50):
                lot = self.http.get(f"{API}?type=variation&per_page=100&page={n}&{par}").json()
                for v in lot:
                    self.declinaisons.setdefault(v.get("parent"), []).append({
                        "libelle": _texte(v.get("variation")), "prix": _prix(v),
                        "achetable": bool(v.get("is_purchasable", True)), "stock": bool(v.get("is_in_stock"))})
                if len(lot) < 100:
                    break

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        fiches = self.candidats(plante)
        try:
            self._charger_declinaisons(fiches)
        except InterditParRobots:
            anomalies.append((API, "Déclinaisons interdites par robots.txt"))
        for p in fiches:
            try:
                o, a = self._analyser(plante, p, aujourdhui)
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                o, a = [], [(p["url"], f"Erreur de lecture : {e.__class__.__name__}")]
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, noms):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        m = re.search(r"[‘'](.+?)[’']", titre) or re.search(r"[\"“«]\s*([^\"”»]+?)\s*[\"”»]", titre)
        if m:
            return m.group(1).strip(), False
        restes = [r for r in (M._apres(titre, n) for n in noms + sorted(M.noms_latins(plante), key=len, reverse=True))
                  if r is not None]
        if not restes:
            restes = [TETE.sub("", titre)]  # titre sans nom de la fiche : rapproché par la catégorie ou le latin
        for reste in restes:
            reste = re.sub(r"(?i)^(?:plaqueminier|semis)\s+", "", reste.strip(" '\"‘’-–|"))
            reste = SEPARATEURS.split(reste)[0]
            reste = re.sub(r"(?i)\b(?:BIO|COV|greff[ée]|beau sujet|grand sujet|petit sujet)\b", "", reste)
            reste = reste.strip(" '\"‘’®-–/|")
            if reste and not M.contient(M.norm(reste), plante.genre) and len(reste.split()) <= 6:
                return _graphie(titre, reste), False
        return "", True

    def _analyser(self, plante, p, aujourdhui):
        url, titre = p["url"], p["titre"]
        noms = self._noms(plante)
        tn = M.norm(titre)
        textes = [titre, p["court"], p["texte"]]
        tout = " ".join(textes)
        esp = self._especes_categorie(p)
        par_latin = M.latin_sur_fiche(plante, textes)
        par_categorie = len(esp) == 1 and bool(esp & self._latins(plante))
        if not (par_latin or par_categorie or any(self._en_tete(tn, n) for n in noms)):
            return [], [(url, f"Nom « {titre} » sans le nom commun de {plante.nom_latin} : non relevé")]
        autre_titre = M.autre_espece(plante, titre)
        if (autre_titre and autre_titre in M.especes_bdd().get(M.norm(plante.genre), {})
                and not M.latin_sur_fiche(plante, [titre])):  # « Tilia Cordata » ; pas « Amélanchier Prince William »
            return [], [(url, f"Autre espèce dans le titre « {titre} » ({autre_titre}) : non relevé")]
        if M.est_melange(titre):
            return [], [(url, f"Lot ou collection (« {titre} ») : aucun prix relevé")]
        tl = _latin(tout)
        propre = max((tl.count(n) for n in self._latins(plante)), default=0)
        for autre in LATINS_HORS_BDD:
            if tl.count(autre) > propre:
                return [], [(url, f"Autre espèce citée sur la fiche « {titre} » ({autre}) : non relevé")]
        if not par_latin and not par_categorie:
            autre = M.autre_espece(plante, tout)
            if autre:
                return [], [(url, f"Autre espèce citée sur la fiche « {titre} » ({autre}) : non relevé")]
        notes_page = []
        if par_latin:
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif par_categorie:
            notes_page.append("Nom latin absent de la fiche ; rapproché par la catégorie du site")
        else:
            notes_page.append("Nom latin absent de la fiche ; rapproché par le nom commun")
        variete, connue = self._variete(plante, titre, noms)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        variete_col = variete or "Espèce type"
        motte = re.search(r"(?i)\ben motte\b", tout)
        cont_defaut = "Motte" if motte else "Racines nues"

        decl = self.declinaisons.get(p["id"]) if p["variable"] else None
        if decl:
            decl = [d for d in decl if d["achetable"] and d["prix"][0]]
        if not decl:
            decl = [{"libelle": "", "prix": p["prix"], "stock": p["stock"] and p["achetable"]}]

        lignes = []
        for d in decl:
            notes = list(notes_page)
            parts = [x.split(":", 1) for x in re.split(r",\s*(?=[^,:]{2,40}:)", d["libelle"]) if x]
            parts = {k.strip().lower(): v.strip() for k, v in (x if len(x) == 2 else ("", x[0]) for x in parts)}
            qte = re.search(r"(\d+)", parts.get("quantité", ""))
            if qte and int(qte.group(1)) > 1:
                continue  # même plant vendu par 5 ou 10 : seul le prix à l'unité est relevé
            cond = parts.get("conditionnement", "")
            cont = "Pot" if re.search(r"(?i)\bpot\b", cond) else contenant(cond)
            if not cont:
                cont = cont_defaut
                notes.append("En motte (description de la fiche)" if motte
                             else "Racines nues (expédition d'octobre à mars indiquée par la pépinière)")
            taille = parts.get("taille", "")
            taille = re.sub(r"\s+", " ", taille).strip()
            taille = taille[:1].upper() + taille[1:] if taille else ""
            m = re.search(r"(?i)\b(\d+)\s*ans?\b", cond)
            if m:
                notes.append(f"âge {m.group(1)} an{'s' if m.group(1) != '1' else ''}")
            if parts.get("porte greffe"):
                notes.append(f"Porte-greffe : {parts['porte greffe']}")
            prix, barre = d["prix"]
            if not prix:
                notes.append("Prix non affiché")
            if barre:
                notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")
            o = Offre(plante.id, plante.nom_commun, variete_col, NOM, url, prix_fr(prix) if prix else "", "EUR",
                      cont, "En stock" if d["stock"] and prix else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, taille)
            o.tri = taille_contenant(cont) * 1000 + float(prix or 0)
            lignes.append(o)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete_col, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucune déclinaison en stock"]),
                          nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
