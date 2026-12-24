"""Adaptateur Pépinières Rouxel (https://www.pepinieres-rouxel.fr, PrestaShop 1.7, Bretagne).

Méthode : la recherche (?search_query=) est interdite par robots.txt ; l'index vient du sitemap public
(1_fr_0_sitemap.xml, environ 1 230 fiches ; dates de 2024 mais prix et stock à jour sur les fiches), mis en
cache 7 jours dans cache/. Le titre des images est le nom du produit, presque toujours latin
(« Hydrangea paniculata ‘Limelight’ - Hortensia paniculé ») ; quelques noms du site sont traduits par
NOMS_SITE (Olivier, Azalea japonica / mollis, Rosa (grimpant)). Une fiche est candidate si son titre contient
le genre ou un nom latin de la plante ; le nom latin du <h1> (avant « - ») valide seul le rapprochement.

Déclinaisons : la page ne les liste pas toutes. Le thème n'affiche, pour le choix en cours, que les valeurs
compatibles de chaque groupe (Conditionnement, Format, Hauteur…), et la fiche ouverte avec
« ?group[1]=…&group[5]=… » montre la combinaison choisie (prix, disponibilité). Les combinaisons sont donc
parcourues de proche en proche, au plus MAX_COMBINAISONS pages par fiche. Disponibilité : « En stock » et
« Derniers articles en stock » = en stock ; « Non disponible actuellement… » et « Produit disponible avec
d'autres options » (cette combinaison est épuisée) = rupture. Une fiche retirée renvoie vers sa catégorie.
"""
import datetime as dt
import glob
import html
import json
import logging
import os
import re
from urllib.parse import quote

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, lot, prix_fr, repartis, taille_contenant
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Pépinières Rouxel"
PREFIXE = "RXL"  # préfixe des identifiants de relevé (outils/lot.sh) ; ROU est pris par Roué Pépinières
BASE = "https://www.pepinieres-rouxel.fr"
SITEMAPS = [BASE + "/1_fr_0_sitemap.xml"]
DUREE_CACHE_JOURS = 7
MAX_COMBINAISONS = 20  # pages lues au plus par fiche produit pour parcourir ses déclinaisons
# Noms du site sans nom latin de la BDD : (motif en tête du nom, nom latin de la BDD)
NOMS_SITE = [
    (re.compile(r"^olivier\b", re.I), "Olea europaea"),
    (re.compile(r"^azal[eé]a japonica\b", re.I), "Rhododendron Hybrides azalées japonaises"),
    (re.compile(r"^azal[eé]a mollis\b", re.I), "Rhododendron Hybrides azalées caduques"),
    (re.compile(r"^rosa \(grimpant\)", re.I), "Rosa Hybrides grimpants"),
]
EXCLUS = re.compile(r"\b(carte cadeau|terreau|terre de|engrais|paillage|tuteur|sécateur|secateur|gant|livre)\b", re.I)
SELECT = re.compile(r'<span class="control-label">([^<]*)</span>\s*<select[^>]*name="group\[(\d+)\]"[^>]*>(.*?)</select>',
                    re.S)
OPTION = re.compile(r'<option value="(\d+)" title="([^"]*)"( selected)?')
EN_STOCK = ("en stock",)  # « En stock », « Derniers articles en stock »


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _nom_site(nom):
    """(nom latin du produit (avant « - »), nom du site traduit ou "", nom de la BDD visé ou "")."""
    latin = nom.split(" - ")[0].strip()
    for motif, bdd in NOMS_SITE:
        m = motif.search(latin)
        if m:
            return motif.sub(bdd, latin), m.group(0), bdd
    return latin, "", ""


def _pot(valeur):
    """« Conteneur 7.5 L (C7.5) », « C   3L », « C 180L » -> « Pot 7,5 L » (lu par contenant())."""
    m = re.search(r"\b(?:conteneur|c)\s*([\d.,]+)\s*l\b", valeur, re.I)
    return f"Pot {m.group(1)} L" if m else valeur


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieresrouxel", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.pages = {}

    # ---------- index du catalogue ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_rxl_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = []
        for sm in SITEMAPS:
            for bloc in re.findall(r"<url>(.*?)</url>", self.http.get(sm).text, re.S):
                m = re.search(r"<loc><!\[CDATA\[(.*?)\]\]>", bloc)
                if not m or not re.search(r"/\d+-[^/]+\.html$", m.group(1)) or "<image:image>" not in bloc:
                    continue
                t = re.search(r"<image:title><!\[CDATA\[(.*?)\]\]>", bloc)
                produits.append({"url": m.group(1), "titre": _texte(t.group(1)) if t else ""})
        f = os.path.join(config.DOSSIER_CACHE, f"index_rxl_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        genre = M.norm(plante.genre)
        res = []
        for p in self._index():
            if EXCLUS.search(p["titre"]):
                continue
            slug = re.sub(r"^\d+-", "", p["url"].rsplit("/", 1)[-1][:-5]).replace("-", " ")
            tn = M.norm(f"{_nom_site(p['titre'])[0]} {slug}")
            if any(M.contient(tn, n) for n in M.noms_latins(plante)) or (genre and M.contient(tn, plante.genre)):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _lire(self, url, choix=()):
        """Une page de la fiche, pour un choix de déclinaison : (nom, prix, groupes, disponibilité)."""
        q = "&".join(f"{quote(f'group[{g}]')}={v}" for g, v in choix)
        t = self.http.get(f"{url}?{q}" if q else url).text
        h1 = re.search(r'<h1 class="h1"[^>]*>(.*?)</h1>', t, re.S)
        prix = re.search(r'itemprop="price" content="([^"]*)"', t)
        groupes = [(g, _texte(lab).split("(")[0].strip(), OPTION.findall(corps)) for lab, g, corps in SELECT.findall(t)]
        dispo = re.search(r'id="product-availability"[^>]*>(.*?)</span>', t, re.S)
        return {"nom": _texte(h1.group(1)) if h1 else "",
                "prix": float(prix.group(1)) if prix and prix.group(1) else None,
                "groupes": groupes,
                "dispo": _texte(re.sub(r"&#x\w+;", "", dispo.group(1))) if dispo else ""}

    def _page(self, url):
        """Nom du produit et toutes ses combinaisons (parcourues de proche en proche)."""
        if url in self.pages:
            return self.pages[url]
        depart = self._lire(url)
        combis, vues, a_lire, lues = [], set(), [depart], 1
        while a_lire:
            p = a_lire.pop(0)
            choisi = [(g, lab, next((t for v, t, s in opts if s), ""), next((v for v, t, s in opts if s), ""))
                      for g, lab, opts in p["groupes"]]
            cle = tuple(c[3] for c in choisi)
            if cle in vues:
                continue
            vues.add(cle)
            combis.append({"valeurs": [(lab, t) for g, lab, t, v in choisi], "prix": p["prix"], "dispo": p["dispo"]})
            # Autres valeurs de chaque groupe, les groupes précédents gardant leur choix
            for i, (g, lab, opts) in enumerate(p["groupes"]):
                avant = [(c[0], c[3]) for c in choisi[:i]]
                for v, t, s in opts:
                    if s or lues >= MAX_COMBINAISONS:
                        continue
                    lues += 1
                    a_lire.append(self._lire(url, avant + [(g, v)]))
        self.pages[url] = {"nom": depart["nom"], "combis": combis, "tronque": lues >= MAX_COMBINAISONS}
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
        cv = re.search(r"[‘'’](.+?)[’‘']", latin)
        if cv:
            return re.sub(r"[®™]", "", cv.group(1)).strip(), False
        return "", True

    def _format(self, valeurs):
        """(contenant, hauteur ou forme, notes) d'une combinaison."""
        cont, haut, fme, notes, brut = "", "", "", [], []
        for lab, val in valeurs:
            ll = lab.lower()
            brut.append(val)
            if ll.startswith("conditionnement"):
                cont = contenant(_pot(val))
            elif ll.startswith("hauteur de la plante"):
                haut = hauteur(f"hauteur {val}") or val
            elif ll.startswith("format"):
                fme = forme(val) or val
            elif val:
                notes.append(f"{lab} {val}")
        texte = " ".join(brut)
        if not cont:
            cont = contenant(_pot(texte))
        nb = lot(texte)
        if nb:
            notes.append(f"lot de {nb}")
        if not cont:
            notes.append(f"Format non reconnu : « {texte} »" if texte else "Format non indiqué")
        if haut and fme:
            notes.insert(0, f"Forme : {fme}")
        return cont, haut or fme or forme(texte) or "", notes

    def _analyser(self, plante, url, page, aujourdhui):
        titre = page["nom"]
        if not titre or not page["combis"] or all(c["prix"] is None for c in page["combis"]):
            return [], [(url, "Fiche retirée du site (renvoie vers une catégorie) : aucun prix relevé")]
        latin, traduit, vise = _nom_site(titre)
        if traduit and M.norm(vise) != M.norm(plante.nom_latin):
            # « Azalea mollis » désigne une autre fiche (azalées caduques) : pas de rapprochement par la variété
            return [], [(url, f"« {traduit} » (fiche « {titre} ») correspond à {vise}, pas à {plante.nom_latin}")]
        notes_page = [f"Nom du site « {traduit} » lu comme {vise}"] if traduit else []
        if M.latin_sur_fiche(plante, [latin], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [latin])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [latin])
            mots = M.norm(latin).split()
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif mots[:1] == [M.norm(plante.genre)] and M.variete_fiches(plante, latin):
                notes_page.append(f"Espèce absente de la fiche (« {latin} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin « {latin} » (fiche « {titre} ») différent de {plante.nom_latin}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, latin, titre)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if page["tronque"]:
            notes_page.append(f"plus de {MAX_COMBINAISONS} déclinaisons : toutes n'ont pas été lues")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for c in page["combis"]:
            if not c["prix"]:
                continue
            cont, haut, notes = self._format(c["valeurs"])
            dispo = "En stock" if c["dispo"].lower().endswith(EN_STOCK) else "Rupture"
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(c["prix"]),
                      "EUR", cont, dispo, "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes_page + notes), nom_latin, haut)
            o.tri = taille_contenant(cont) * 1000 + float(c["prix"])
            groupes = {lab.lower(): val for lab, val in c["valeurs"]}
            o.circ = groupes.get("circonférence du tronc", "")
            o.tronc = f"tronc {groupes['hauteur du tronc']}" if groupes.get("hauteur du tronc") else ""
            lignes.append(o)
        # Deux tiges de même circonférence, tronc de 120 ou de 180 cm : deux prix (24/12/2026) ; la hauteur du tronc n'est
        # ajoutée qu'aux formats qui se ressemblent : ailleurs le libellé, donc l'historique des prix, ne change pas
        jumelles = [o for o in lignes if o.tronc and any(
            (x.contenant, x.hauteur_forme, x.circ) == (o.contenant, o.hauteur_forme, o.circ) and x.prix != o.prix for x in lignes)]
        for o in jumelles:
            o.hauteur_forme = ", ".join(x for x in (o.hauteur_forme, o.tronc) if x)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
