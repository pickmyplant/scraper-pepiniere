"""Adaptateur Pépinière Arom'antique (https://www.plantearomatique.com, PrestaShop, producteur bio de plantes
aromatiques, médicinales et potagères vivaces, Charente-Maritime).

Méthode : pas de sitemap public et la recherche (search_query) est interdite par robots.txt.
L'index vient de la catégorie « Nos plantes » (/42-nos-plantes, tout le catalogue de plantes, pages ?page=N
autorisées), mis en cache 7 jours dans cache/. La liste ne donne que le titre français (« Lavande officinale Bio »).
Le nom latin est la référence du produit (« Lavandula angustifolia », « Monarda 'Jacob Cline' ») : il n'est
que sur la fiche, d'où un cache permanent cache/refs_paa.json (id produit -> référence) ; seules les fiches
encore inconnues sont ouvertes (toutes au premier passage, environ 35 min).
Candidats : référence latine ou nom commun dans le titre ; la fiche ouverte valide le nom latin.
Prix et disponibilité viennent des données produit (data-product). Une fiche = un format (« godet 9 cm »,
liste « Conditionnement ») ; s'il y en a plusieurs, chaque déclinaison est lue par ?group[N]=<valeur>.
Le stock affiché est un plafond : seul « en stock » / « rupture » est retenu.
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

NOM = "Pépinière Arom'antique"
PREFIXE = "PAA"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.plantearomatique.com"
CATALOGUE = BASE + "/42-nos-plantes"
DUREE_CACHE_JOURS = 7
CACHE_REFS = "refs_paa.json"
# Fiches sans plante seule (lots, collections, cartes cadeaux, livres…), reconnues à leur titre
# Référence « Genre espèce… » (hybride « Genre x espèce » compris) ; « Genre 'Cultivar' » et « Genre sp » n'en sont pas
ESPECE = re.compile(r"^\s*[A-Z][a-z-]+\s+(?:[x×]\s+)?(?!sp\b|spp\b)[a-z][a-z-]+")
EXCLUS = re.compile(r"\b(lot|collection|carte cadeau|livre|graines?|sachet|coffret|kit)\b", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _donnees(t):
    d = re.search(r'id="product-details"[^>]*data-product="([^"]*)"', t) or re.search(r'data-product="([^"]*)"', t)
    try:
        return json.loads(html.unescape(d.group(1))) if d else {}
    except ValueError:
        return {}


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("plantearomatique", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None
        self.pages = {}

    # ---------- index du catalogue ----------
    def _liste(self):
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_paa_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(produits))
                return produits
        produits, page, total = {}, 1, None
        while page <= 60:
            t = self.http.get(CATALOGUE + (f"?page={page}" if page > 1 else "")).text
            nouveaux = 0
            for bloc in re.split(r"js-product-miniature", t)[1:]:
                m = re.search(r'product-title"[^>]*>\s*<a[^>]*href="([^"#]+)[^"]*"[^>]*>(.*?)</a>', bloc, re.S)
                ident = re.search(r'data-id-product="(\d+)"', bloc) or (m and re.search(r"/(\d+)-", m.group(1)))
                if not m or not ident or ident.group(1) in produits:
                    continue
                produits[ident.group(1)] = {"id": ident.group(1), "url": m.group(1), "titre": _texte(m.group(2))}
                nouveaux += 1
            n = re.search(r"Il y a (\d+) produits?", t) or re.search(r"(\d+) produits?", t)
            total = int(n.group(1)) if n else total
            if not nouveaux or not re.search(rf"[?&]page={page + 1}\b", t):
                break
            page += 1
        produits = list(produits.values())
        if total and len(produits) < total * 0.95:
            log.warning("Index incomplet : %d produits sur %d annoncés", len(produits), total)
        f = os.path.join(config.DOSSIER_CACHE, f"index_paa_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        return produits

    def _index(self):
        """Liste du catalogue + référence latine de chaque produit (cache permanent, complété au besoin)."""
        if self.produits is not None:
            return self.produits
        produits = self._liste()
        chemin = os.path.join(config.DOSSIER_CACHE, CACHE_REFS)
        refs = {}
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8") as fh:
                refs = json.load(fh)
        manque = [p for p in produits if p["id"] not in refs and not EXCLUS.search(p["titre"])]
        if manque:
            log.info("Référence latine à lire sur %d fiches (une fois pour toutes)", len(manque))
        for i, p in enumerate(manque, 1):
            try:
                refs[p["id"]] = self._page(p["url"])["data"].get("reference") or ""
            except InterditParRobots:
                refs[p["id"]] = ""
            except Exception as e:
                if e.__class__.__name__ == "Bloque":
                    raise
                log.warning("Fiche %s illisible (%s)", p["url"], e.__class__.__name__)
                continue
            if i % 25 == 0 or i == len(manque):
                with open(chemin, "w", encoding="utf-8") as fh:
                    json.dump(refs, fh, ensure_ascii=False)
        for p in produits:
            p["reference"] = refs.get(p["id"], "")
        self.produits = produits
        return produits

    def candidats(self, plante):
        noms_communs = [n for n in [plante.nom_commun] + plante.autres_noms if n]
        res = []
        for p in self._index():
            if EXCLUS.search(p["titre"]):
                continue
            brut = p.get("reference", "")
            ref = M.norm(brut)
            if (any(M.contient(ref, n) for n in M.noms_latins(plante))
                    or M.latin_approche(plante, [brut])
                    or (not plante.espece and M.contient(ref, plante.genre))):
                res.append(p)
            # Nom commun seul : seulement si la référence ne nomme pas déjà une autre espèce
            # (« Sauge blanche » = Salvia apiana n'est pas ouverte pour la sauge officinale)
            elif not ESPECE.match(brut) and any(M.contient(M.norm(p["titre"]), n) for n in noms_communs):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _page(self, url):
        if url not in self.pages:
            t = self.http.get(url).text
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            decl = []
            for g, opts in re.findall(r'<select[^>]*name="group\[(\d+)\]"[^>]*>(.*?)</select>', t, re.S):
                decl += [(g, v, _texte(n)) for v, n in re.findall(r'<option value="(\d+)"[^>]*>(.*?)</option>', opts, re.S)]
            for g, v, n in re.findall(r'<input[^>]*name="group\[(\d+)\]"[^>]*value="(\d+)"[^>]*>\s*<span[^>]*>(.*?)</span>', t, re.S):
                decl.append((g, v, _texte(n)))
            self.pages[url] = {"nom": _texte(h1.group(1)) if h1 else "", "data": _donnees(t), "decl": decl}
        return self.pages[url]

    def _declinaison(self, url, groupe, valeur):
        """Données produit d'une déclinaison (?group[N]=valeur)."""
        cle = f"{url}?group[{groupe}]={valeur}"
        if cle not in self.pages:
            self.pages[cle] = _donnees(self.http.get(cle).text)
        return self.pages[cle]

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
            o, a = self._analyser(plante, p, page, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        else:
            offres = sorted((o for o in offres if o.prix), key=lambda o: o.tri) + [o for o in offres if not o.prix]
        return offres, anomalies

    def _variete(self, plante, titre, reference):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type.
        Le cultivar est entre apostrophes dans la référence (« Salvia lavandulifolia 'Roquefure' »)."""
        cultivar = M.cultivar_cite(reference) if reference else ""
        v = M.variete_fiches(plante, f"{titre} '{cultivar}'" if cultivar else titre)
        if v:
            return v, True
        if cultivar:
            return cultivar, False
        m = M._CITE.search(titre)
        if m:
            return m.group(1).strip(), False
        return "", True

    def _analyser(self, plante, p, page, aujourdhui):
        url = p["url"]
        d = page["data"]
        titre = page["nom"] or p["titre"] or url
        reference = (d.get("reference") or p.get("reference") or "").strip()
        notes = []
        textes = [reference, titre]
        if M.latin_sur_fiche(plante, textes):
            equiv = M.equivalence_utilisee(plante, textes)
            if equiv:
                notes.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, textes)
            if not approche:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {titre} » "
                                  f"(référence « {reference} ») : aucun prix relevé")]
            notes.append(f"Nom latin écrit « {approche} » sur la fiche")
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        if not d:
            return [], [(url, f"Données produit absentes (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, reference)
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        var_col = variete or "Espèce type"

        commun = dict(plante=plante, url=url, var_col=var_col, nom_latin=nom_latin,
                      h=hauteur(titre) or "", aujourdhui=aujourdhui)
        if len(page["decl"]) <= 1:
            cond = page["decl"][0][2] if page["decl"] else ""
            if not cond:
                cond = " ".join(a.get("name", "") for a in (d.get("attributes") or {}).values())
            return [self._offre(d, cond, list(notes), **commun)], []
        offres, anomalies = [], []
        for groupe, valeur, nom in page["decl"]:
            try:
                dd = self._declinaison(url, groupe, valeur)
            except InterditParRobots:
                anomalies.append((url, f"Déclinaison « {nom} » interdite par robots.txt, non lue"))
                continue
            if not dd:
                anomalies.append((url, f"Déclinaison « {nom} » : données produit absentes"))
                continue
            offres.append(self._offre(dd, nom, list(notes), **commun))
        return offres, anomalies

    def _offre(self, d, cond, notes, plante, url, var_col, nom_latin, h, aujourdhui):
        cont = contenant(cond)
        if cond and not cont:
            notes.append(f"Conditionnement : {cond}")
        prix = d.get("price_amount")
        dispo = d.get("availability") in ("available", "in_stock", "last_remaining_items") and prix \
            and str(d.get("available_for_order", "1")) == "1"
        if not dispo:
            msg = d.get("availability_message") or "Rupture de stock"
            return Offre(plante.id, plante.nom_commun, var_col, NOM, url, "", "EUR", cont, "Rupture", "", aujourdhui,
                         "", "À vérifier", " ; ".join(notes + [f"Non disponible à la vente (« {msg} »)"]), nom_latin, h)
        barre = d.get("price_without_reduction")
        if d.get("has_discount") and barre and float(barre) > float(prix) + 0.005:
            notes.append(f"Promotion (prix barré {prix_fr(barre)} €)")
        o = Offre(plante.id, plante.nom_commun, var_col, NOM, url, prix_fr(prix), "EUR", cont, "En stock", "",
                  aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin, h)
        o.tri = float(prix)
        return o
