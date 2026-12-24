"""Adaptateur Ripaud Pépinières (https://www.ripaudpepinieres.com, PrestaShop, pépinière à Cheffois, Vendée).

Méthode : la recherche du site (?search_query=) est interdite par robots.txt ; le catalogue vient du sitemap
public (/1_fr_0_sitemap.xml, environ 1 700 fiches : adresse + titre de l'image, ex. « PITTOSPORUM tobira Nana »),
mis en cache 7 jours dans cache/. L'adresse cite presque toujours le nom latin (« 1699-malus-communis-cox-orange »).
Une fiche est candidate si son titre ou son adresse contient un nom latin de la BDD (ou le genre et une variété
de l'onglet Fiches).
Chaque fiche candidate est ouverte une seule fois : le nom vient du titre <h1> (« PITTOSPORUM tobira 'Nanum' »,
« Amandier 'Angélique' (Prunus amygdalus) », parfois le seul nom commun « Pommier Cox orange » : l'adresse sert
alors à valider le nom latin). Toutes les déclinaisons sont sur la page, dans les cartes du groupe « Taille »
(<li class="input-container …"> : libellé « Pot de 7/10L Hauteur plante à la livraison 150/175cm »,
« Racines nues Tige 8/10 », « Motte grillagée Cépée … » ; prix dans « price_variant » ; classe « no_stock » et
« Indisponible » quand le format est épuisé).
Prix : ceux des cartes, toutes taxes comprises. Le prix principal (data-product, JSON-LD) est hors taxe pour un
visiteur non connecté hors de France (« tax-display-disabled », TVA à 10 %) : il n'est pas utilisé.
Prix barré : « regular-price » de la déclinaison choisie, si le site en affiche un.

Frais de port (page Livraison, 13/12/2026) : Geodis sur rendez-vous, 14,90 € sous 49 €, 9,90 € de 49 à 195 €,
offert au-delà (hors plantes « hors gabarit » : supplément de 29 à 300 €). Voir data/frais_port.csv.
"""
import html
import json
import logging
import os
import re
import time

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, lot, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Ripaud Pépinières"
PREFIXE = "RIP"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.ripaudpepinieres.com"
SITEMAP = BASE + "/1_fr_0_sitemap.xml"
CACHE = os.path.join("cache", "ripaud_sitemap.json")
CACHE_JOURS = 7
CARTE = re.compile(r'<li class="([^"]*input-container[^"]*)">\s*<label aria-label="([^"]*)">(.*?)</label>', re.S)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(html.unescape(re.sub(r"<[^>]+>", " ", x or "")))).replace("\xa0", " ").strip()


def _nombre(x):
    m = re.search(r"\d[\d\s.]*(?:,\d+)?", (x or "").replace("\xa0", " "))
    if not m:
        return None
    try:
        return float(m.group(0).replace(" ", "").replace(".", "").replace(",", "."))
    except ValueError:
        return None


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("ripaud", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None
        self.fiches = {}

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        if os.path.exists(CACHE) and time.time() - os.path.getmtime(CACHE) < CACHE_JOURS * 86400:
            with open(CACHE, encoding="utf-8") as fh:
                self.catalogue = json.load(fh)
            return self.catalogue
        t = self.http.get(SITEMAP).text
        self.catalogue = []
        for bloc in re.findall(r"<url>(.*?)</url>", t, re.S):
            loc = re.search(r"<loc>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</loc>", bloc, re.S)
            if not loc or not re.search(r"/\d+-[^/]+\.html$", loc.group(1).strip()):
                continue
            titre = re.search(r"<image:title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</image:title>", bloc, re.S)
            self.catalogue.append({"url": loc.group(1).strip(), "titre": _texte(titre.group(1)) if titre else ""})
        log.info("Ripaud : %d fiches dans le sitemap", len(self.catalogue))
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, "w", encoding="utf-8") as fh:
            json.dump(self.catalogue, fh, ensure_ascii=False)
        return self.catalogue

    def candidats(self, plante):
        res = [p for p in self._catalogue() if M.est_candidat(plante, p["titre"], p["url"])]
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    @staticmethod
    def _lire(t):
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        i = t.find('class="product-variants')
        zone = re.sub(r"<!--.*?-->", "", t[i:], flags=re.S) if i >= 0 else ""
        decls = []
        for classes, libelle, corps in CARTE.findall(zone):
            prix = re.search(r'class="price_variant">(.*?)</div>', corps, re.S)
            decls.append({"libelle": _texte(libelle), "prix": _nombre(_texte(prix.group(1))) if prix else None,
                          "dispo": "no_stock" not in classes.split() and "label-success" in corps,
                          "choisie": "selected" in classes.split()})
        barre = re.search(r'class="regular-price"[^>]*>(.*?)</span>', t, re.S)
        if barre:
            for d in decls:
                if d["choisie"]:
                    d["barre"] = _nombre(_texte(barre.group(1)))
        if not decls:  # fiche sans déclinaison : disponibilité et prix de la fiche (prix TTC non garanti)
            dispo = re.search(r'id="product-availability"[^>]*>\s*<span class="label-(\w+)"', t)
            prix = re.search(r"current-price-value' content=\"([^\"]+)\"", t)
            if prix:
                decls.append({"libelle": "", "prix": float(prix.group(1)), "sans_decl": True,
                              "dispo": bool(dispo and dispo.group(1) == "success"), "choisie": True})
        # Produit retiré : l'adresse renvoie vers sa catégorie (« Arbres fruitiers »), sans données produit
        retiree = '<body id="product"' not in t
        return {"nom": _texte(h1.group(1)) if h1 else "", "decls": decls, "retiree": retiree}

    def _fiche(self, url):
        if url not in self.fiches:
            self.fiches[url] = self._lire(self.http.get(url.split("?")[0].split("#")[0]).text)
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
                    anomalies.append((url, "Fiche retirée du site (404, encore dans le sitemap)"))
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

    def _variete(self, plante, titre, slug):
        """(variété, connue_dans_Fiches) ; variété vide = espèce type."""
        titre = re.sub(r"(?i)(^|\s)[x×](?=\s)", " ", titre)
        # Titre réduit au nom latin (« PITTOSPORUM tobira ») : espèce type (variete_du_titre retomberait sur
        # le nom commun « Pittosporum » et donnerait la variété « tobira »)
        for n in M.noms_latins(plante):
            if M._apres(titre, re.sub(r"(^|\s)[x×](?=\s)", " ", n)) == "":
                return "", True
        v, connue = M.variete_du_titre(plante, titre)
        if v or M.latin_sur_fiche(plante, [titre]):
            return re.sub(r"[®™]", "", v).strip(" '\"‘’()"), connue or not v
        # Titre sans nom latin ni nom commun reconnu : la variété vient de l'adresse (« malus-communis-cox-orange »)
        return M.variete_du_titre(plante, slug)

    def _analyser(self, plante, url, fiche, aujourdhui):
        if fiche.get("retiree"):
            return [], [(url, "Fiche retirée du site (renvoie vers une catégorie, encore dans le sitemap)")]
        titre = fiche["nom"] or url
        slug = re.sub(r"^\d+-", "", url.rsplit("/", 1)[-1][:-5]).replace("-", " ")
        notes_page = []
        if M.latin_sur_fiche(plante, [titre], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [titre])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        elif M.latin_sur_fiche(plante, [slug], url=url, titre=titre):
            notes_page.append(f"Nom latin absent du titre (« {titre} ») ; lu dans l'adresse de la fiche")
        else:
            approche = M.latin_approche(plante, [titre, slug])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.norm(titre).split()[:1] == [M.norm(plante.genre)] and M.variete_fiches(plante, titre):
                notes_page.append(f"Espèce absente de la fiche (« {titre} ») ; rapproché par la variété de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin « {titre} » différent de {plante.nom_latin}")]
        autre = M.autre_espece(plante, f"{titre} {slug}")
        if autre:
            return [], [(url, f"Autre espèce (« {titre} ») : {plante.genre} {autre}")]
        if M.est_melange(titre):
            return [], [(url, f"Collection ou mélange (« {titre} ») : aucun prix relevé")]
        variete, connue = self._variete(plante, titre, slug)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for d in fiche["decls"]:
            if not d["prix"]:
                continue
            notes = list(notes_page)
            lib = d["libelle"]
            cont = contenant(lib)
            nb = lot(lib)
            if nb:
                notes.append(f"lot de {nb}")
            if d.get("sans_decl"):
                notes.append("Fiche sans format : prix de la fiche (peut être hors taxe)")
            elif not cont:
                notes.append(f"Format non reconnu : « {lib} »")
            if d.get("barre") and d["barre"] > d["prix"] + 0.005:
                notes.append(f"Promotion (prix barré {prix_fr(d['barre'])} €)")
            # Hauteur livrée ou force de la tige (« Tige 8/10 », « Scion 10/12 », « Tige palissé 8/10 » : circonférence en cm),
            # diamètre de la boule (« 1/2 tige Boule 60/70cm »), et forme
            tige = re.search(r"(?i)\b(1/2 tige|tige|baliveau|scion)(?:\s+paliss[ée]e?)?\s+(\d+/\d+)\b(?!\s*cm)", lib)
            boule = re.search(r"(?i)\bboule\s+(\d+/\d+)\s*cm\b", lib)
            h = ", ".join(x for x in [forme(re.sub(r"(?i)\b1/2 tige", "demi-tige", lib)),
                                      "Palmette" if re.search(r"(?i)\bpalmette\b", lib) else None, hauteur(lib),
                                      f"circonférence {tige.group(2).replace('/', '-')} cm" if tige else None,
                                      f"diamètre {boule.group(1).replace('/', '-')} cm" if boule else None] if x)
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(d["prix"]),
                      "EUR", cont or "", "En stock" if d["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, h)
            o.tri = taille_contenant(cont) * 1000 + float(d["prix"] or 0)
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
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
