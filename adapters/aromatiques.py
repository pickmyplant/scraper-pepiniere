"""Adaptateur Aromatiques.fr (https://www.aromatiques.fr, PrestaShop, pépinière de Sandillon (45) : plantes
aromatiques et médicinales, plants de légumes anciens, petits fruits).

Méthode : la recherche (/recherche, search_query) est interdite par robots.txt. L'index réunit
- le sitemap public (1_index_sitemap.xml → 1_fr_0_sitemap.xml, environ 800 fiches produits) : adresse et identifiant ;
- les titres des 5 grandes catégories du menu (Aromatiques, Médicinales, Légumes anciens, Petits fruits,
  Biodiversité ; 24 produits par page, ?page=N autorisé), car le nom dans l'adresse est parfois périmé
  (« 697-tomate-tiger-tom » vend la « Tomate Green zebra »).
Il est mis en cache 7 jours dans cache/.
Chaque fiche candidate est ouverte : le JSON-LD Product porte une description en deux lignes,
« Thymus vulgaris » puis « Pot carré 9X9cm 0,5L » (nom latin, variété entre guillemets, puis conditionnement) ;
le nom latin et le titre <h1> valident le rapprochement. Prix TTC, stock réel et disponibilité viennent des
données produit (data-product). Une fiche = un format, sans déclinaisons. Les « Lot de 3 … » d'une même plante
sont notés « lot de N » (regroupés par core/lots.py) ; les assortiments de plusieurs plantes sont écartés.
Frais de port : onglet Livraison de la BDD (6,90 €, offerts dès 69 €, commande minimum 15 €), pas par offre.
Repris le 15/12/2026 d'une branche non publiée (essai ARO-2026-12-13-E1 du 13/12 : 5 plantes, 40 lignes, Complet),
sous le préfixe ATQ.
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
from core.formatting import Offre, contenant, hauteur, prix_fr
from core.http import InterditParRobots, ClientPoli

log = logging.getLogger("scraper")

NOM = "Aromatiques.fr"
MISE_EN_SERVICE = "essai"   # essai -> rodage -> auto (compétence nouvel-adaptateur)
PREFIXE = "ATQ"  # préfixe des identifiants de relevé (outils/lot.sh) ; ARO est celui d'Aromaticulture
BASE = "https://www.aromatiques.fr"
SITEMAP = BASE + "/1_index_sitemap.xml"
CATEGORIES = ["/8-aromatiques", "/6-medicinales", "/10-legumes-anciens", "/35-plants-de-petits-fruits",
              "/115-favoriser-la-biodiversite"]
DUREE_CACHE_JOURS = 7
FICHE = re.compile(r"^https://www\.aromatiques\.fr/[^?#]*/(\d+)-[^/?#]+\.html$")
# Fiches sans plante (cartes cadeaux, graines, terreau, outils…), reconnues à leur titre ou à leur adresse
EXCLUS = re.compile(r"\b(carte[s]? cadeau|sachet de graines|graines? de|terreau|engrais|outil|livre|coffret)\b", re.I)
# Plusieurs plantes différentes dans un même colis
ASSORTIMENT = re.compile(r"\b(assortiment|collection|kit|panach[ée]|m[ée]lange)\b", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _format(cond):
    """« Pot carré 9X9cm 0,5L » -> « Pot 0,5 L » ; « 3 X Pots carrés 10X10cm 0,75L » -> « Pot 0,75 L »."""
    c = re.sub(r"\s+", " ", cond or "")
    m = re.search(r"([\d]+(?:[.,]\d+)?)\s*(?:l|litres?)\b", c, re.I)
    if m and re.search(r"\b(pot|godet|conteneur|bac)", c, re.I):
        return f"{'Godet' if re.search(r'godet', c, re.I) else 'Pot'} {m.group(1).replace('.', ',')} L"
    return contenant(c)


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("aromatiques", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.pages = {}

    # ---------- index ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_atq_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits = {}
        # 1. Sitemap : toutes les fiches (adresse seulement)
        t = self.http.get(SITEMAP).text
        for sm in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)", t):
            for u in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)", self.http.get(sm).text):
                m = FICHE.match(u)
                if m:
                    produits.setdefault(m.group(1), {"url": u, "titre": ""})
        nb_sitemap = len(produits)
        # 2. Titres des grandes catégories (le nom de l'adresse peut être périmé)
        for cat in CATEGORIES:
            page = 1
            while page <= 60:
                t = self.http.get(BASE + cat + (f"?page={page}" if page > 1 else "")).text
                nouveaux = 0
                for bloc in re.split(r"js-product-miniature", t)[1:]:
                    ident = re.search(r'data-id-product="(\d+)"', bloc)
                    m = re.search(r'<a href="([^"#]+)"[^>]*class="product-miniature__title"[^>]*>(.*?)</a>', bloc, re.S)
                    if not ident or not m:
                        continue
                    p = produits.setdefault(ident.group(1), {"url": m.group(1), "titre": ""})
                    if not p["titre"]:
                        p["titre"] = _texte(m.group(2))
                        nouveaux += 1
                if not nouveaux or f"page={page + 1}" not in t:
                    break
                page += 1
        produits = list(produits.values())
        if nb_sitemap < 300:
            log.warning("Sitemap incomplet ? %d fiches seulement", nb_sitemap)
        f = os.path.join(config.DOSSIER_CACHE, f"index_atq_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index : %d produits (%d avec titre) (%s)", len(produits), sum(1 for p in produits if p["titre"]), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        noms_communs = [n for n in [plante.nom_commun] + plante.autres_noms if n]
        res = []
        for p in self._index():
            slug = re.sub(r"^\d+-|\.html$", "", p["url"].rsplit("/", 1)[-1]).replace("-", " ")
            tn = M.norm(f"{p['titre']} {slug}")
            if EXCLUS.search(f"{p['titre']} {slug}"):
                continue
            if (any(M.contient(tn, n) for n in M.noms_latins(plante))
                    or (not plante.espece and M.contient(tn, plante.genre))
                    or any(M.contient(tn, n) for n in noms_communs)):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _page(self, url):
        if url not in self.pages:
            t = self.http.get(url).text
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            # data-product entre guillemets ou entre apostrophes selon les fiches (« 904-tomate-coeur-de-boeuf-noire »)
            d = re.search(r'data-product="([^"]*)"', t) or re.search(r"data-product='([^']*)'", t)
            try:
                d = json.loads(html.unescape(d.group(1))) if d else {}
            except ValueError:
                d = {}
            ld = {}
            for x in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S):
                try:
                    j = json.loads(x)
                except ValueError:
                    continue
                if isinstance(j, dict) and j.get("@type") == "Product":
                    ld = j
                    break
            lignes = [l.strip() for l in html.unescape(ld.get("description") or "").splitlines() if l.strip()]
            self.pages[url] = {"nom": _texte(h1.group(1)) if h1 else _texte(d.get("name")), "data": d,
                               "latin": lignes[0] if lignes else "", "cond": " ".join(lignes[1:])}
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
            o, a = self._analyser(plante, page, url, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        else:
            offres = sorted((o for o in offres if o.prix), key=lambda o: o.tri) + [o for o in offres if not o.prix]
        return offres, anomalies

    def _variete(self, plante, textes, latin):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        v = M.variete_fiches(plante, " ".join(textes))
        if v:
            return v, True
        for t in textes:
            m = M._CITE.search(t)   # « Solanum lycopersicum "Green Zebra" », « Piment "Habanero" »
            if m:
                return m.group(1).strip(), False
        # Variété sans guillemets après le nom latin : « Mentha spicata Ingauno », « Petroselinum crispum tuberosum »
        mots = latin.split()
        if plante.espece and len(mots) > 2 and M.norm(" ".join(mots[:2])) == M.norm(plante.nom_latin) \
                and not re.match(r"(?i)(x|×|subsp|ssp|var|f)\.?$", mots[2]):
            reste = " ".join(mots[2:]).strip(" .,;")
            v = M.variete_fiches(plante, f"'{reste}'")
            return (v, True) if v else (reste, False)
        return "", True

    def _analyser(self, plante, page, url, aujourdhui):
        titre, d, latin, cond = page["nom"] or url, page["data"], page["latin"], page["cond"]
        notes = []
        textes = [titre, latin]
        if M.latin_sur_fiche(plante, textes):
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, textes)
            if not approche:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {titre} » : aucun prix relevé")]
            notes.append(f"Nom latin écrit « {approche} » sur la fiche")
        if M.est_melange(titre) or ASSORTIMENT.search(titre):
            return [], [(url, f"Assortiment de plusieurs plantes (« {titre} ») : aucun prix relevé")]
        if not d:
            return [], [(url, f"Données produit absentes (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, textes, latin)
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        var_col = variete or "Espèce type"

        cont = _format(cond) or _format(titre)
        if cond and not cont:
            notes.append(f"Conditionnement : {cond}")
        n = re.match(r"\s*(\d+)\s*x\b", cond, re.I) or re.search(r"\blot de (\d+)\b", titre, re.I)
        if n and int(n.group(1)) > 1:
            notes.append(f"lot de {n.group(1)}")
        h = hauteur(titre) or ""
        if d.get("attributes"):
            notes.append("Plusieurs déclinaisons sur la fiche (prix de la déclinaison affichée par défaut)")

        prix = d.get("price_amount")
        dispo = d.get("availability") in ("available", "in_stock", "last_remaining_items") and prix \
            and str(d.get("available_for_order", "1")) == "1"
        if not dispo:
            msg = d.get("availability_message") or "Rupture de stock"
            o = Offre(plante.id, plante.nom_commun, var_col, NOM, url, "", "EUR", cont, "Rupture", "", aujourdhui,
                      "", "À vérifier", " ; ".join(notes + [f"Non disponible à la vente (« {msg} »)"]), nom_latin, h)
            return [o], []
        stock = d.get("quantity")
        if isinstance(stock, int) and 0 < stock <= 5:
            notes.append(f"Plus que {stock} en stock")
        barre = d.get("price_without_reduction")
        if d.get("has_discount") and barre and float(barre) > float(prix) + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")
        o = Offre(plante.id, plante.nom_commun, var_col, NOM, url, prix_fr(prix), "EUR", cont, "En stock", "",
                  aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin, h)
        o.tri = float(prix)
        return [o], []
