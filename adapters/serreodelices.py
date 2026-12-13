"""Adaptateur Serre o délices (https://serreodelices.com, WooCommerce), producteur de plants d'aromatiques,
condimentaires et légumes perpétuels.

Méthode : l'API publique Store de WooCommerce (/wp-json/wc/store/v1/products, robots.txt ne l'interdit pas) donne
tout le catalogue (~157 produits, 2 pages de 100) : nom, lien, prix en centimes, prix barré, stock, rubriques et
attributs (Genre, Espèce, Contenant). Aucune fiche HTML n'est ouverte.

Particularités :
- titre « Nom commun – Genre espèce ‘Variété’ » (entités HTML décodées) ;
- les attributs « Genre : » et « Espèce : » de la fiche servent seulement de texte d'appoint pour le nom latin
  (ils sont parfois faux : le lavandin Grosso est noté « angustifolia ») ; le titre fait foi ;
- format : attribut « Contenant : » (presque toujours « Pot de 10cm ») ;
- un seul produit « variable » (capucine orange ou rose) : déclinaisons de couleur au même prix, relevées en une
  offre (couleurs en note) ;
- nom latin écrit avec une faute (« Levisticum officinalis ») : rapproché à 2 lettres près ; titre sans nom
  latin (« Pied de Tomate Cerise », « Laitue pommée ») : rapproché par le nom commun de la BDD ;
- rubrique « accessoires » et produits sans prix (carte cadeau) écartés.
"""
import html
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, lot, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Serre o délices"
PREFIXE = "SOD"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://serreodelices.com"
API = BASE + "/wp-json/wc/store/v1/products?per_page=100&page=%d"
RUBRIQUES_EXCLUES = {"accessoires"}
# Titre sans nom latin (pas de « – Genre espèce ») : rapprochement par le nom commun
SANS_LATIN = re.compile(r"^[^–-]*$")
DEBUT = re.compile(r"(?i)^(pied|plant)s? d[e']\s*")  # « Pied de Tomate Cerise » : le nom commun vient ensuite


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _prix(prices, cle):
    try:
        return int(prices[cle]) / 10 ** int(prices.get("currency_minor_unit", 2))
    except (KeyError, TypeError, ValueError):
        return None


def _attribut(p, debut):
    """Valeur d'un attribut de la fiche (« Contenant : » -> « Pot de 10cm »)."""
    for a in p.get("attributes") or []:
        if _texte(a.get("name")).lower().startswith(debut.lower()):
            return " ".join(_texte(t.get("name")) for t in a.get("terms") or []).strip()
    return ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("serreodelices", (None, None))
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
                rubriques = [c.get("slug", "") for c in p.get("categories") or []]
                if not rubriques or set(rubriques) & RUBRIQUES_EXCLUES:
                    continue
                pr = p.get("prices") or {}
                couleurs = sorted({_texte(a.get("value")) for v in p.get("variations") or []
                                   for a in v.get("attributes") or [] if a.get("value")})
                self.catalogue.append({
                    "url": p.get("permalink", ""),
                    "titre": _texte(p.get("name")),
                    "latin_fiche": " ".join(x for x in (_attribut(p, "Genre"), _attribut(p, "Espèce")) if x),
                    "contenant": _attribut(p, "Contenant"),
                    "declinaisons": couleurs,
                    "rubriques": rubriques,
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
        log.info("Serre o délices : %d produits (API Store)", len(self.catalogue))
        return self.catalogue

    @staticmethod
    def _approche(plante, titre):
        """Nom latin à 1 ou 2 lettres près, sauf si l'épithète écrite est celle d'une autre fiche de la BDD
        (« Tropaeolum majus » n'est pas une faute pour Tropaeolum minus)."""
        approche = M.latin_approche(plante, [titre])
        if not approche or M.autre_espece(plante, titre):
            return None
        epithete = M.norm(approche).split()[-1]
        autre = M.especes_bdd().get(M.norm(plante.genre), {}).get(epithete)
        return None if autre and autre[0] != plante.id else approche

    @staticmethod
    def _variete(plante, titre, mode):
        """Variété lue dans la partie latine du titre (« … – Ocimum basilicum ‘Coldasil’ ») : le nom commun
        qui précède (« Santoline grise », « Sauge officinale ») n'est pas une variété."""
        if mode == "nom commun":
            return M.variete_du_titre(plante, titre)
        segments = [x.strip() for x in re.split(r"\s?[–-]\s|\s[–-]\s?", titre) if x.strip()]
        latin = next((x for x in reversed(segments) if M.contient(M.norm(x), plante.genre)), "")
        if not latin:
            return "", True
        v = M.variete_fiches(plante, latin)
        if v:
            return v, True
        if mode == "approche":  # épithète mal écrite : seul un cultivar entre guillemets compte
            c = M.cultivar_cite(latin)
            return (c, False) if c else ("", True)
        latin = re.sub(r"(?<= )[xX×] ", "", latin)  # « Monarda X didyma » -> « Monarda didyma »
        for n in M.noms_latins(plante):
            reste = M._apres(latin, n)
            if reste is not None:
                reste = M.cultivar_cite(latin) or re.sub(r"^var\.?\s+", "", reste).strip(" '\"‘’")
                return (reste, False) if reste else ("", True)
        return M.variete_du_titre(plante, latin)

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            mode = M.est_candidat(plante, p["titre"], p["url"].rstrip("/"))
            if not mode and self._approche(plante, p["titre"]):
                mode = "approche"  # faute d'orthographe du site (« Anthriscum cerefolium »)
            if not mode and SANS_LATIN.search(p["titre"]) and not p["latin_fiche"] \
                    and M.candidat_nom_commun(plante, DEBUT.sub("", p["titre"]).split()[0]):
                mode = "nom commun"  # « Pied de Tomate Cerise », « Laitue pommée ‘Belle de Mai’ »
            if mode:
                res.append((p, mode))
        return res[: config.MAX_FICHES_PAR_PLANTE]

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
            approche = M.latin_approche(plante, textes)
            if not approche:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
            notes.append(f"Nom latin écrit « {approche} » sur la fiche")
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce du genre sur « {titre} » : aucun prix relevé")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        if not p["prix"]:
            return [], [(url, "Prix absent")]

        variete, connue = self._variete(plante, titre, mode)
        variete = re.sub(r"\s*\(.*$", "", variete).strip(" '‘’‛-–") if variete else ""
        if variete and not connue:
            v2 = M.variete_fiches(plante, variete)
            if v2:
                variete = v2
            else:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        cont = contenant(p["contenant"]) or p["contenant"] or contenant(titre)
        if not cont:
            notes.append("Contenant non précisé")
        nb = lot(titre)
        if nb:
            notes.append(f"lot de {nb}")
        if p["declinaisons"]:
            notes.append("Couleurs au choix : " + ", ".join(p["declinaisons"]))
        if p["barre"] and p["barre"] > p["prix"] + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(p['barre'])} €)")
        dispo = p["stock"] and p["achetable"]
        if not dispo and p["statut"]:
            notes.append(f"Site : « {p['statut']} »")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(p["prix"]),
                      p["devise"], cont, "En stock" if dispo else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")], []
