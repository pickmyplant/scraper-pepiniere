"""Adaptateur La Pépinière des Fruitiers (https://www.pepinieredesfruitiers.com, boutique Wix, arbres et petits fruits).

Étude du 12/12/2026 : robots.txt autorise tout ; catalogue = store-products-sitemap.xml (environ 560 fiches
/product-page/<nom-variete>). Les fiches n'ont pas de nom latin : titre « Abricotier - Pisana » (nom commun - variété).
Rapprochement : nom commun ou autre nom de la BDD dans l'adresse de la fiche (une seule note « rapproché par le
nom commun »), sauf qualificatif d'une autre espèce (« Néflier du Japon », « Figuier de Barbarie »…).
Chaque fiche candidate est ouverte : l'objet produit Wix intégré à la page (JSON « product ») donne le nom,
les options (« Taille », « Porte-Greffe »…) et une déclinaison par combinaison (productItems : prix, stock).
Une ligne par déclinaison en stock ; le porte-greffe va en note. Fiches « copie-de-… » (brouillons) écartées.
"""
import html
import json
import logging
import re
import urllib.parse

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "La Pépinière des Fruitiers"
PREFIXE = "PFR"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.pepinieredesfruitiers.com"
SITEMAP = BASE + "/store-products-sitemap.xml"
# Nom commun suivi d'un qualificatif d'une autre espèce (« Néflier du Japon » = Eriobotrya japonica)
AUTRE_ESPECE = re.compile(r"^(?:du japon|de chine|de virginie|du canada|de barbarie|à fleurs|d'ornement|"
                          r"sauvage|du bresil|du brésil|de l'himalaya|des indes)\b", re.I)
LOT = re.compile(r"^(?:lot|pack|collection)\b|\blot de\b", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _format(txt):
    """Contenant, hauteur et forme depuis le libellé d'une option (« Scion greffé 1 an racines nues 60cm-100cm »)."""
    cont = contenant(txt)
    m = re.search(r"(?i)\bpot\s*(?:de\s*)?([\d.,]+)\s*(?:l|litres?)\b", txt)
    if m and not cont.startswith("Pot "):
        cont = f"Pot {m.group(1).replace('.', ',')} L"
    if not cont and re.search(r"(?i)racines?[- ]nues?", txt):
        cont = "Racines nues"
    h = hauteur(txt)
    if not h:
        m = re.search(r"(?i)(?<!tronc )\b(\d+)\s*(?:cm)?\s*[-/à]\s*(\d+)\s*cm\b", txt)
        h = f"{m.group(1)}-{m.group(2)} cm" if m else ""
    return cont, h, forme(txt) or ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieredesfruitiers", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is None:
            t = self.http.get(SITEMAP).text
            self.catalogue = []
            for url in re.findall(r"<loc>([^<]+)</loc>", t):
                url = html.unescape(url.strip())
                slug = urllib.parse.unquote(url.rsplit("/", 1)[-1])
                if "/product-page/" not in url or slug.startswith("copie-de"):
                    continue
                self.catalogue.append({"url": url, "titre": slug.replace("-", " ")})
            log.info("Pépinière des Fruitiers : %d fiches dans le sitemap", len(self.catalogue))
        return self.catalogue

    def candidats(self, plante):
        noms = [n for n in [plante.nom_commun] + plante.autres_noms if n]
        res = []
        for p in self._catalogue():
            tn = M.norm(p["titre"])
            if any(M.contient(tn, n) for n in M.noms_latins(plante) + noms):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _fiche(self, url):
        if url not in self.fiches:
            t = self.http.get(url).text
            i = t.find('"productItems":')
            k = t.rfind('"product":{', 0, i) if i > 0 else -1
            if k < 0:
                raise ValueError("objet produit Wix absent")
            d, _ = json.JSONDecoder().raw_decode(t, k + len('"product":'))
            self.fiches[url] = d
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
                if getattr(getattr(e, "response", None), "status_code", None) == 404:
                    anomalies.append((url, "Fiche retirée du site (404)"))
                    continue
                anomalies.append((url, f"Erreur de lecture : {e.__class__.__name__}"))
                continue
            o, a = self._analyser(plante, url, fiche, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, titre, noms):
        """« Abricotier - Pisana » -> (« Pisana », présente dans Fiches)."""
        v = M.variete_fiches(plante, titre)
        if v:
            return v, True
        reste = None
        if re.search(r"\s[-–]\s", titre):
            tete, reste = re.split(r"\s[-–]\s", titre, maxsplit=1)
        else:
            for n in noms:
                r = M._apres(titre, n)
                if r is not None:
                    reste = r
                    break
        reste = (reste or "").strip(" '\"‘’()®-")
        return reste, not reste

    def _analyser(self, plante, url, d, aujourdhui):
        titre = _texte(d.get("name")) or url
        noms = sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)
        tn, desc = M.norm(titre), M.norm(d.get("description") or "")
        par_latin = any(M.contient(tn, n) or M.contient(desc, n) for n in M.noms_latins(plante))
        if not par_latin and not any(M.contient(tn, n) for n in noms):
            return [], [(url, f"Nom « {titre} » sans le nom commun de {plante.nom_latin} : non relevé")]
        autre = None if par_latin else M.nom_d_une_autre_fiche(plante, titre)
        if autre:
            return [], [(url, f"Autre plante (« {titre} » : nom de la fiche {autre}) : non relevé")]
        if LOT.search(titre) or M.est_melange(titre):
            return [], [(url, f"Lot ou collection (« {titre} ») : aucun prix relevé")]
        for n in noms:
            r = M._apres(titre, n)
            if r is not None and AUTRE_ESPECE.search(r.strip(" -")):
                return [], [(url, f"Autre espèce (« {titre} ») : non relevé")]
        if M.autre_espece(plante, f"{titre} {d.get('description') or ''}"):
            return [], [(url, f"Autre espèce citée sur la fiche « {titre} » : non relevé")]
        notes_page = [] if par_latin else ["Nom latin absent de la fiche ; rapproché par le nom commun"]
        variete, connue = self._variete(plante, titre, noms)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        options = {o.get("title") or "": {s["id"]: s.get("value") or "" for s in o.get("selections") or []}
                   for o in d.get("options") or []}
        items = [it for it in d.get("productItems") or [] if it.get("isVisible", True)]
        if not d.get("isManageProductItems") or not items:
            # Prix unique pour toutes les options (ou pas d'option) : une ligne par valeur d'option
            dispo = bool(d.get("isInStock"))
            sel = list(options.values())
            vals = [v for v in sel[0].values()] if len(sel) == 1 else [""]
            items = [{"price": d.get("discountedPrice") or d.get("price"), "comparePrice": d.get("price"),
                      "libelles": [v] if v else [], "dispo": dispo} for v in vals]
            if len(sel) > 1:
                notes_page.append("Options : " + " ; ".join(f"{k} : {', '.join(v.values())}" for k, v in options.items()))
        else:
            ids = {sid: (k, v) for k, sels in options.items() for sid, v in sels.items()}
            items = [{"price": it.get("price"), "comparePrice": it.get("comparePrice"),
                      "libelles": [ids[s] for s in it.get("optionsSelections") or [] if s in ids],
                      "dispo": (it.get("inventory") or {}).get("status") == "in_stock"} for it in items]

        lignes = []
        for it in items:
            notes = list(notes_page)
            libs = [x if isinstance(x, tuple) else ("", x) for x in it["libelles"]]
            taille = [v for k, v in libs if not re.search(r"(?i)greffe", k)]
            autres = [f"{k} : {v}" for k, v in libs if re.search(r"(?i)greffe", k)]
            txt = " ".join(taille)
            cont, h, f = _format(txt)
            if not cont:
                notes.append(f"Format : « {txt or 'non indiqué'} »")
            elif f and h:
                notes.append(f"Forme : {f}")
            # « Racines nues / 1 à 2 branches » et « / 3 à 5 branches » : la force du plant fait le prix
            m = re.search(r"(?i)\b(\d+)\s*(?:à|-|/)\s*(\d+)\s*branches\b", txt)
            branches = f"{m.group(1)} à {m.group(2)} branches" if m else ""
            m = re.search(r"(?i)tronc\s*(\d+\s*-\s*\d+\s*cm)", txt)
            if m:
                notes.append(f"hauteur du tronc {m.group(1)}")
            m = re.search(r"(?i)(\d+(?:\s*-\s*\d+)?\s*ans?)\b", txt)
            if m:
                notes.append(f"âge {m.group(1)}")
            notes += autres
            try:
                if it["comparePrice"] and float(it["comparePrice"]) > float(it["price"]) + 0.005:
                    notes.append(f"Promotion (prix barré {prix_fr(it['comparePrice'])} €)")
            except (TypeError, ValueError):
                pass
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(it["price"]),
                      "EUR", cont, "En stock" if it["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h or f or "")
            o.precision = branches
            o.tri = taille_contenant(cont) * 1000 + float(it["price"] or 0)
            lignes.append(o)
        # Nombre de branches : écrit seulement quand un autre format de la page a le même libellé et un autre prix ;
        # ailleurs le libellé, donc l'historique des prix, ne change pas
        jumelles = [o for o in lignes if getattr(o, "precision", "") and any(
            (x.contenant, x.hauteur_forme) == (o.contenant, o.hauteur_forme) and x.prix != o.prix for x in lignes)]
        for o in jumelles:
            o.hauteur_forme = ", ".join(x for x in (o.hauteur_forme, o.precision) if x)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", "",
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], []
        garde, _ = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        return garde, []
