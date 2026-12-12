"""Adaptateur Les Fruitiers d'Émile (https://lesfruitiersdemile.fr, WooCommerce), pépinière d'arbres fruitiers
à Cizay-la-Madeleine (Maine-et-Loire), variétés anciennes surtout.

Méthode : l'API publique Store de WooCommerce (/wp-json/wc/store/v1/products, autorisée par robots.txt) donne le
catalogue (~280 produits, 3 pages de 100) : nom, lien, rubrique. Le nom du produit est la seule variété (« Jalousia »,
« Bigarreau Napoléon ») ; l'espèce vient de la rubrique (Pêcher, Cerisier…) pour la pré-sélection, puis du nom latin
écrit sous le titre de la fiche (« Prunus persica »), seule source retenue. Chaque fiche candidate est ouverte
une fois (gardée en mémoire pour les autres plantes) : tableau des formes (module « bulk variations ») avec prix et
stock de chaque forme : Scion, Quenouille, Demi-tige, Touffe (petits fruits, noisetiers).
Tous les arbres sont vendus en racines nues, de début novembre à fin février (hors saison tout est en rupture).

Particularités :
- greffons, porte-greffes, matériel et cartes cadeaux écartés (rubriques exclues) ;
- cerisiers doux écrits « Prunus cerasus » sur le site : règles de data/hors_plante.csv (rangés en Prunus avium) ;
- « Pommier fleur Evereste » écrit « Malus domestica » : pommier d'ornement, rattaché seulement par la variété
  aux pommiers d'ornement de la BDD (jamais à Malus domestica) ;
- noisetiers écrits « Corylus » (genre seul) : rattachés à l'espèce de la rubrique, avec une note ;
- « Bigarreau esperen ou bigarreau des vignes », « Reverchon (Cœur de Bœuf) » : autres noms notés dans Notes.
Port (FAQ lue le 12/12/2026) : 25 € TTC par colis (jusqu'à 8 unités : scion ou touffe = 1, quenouille = 2 à 3) ;
demi-tige expédiée seulement sur devis ; retrait à la pépinière : -10 %.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Les Fruitiers d'Émile"
PREFIXE = "LFE"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://lesfruitiersdemile.fr"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
RUBRIQUES_EXCLUES = {"greffon_porte-greffe", "materiel-plantation", "carte-cadeau"}
# Rubrique du site -> noms latins (et genres pour les petits fruits) qu'elle peut contenir : pré-sélection seulement,
# le nom latin de la fiche décide.
RUBRIQUES = {
    "pommier": ["Malus domestica"],
    "poirier": ["Pyrus communis"],
    "nashi": ["Pyrus pyrifolia"],
    "prunier": ["Prunus domestica", "Prunus salicina", "Prunus cerasifera", "Prunus insititia"],
    "cerisier": ["Prunus avium", "Prunus cerasus"],
    "pecher": ["Prunus persica"],
    "nectarine": ["Prunus persica"],
    "abricotier": ["Prunus armeniaca"],
    "amandier": ["Prunus dulcis", "Prunus amygdalus"],
    "kaki": ["Diospyros kaki"],
    "cognassier": ["Cydonia oblonga"],
    "noisetier": ["Corylus avellana", "Corylus maxima"],
    "neflier": ["Mespilus germanica"],
    "figuier": ["Ficus carica"],
    "chataignier": ["Castanea sativa"],
    "petits-fruits": ["Vaccinium", "Ribes", "Rubus"],
}
# Rubriques où le site écrit le genre seul : espèce supposée (note dans Notes)
GENRE_SEUL = {"noisetier": "Corylus avellana"}
ORNEMENT = re.compile(r"(?i)\bpommier (?:a |à )?fleurs?\b|\bd'ornement\b")
# Nom commun en tête du titre des petits fruits (« Framboisier Héritage ») et des pommiers d'ornement
PREFIXE_TITRE = re.compile(r"(?i)^(?:myrtillier|groseilles? à maquereau|groseilles?|groseilliers?|cassis(?:siers?)?|"
                           r"framboisiers?|mûriers?|pommier (?:à )?fleurs?)\s+")
TITRE_LATIN = re.compile(r'class="brxe-post-title">(.*?)</h1>\s*<div[^>]*class="brxe-text-basic">(.*?)</div>', re.S)
LIGNE = re.compile(r'<div class="wcbvp-header wcbvp-row-header[^"]*"[^>]*data-label="([^"]*)"(.*?)'
                   r'(?=<div class="wcbvp-row[ "]|<div class="wcbvp-total|$)', re.S)
FORMES = {"scion": "Scion", "quenouille": "Quenouille", "demi-tige": "Demi-tige", "touffes": "Touffe", "touffe": "Touffe"}


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _montant(fragment):
    m = re.search(r"([\d\s.]+,\d{2}|\d+)", _texte(fragment).replace(" ", ""))
    if not m:
        return None
    try:
        return float(m.group(1).replace(" ", "").replace(".", "").replace(",", "."))
    except ValueError:
        return None


def _formats(page):
    """[(forme, prix, prix barré, en stock ?, texte du stock)] du tableau des formes de la fiche."""
    res = []
    for label, bloc in LIGNE.findall(page):
        prix_bloc = re.search(r'<div class="price">(.*?)</div>', bloc, re.S)
        if not prix_bloc:
            continue
        pb = prix_bloc.group(1)
        barre = None
        d = re.search(r"<del[^>]*>(.*?)</del>", pb, re.S)
        if d:
            barre = _montant(d.group(1))
            pb = re.sub(r"<del[^>]*>.*?</del>", "", pb, flags=re.S)
        prix = _montant(pb)
        st = re.search(r'<p class="stock ([^"]*)">(.*?)</p>', bloc, re.S)
        classe, texte = (st.group(1), _texte(st.group(2))) if st else ("in-stock", "")
        res.append((_texte(label), prix, barre, "out-of-stock" not in classe, texte))
    return res


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("lesfruitiersdemile", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.pages = {}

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
                rubriques = [c.get("slug", "") for c in p.get("categories") or []]
                if not rubriques or set(rubriques) & RUBRIQUES_EXCLUES:
                    continue
                self.catalogue.append({"url": p.get("permalink", ""), "titre": _texte(p.get("name")),
                                       "rubriques": rubriques})
            if len(lot_api) < 100:
                break
            page += 1
        log.info("Les Fruitiers d'Émile : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    def _dans_rubrique(self, plante, rubriques):
        noms = [M.norm(n) for n in M.noms_latins(plante)]
        for r in rubriques:
            for latin in RUBRIQUES.get(r, []):
                ln = M.norm(latin)
                if " " not in ln:   # genre seul (petits fruits)
                    if M.norm(plante.genre) == ln:
                        return True
                elif ln in noms:
                    return True
        return False

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            if self._dans_rubrique(plante, p["rubriques"]):
                res.append(p)
            elif ORNEMENT.search(p["titre"]) and M.variete_fiches(plante, p["titre"]) \
                    and M.norm(plante.genre) == "malus":
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        try:
            cands = self.candidats(plante)
        except InterditParRobots:
            return [], [(API % 1, "Interdit par robots.txt, non lu")]
        log.info("%s %s : %d produit(s) candidat(s)", plante.id, plante.nom_latin, len(cands))
        for p in cands:
            o, a = self._analyser(plante, p, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _page(self, url):
        if url not in self.pages:
            self.pages[url] = self.http.get(url).text
        return self.pages[url]

    def _variete(self, plante, titre, notes):
        """Variété : celle de l'onglet Fiches citée dans le titre, sinon le titre sans nom commun ni autres noms."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v
        reste = PREFIXE_TITRE.sub("", titre).strip()
        autres = re.findall(r"\(([^)]*)\)", reste)
        reste = re.sub(r"\s*\([^)]*\)", "", reste).strip()
        if re.search(r"\sou\s", reste):
            reste, ou = re.split(r"\s+ou\s+", reste, maxsplit=1)
            autres.append(ou)
        if autres:
            notes.append("Autres noms sur le site : " + ", ".join(a.strip() for a in autres))
        v = M.variete_fiches(plante, reste)
        if v:
            return v
        if reste:
            notes.append(f"Variété trouvée : {reste} (absente de l'onglet Fiches)")
        return reste

    def _analyser(self, plante, p, aujourdhui):
        url = p["url"]
        page = self._page(url)
        m = TITRE_LATIN.search(page)
        if not m:
            return [], [(url, "Fiche sans nom latin sous le titre")]
        titre, latin = _texte(m.group(1)), _texte(m.group(2))
        notes = []
        ornement = bool(ORNEMENT.search(titre))
        if ornement:
            # « Pommier fleur Evereste » écrit Malus domestica : seulement les pommiers d'ornement, par la variété
            if M.norm(plante.genre) != "malus" or "domestica" in M.norm(plante.espece) \
                    or not M.variete_fiches(plante, titre):
                return [], [(url, f"Pommier d'ornement « {titre} » (écrit {latin}) : pas rattaché à {plante.nom_latin}")]
            notes.append(f"Pommier d'ornement écrit « {latin} » sur le site : rapproché par la variété de l'onglet Fiches")
        elif M.latin_sur_fiche(plante, [latin], url=url, titre=f"{titre} {latin}"):
            regle = M.recu_d_une_autre_plante(plante, [f"{titre} {latin}", url])
            if regle:
                notes.append(f"Nom latin écrit « {latin} » sur le site ({regle[1]})")
            equiv = M.equivalence_utilisee(plante, [latin])
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif M.norm(latin) == M.norm(plante.genre) and any(
                M.norm(GENRE_SEUL.get(r, "")) == M.norm(plante.nom_latin) for r in p["rubriques"]):
            notes.append(f"Nom latin écrit « {latin} » (genre seul) : espèce de la rubrique du site")
        elif M.latin_approche(plante, [latin]):   # faute de frappe du site (« Rubus Ideaus »)
            notes.append(f"Nom latin écrit « {latin} » sur la fiche")
        else:
            return [], [(url, f"Nom latin « {latin} » différent de {plante.nom_latin}")]
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce du genre sur « {titre} » : aucun prix relevé")]

        regle = M.recu_d_une_autre_plante(plante, [f"{titre} {latin}", url])
        variete = (regle[0] if regle and regle[0] else "") or self._variete(plante, titre, notes)
        formats = _formats(page)
        if not formats:
            return [], [(url, "Tableau des formes absent : aucun prix relevé")]
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        offres = []
        for label, prix, barre, dispo, statut in formats:
            if not prix:
                continue
            n = list(notes)
            forme = FORMES.get(M.norm(label).replace(" ", "-"), label)
            if forme == "Demi-tige":
                n.append("Demi-tige expédiée seulement sur devis (port à part) ; retrait à la pépinière possible")
            if barre and barre > prix + 0.005:
                n.append(f"Promotion (prix barré {prix_fr(barre)} €)")
            if not dispo and statut:
                n.append(f"Site : « {statut} » (vente de novembre à février)")
            offres.append(Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(prix),
                                "EUR", "Racines nues", "En stock" if dispo else "Rupture", "", aujourdhui, "",
                                "À vérifier", " ; ".join(n), nom_latin, forme))
        if not offres:
            return [], [(url, "Prix absent")]
        return offres, []
