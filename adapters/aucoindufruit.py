"""Adaptateur Au coin du fruit (https://aucoindufruit.fr, pépinière bio de fruitiers en Ariège, site Next.js).

Étude du 12/12/2026 : robots.txt autorise tout. Catalogue = sitemap-products.xml (environ 235 fiches
/pepiniere/<espèce>/<variété>) ; une fiche = une variété. Pages des espèces (/pepiniere/<espèce>, environ 27)
lues une fois pour le nom latin (« latinName », ex. figuier -> Ficus carica), qui sert à la pré-sélection.
Fiche : données du composant « treeProduct » dans la charge Next.js (self.__next_f) :
- sizes {Moyen, Grand…} : prix de base en centimes et description (« Entre 1 et 2 m », « Figuier d'un an ») ;
- shapes / rootstocks / packagings : suppléments en centimes (Scion +2 €, Pyrodwarf +2 €, Pot 2,5 L +1,80 €) ;
- trees : chaque arbre de la pépinière, avec saleStatus (onSale = en vente ; paid, reserved, shipped,
  inProduction, dead… = non vendable). Une ligne par combinaison taille/forme/porte-greffe/contenant
  d'arbres « onSale » ; prix = somme des parts (vérifié contre le prix minimum du JSON-LD).
- promotion {enabled, discount (centimes)} : remise retirée du prix si active.
Aucun arbre « onSale » : une ligne « Rupture » sans prix (le JSON-LD dit alors OutOfStock).
"""
import html
import json
import logging
import re

import config
from core import matching as M
from core.formatting import Offre, contenant, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Au coin du fruit"
PREFIXE = "ACF"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://aucoindufruit.fr"
SITEMAP_PRODUITS = BASE + "/sitemap-products.xml"
RSC = re.compile(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', re.S)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _charge_next(page):
    """Texte de la charge Next.js (morceaux self.__next_f.push décodés et réunis)."""
    morceaux = []
    for m in RSC.findall(page):
        try:
            morceaux.append(json.loads(f'"{m}"'))
        except ValueError:
            continue
    return "".join(morceaux)


def _objet(texte, cle):
    """Premier objet JSON qui suit « "cle": » dans le texte, sinon None."""
    i = texte.find(f'"{cle}":{{')
    if i < 0:
        return None
    try:
        return json.JSONDecoder().raw_decode(texte[i + len(cle) + 3:])[0]
    except ValueError:
        return None


def latin_corrige(espece, latin):
    """Le 26/12/2026 le site écrit « Pyrus communis » pour ses pommiers (/pepiniere/pommier/…), qui partaient en poirier P390
    et ne rentraient plus dans le pommier P470. Le dossier de la page dit l'espèce."""
    if espece == "pommier" and M.contient(M.norm(latin), "pyrus"):
        return "Malus domestica"
    return latin


def hauteur_taille(desc):
    """« Entre 1 et 2 m » -> « 1-2 m » ; « Supérieur à 2 m » -> « Plus de 2 m » ; sinon vide."""
    d = (desc or "").strip()
    m = re.search(r"(?i)entre\s*([\d.,]+)\s*(cm|m)?\s*et\s*([\d.,]+)\s*(cm|m)\b", d)
    if m:
        return f"{m.group(1)}-{m.group(3)} {m.group(4)}"
    m = re.search(r"(?i)(?:sup[ée]rieur|plus)\s*(?:à|de)\s*([\d.,]+)\s*(cm|m)\b", d)
    if m:
        return f"Plus de {m.group(1)} {m.group(2)}"
    m = re.search(r"(?i)(?:inf[ée]rieur|moins)\s*(?:à|de)\s*([\d.,]+)\s*(cm|m)\b", d)
    if m:
        return f"Moins de {m.group(1)} {m.group(2)}"
    return ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("aucoindufruit", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.latins = {}
        self.fiches = {}

    # ---------- catalogue ----------
    def _latin_espece(self, slug):
        if slug not in self.latins:
            latin = ""
            try:
                s = _charge_next(self.http.get(f"{BASE}/pepiniere/{slug}").text)
                m = re.search(r'"latinName":"([^"]*)"', s)
                latin = m.group(1) if m else ""
            except InterditParRobots:
                pass
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                log.warning("Au coin du fruit : espèce %s illisible (%s)", slug, e.__class__.__name__)
            self.latins[slug] = latin_corrige(slug, latin)
        return self.latins[slug]

    def _catalogue(self):
        if self.catalogue is None:
            xml = self.http.get(SITEMAP_PRODUITS).text
            urls = re.findall(r"<loc>\s*(https://aucoindufruit\.fr/pepiniere/[^/<\s]+/[^/<\s]+)\s*</loc>", xml)
            self.catalogue = []
            for u in dict.fromkeys(urls):
                espece, variete = u.rstrip("/").split("/")[-2:]
                self.catalogue.append({"url": u, "espece": espece,
                                       "titre": f"{espece.replace('-', ' ')} {variete.replace('-', ' ')}"})
            log.info("Au coin du fruit : %d fiches dans le sitemap", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        res = []
        for p in self._catalogue():
            latin = self._latin_espece(p["espece"])
            if M.est_candidat(plante, f"{latin} {p['titre']}", p["url"]):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            page = self.http.get(url).text
            ld = {}
            for bloc in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
                try:
                    j = json.loads(bloc)
                except ValueError:
                    continue
                if isinstance(j, dict) and j.get("@type") == "Product":
                    ld = j
                    break
            self.fiches[url] = {"ld": ld, "produit": _objet(_charge_next(page), "treeProduct") or {},
                                "h1": " ".join(_texte(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S))}
        return self.fiches[url]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            url = p["url"]
            try:
                fiche = self._fiche(url)
            except InterditParRobots:
                anomalies.append((url, "Interdit par robots.txt, non lu"))
                continue
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, fiche, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, url, fiche, aujourdhui):
        prod, ld = fiche["produit"], fiche["ld"]
        if not prod:
            return [], [(url, "Données produit (treeProduct) absentes de la fiche")]
        espece = prod.get("species") or {}
        ecrit = espece.get("latinName") or ""
        latin = latin_corrige(url.rstrip("/").split("/")[-2], ecrit)
        nom_var = ((prod.get("variety") or {}).get("name") or "").strip()
        titre = ld.get("name") or fiche["h1"] or f"{espece.get('name', '')} {nom_var}"
        notes_page = [] if latin == ecrit else [f"Nom latin écrit « {ecrit} » sur la fiche d'un pommier"]
        if not M.latin_sur_fiche(plante, [latin, titre], url=url, titre=titre):
            approche = M.latin_approche(plante, [latin])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(latin), plante.genre) and M.variete_fiches(plante, titre):
                notes_page.append(f"Espèce écrite « {latin} » sur la fiche ; rapproché par la variété")
            else:
                return [], [(url, f"Nom latin « {latin or '?'} » différent de {plante.nom_latin} (« {titre} »)")]

        variete = M.variete_fiches(plante, titre) or M.variete_fiches(plante, nom_var) or ""
        if not variete and nom_var:
            variete = nom_var
            notes_page.append(f"Variété trouvée : {nom_var} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        methodes = [m for m in prod.get("cultivationMethods") or [] if m]
        if methodes:
            notes_page.append("Multiplication : " + ", ".join(methodes).lower())

        tailles = prod.get("sizes") or {}
        formes = {f["id"]: f for f in prod.get("shapes") or [] if isinstance(f, dict) and f.get("id")}
        pg = {r["id"]: r for r in prod.get("rootstocks") or [] if isinstance(r, dict) and r.get("id")}
        conts = {c["id"]: c for c in prod.get("packagings") or [] if isinstance(c, dict) and c.get("id")}
        promo = prod.get("promotion") or {}
        remise = (promo.get("discount") or 0) if promo.get("enabled") else 0

        stock = {}
        for t in prod.get("trees") or []:
            if not isinstance(t, dict) or t.get("saleStatus") != "onSale":
                continue
            cle = (t.get("size"), t.get("shapeId"), t.get("rootstockId"), t.get("packagingId"))
            stock[cle] = stock.get(cle, 0) + 1

        lignes, ecarts = [], []
        for (taille, fid, rid, cid), n in stock.items():
            tdef = tailles.get(taille) or {}
            f, r, c = formes.get(fid) or {}, pg.get(rid) or {}, conts.get(cid) or {}
            notes = list(notes_page)
            if not tdef or not tdef.get("salable", True):
                ecarts.append(f"taille « {taille} » sans prix")
                continue
            centimes = (tdef.get("price") or 0) + (f.get("price") or 0) + (r.get("price") or 0) \
                + (c.get("price") or 0) - remise
            if remise:
                notes.append(f"Promotion -{prix_fr(remise / 100)} € incluse")
            desc = (tdef.get("description") or "").strip()
            notes.append(f"Taille {taille}" + (f" ({desc})" if desc else ""))
            if r.get("name"):
                notes.append("Porte-greffe " + " ".join(r["name"].split()))
            notes.append(f"{n} plant{'s' if n > 1 else ''} en vente")
            cont = contenant(c.get("name") or "") or (c.get("name") or "")
            forme_nom = (f.get("name") or "").strip()
            haut = hauteur_taille(desc)
            if haut and forme_nom:
                notes.append(f"Forme : {forme_nom}")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(centimes / 100),
                      "EUR", cont, "En stock", "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin,
                      haut or forme_nom)
            o.tri = taille_contenant(cont) * 1000 + centimes / 100
            lignes.append(o)

        if ecarts:
            notes_page.append("Ignoré : " + ", ".join(sorted(set(ecarts))))
        if not lignes:
            if str(ld.get("offers", {}).get("availability", "")).endswith("InStock"):
                notes_page.append("JSON-LD « en stock » mais aucun arbre en vente lu : site à réétudier")
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Épuisé (aucun arbre en vente)"]), nom_latin, "")], []
        garde, coupe = repartis(lignes, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
