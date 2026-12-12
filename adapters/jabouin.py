"""Adaptateur Pépinières Jabouin (https://pepinieresjabouin-varietesanciennes.com, Caromb (84), variétés anciennes).

Étude du 12/12/2026 : WordPress sans WooCommerce (thème maison « ad-pushxp »), robots.txt n'interdit que /wp-admin/.
Commande par panier puis devis envoyé par mail (port sur devis, 10 € de préparation sous 100 €) : pas de paiement en ligne.
Le catalogue tient dans 13 pages de catégorie (/varietes/<catégorie>/, pas de pagination, ~260 variétés) : chaque carte
(<article id="summary-N">) donne le nom de la variété et ses formats dans data-formats
([{"libelle": "Racines nues 1 an", "prix": 25}, …]) ; carte sans formats = « Indisponible ».
Prix null = prix de la grille de la catégorie (tableau en tête de page : conditionnement, âge, quantité, prix),
dégressif par quantité pour les racines nues 1 an (prix à l'unité « Moins de 10 » relevé, paliers en note).
Les fiches /variete/<slug>/ ne sont pas lues (404 pour certaines). Aucun nom latin : l'espèce vient de la catégorie,
corrigée par le titre (griottes = Prunus cerasus, nashi = Pyrus pyrifolia, prunes japonaises = Prunus salicina).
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

NOM = "Pépinières Jabouin"
PREFIXE = "JAB"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://pepinieresjabouin-varietesanciennes.com"
# Catégorie -> (espèce par défaut, mots du titre à retirer pour garder la variété)
CATEGORIES = {
    "plants/plants-de-figuiers": ("Ficus carica", r"figue|figuier"),
    "plants/plants-de-vigne/raisin-apyrene": ("Vitis vinifera", r"raisin"),
    "plants/plants-de-vigne/raisin-blanc": ("Vitis vinifera", r"raisin"),
    "plants/plants-de-vigne/raisin-noir": ("Vitis vinifera", r"raisin"),
    "plants/plants-de-vigne/raisin-de-collection": ("Vitis vinifera", r"raisin"),
    "arbres-fruitiers/abricotiers": ("Prunus armeniaca", r"abricotier|abricot"),
    "arbres-fruitiers/amandiers": ("Prunus amygdalus", r"amandier"),
    "arbres-fruitiers/cerisiers": ("Prunus avium", r"cerise|cerisier"),
    "arbres-fruitiers/pechers": ("Prunus persica", r"p[eèê]che"),
    "arbres-fruitiers/poiriers": ("Pyrus communis", r"poire|poirier"),
    "arbres-fruitiers/pommiers": ("Malus domestica", r"pomme|pommier"),
    "arbres-fruitiers/pruniers": ("Prunus domestica", r"prune|prunier"),
    "arbres-fruitiers/autres-plants": (None, ""),
}
# Titre -> espèce (prioritaire sur la catégorie) et mots à retirer ; « Autres plants » n'est lu que par cette table
PAR_TITRE = [
    (r"\bgriotte|montmorency", "Prunus cerasus", r"griotte"),
    (r"\bnas[c]?hi\b", "Pyrus pyrifolia", r"nas[c]?hi"),
    (r"santa clara|golden japan", "Prunus salicina", r"prune"),
    (r"^pistachier", "Pistacia vera", r"pistachier"),
    (r"^kaki", "Diospyros kaki", r"kaki"),
    (r"^n[ée]flier du japon", "Eriobotrya japonica", r"n[ée]flier du japon"),
    (r"^grenadier", "Punica granatum", r"grenadier"),
    (r"^cognassier", "Cydonia oblonga", r"cognassier"),
    (r"^noyer", "Juglans regia", r"noyer"),
    (r"^noisetier", "Corylus avellana", r"noisetier"),
    (r"^ch[aâ]taign", "Castanea sativa", r"ch[aâ]taigni?er"),
    (r"^myrtille", "Vaccinium corymbosum", r"myrtille"),
    (r"^framboisier", "Rubus idaeus", r"framboisier"),
    (r"^cassissier", "Ribes nigrum", r"cassissier"),
    (r"^groseillier à maquereaux", "Ribes uva-crispa", r"groseillier à maquereaux"),
    (r"^groseillier", "Ribes rubrum", r"groseillier"),
]
# Cépages hybrides ou américains : pas des Vitis vinifera purs
HYBRIDES_VIGNE = re.compile(r"clinton|noah|isabelle|concord|jacquet|herbemont|catawba|catawalba|baco|villard|oberlin|"
                            r"chambourcin|seibel|seyve|castel|rayon d.or|garant|artaban|vidoc|floréal|muscat polonais", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _num(prix):
    m = re.search(r"\d+(?:[.,]\d+)?", prix or "")
    return float(m.group(0).replace(",", ".")) if m else None


def _cle(conditionnement, age):
    """Clé de format commune aux cartes et à la grille : (« racines nues » | « pot » | « pot pergola », âge, petit sujet)."""
    c = M.norm(conditionnement)
    cont = "pot pergola" if "pergola" in c else ("pot" if c.startswith("pot") else "racines nues")
    a = re.search(r"(\d+)\s*ans?", age or conditionnement)
    return cont, int(a.group(1)) if a else None, "petit sujet" in M.norm(f"{conditionnement} {age}")


def _grille(page):
    """Tableau de prix de la catégorie : {clé: [(quantité, prix), …]} dans l'ordre de la page."""
    tb = re.search(r"<table.*?</table>", page, re.S)
    grille = {}
    for tr in re.findall(r"<tr>(.*?)</tr>", tb.group(0), re.S) if tb else []:
        cases = [_texte(c) for c in re.findall(r"<td>(.*?)</td>", tr, re.S)]
        if len(cases) < 4:
            continue
        cond, age, prix = cases[1], cases[2], cases[-1]
        qte = cases[3] if len(cases) >= 5 else ""
        # « 45,00 € 25,00 € » (pommiers, 12/12/2026) : premier montant gardé
        grille.setdefault(_cle(cond, age), []).append((qte, _num(prix)))
    return grille


def _variete(titre, retirer):
    v = re.sub(r"\s*\(autre nom\).*", "", titre, flags=re.I)
    if retirer:
        v = re.sub(rf"^\s*(?:{retirer})s?\b\s*(?:de |du |d['’])?", "", v, flags=re.I)
    v = re.sub(r"^\s*nectarine\s+", "", v, flags=re.I).strip(" -'’")
    if v.isupper() or v.islower():
        v = v.title()
    return v[:1].upper() + v[1:] if v else ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("jabouin", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.catalogue = None

    # ---------- catalogue ----------
    def _catalogue(self):
        if self.catalogue is not None:
            return self.catalogue
        cartes = []
        for cat, (latin_cat, retirer_cat) in CATEGORIES.items():
            url = f"{BASE}/varietes/{cat}/"
            page = self.http.get(url).text
            grille = _grille(page)
            for m in re.finditer(r'<article id="summary-(\d+)"(.*?)</article>', page, re.S):
                a = m.group(2)
                nom = re.search(r'itemprop="name" content="([^"]*)"', a)
                titre = _texte(nom.group(1)) if nom else ""
                latin, retirer = latin_cat, retirer_cat
                for motif, lat, ret in PAR_TITRE:
                    if re.search(motif, titre, re.I):
                        latin, retirer = lat, ret
                        break
                if not titre or not latin:
                    continue
                fo = re.search(r'data-formats="([^"]*)"', a)
                try:
                    formats = json.loads(html.unescape(fo.group(1))) if fo else []
                except ValueError:
                    formats = []
                cartes.append({"id": m.group(1), "titre": titre, "latin": latin, "categorie": cat, "url": url,
                               "variete": _variete(titre, retirer), "formats": formats, "grille": grille,
                               "nectarine": bool(re.match(r"\s*nectarine", titre, re.I))})
        log.info("Pépinières Jabouin : %d variétés dans %d catégories", len(cartes), len(CATEGORIES))
        self.catalogue = cartes
        return cartes

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        latins = {M.norm(n) for n in M.noms_latins(plante)}
        try:
            cartes = [c for c in self._catalogue() if M.norm(c["latin"]) in latins]
        except InterditParRobots:
            return [Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "", aujourdhui, "",
                          "À vérifier", "Interdit par robots.txt", plante.nom_latin, "")], []
        for c in cartes:
            offres += self._analyser(plante, c, aujourdhui)
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _analyser(self, plante, c, aujourdhui):
        titre = c["titre"]
        lien = f"{c['url']}#summary-{c['id']}"
        notes_carte = ["Nom latin absent du site ; espèce déduite de la catégorie",
                       "Commande sur devis (port sur devis, 10 € de préparation sous 100 €)"]
        variete = M.variete_fiches(plante, titre) or ""
        if not variete and c["variete"]:
            variete = c["variete"]
            notes_carte.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        if variete and M.norm(variete) != M.norm(titre):
            notes_carte.append(f"Nom sur le site : « {titre} »")
        if c["nectarine"]:
            notes_carte.append("Nectarine")
        if c["latin"] == "Vitis vinifera" and HYBRIDES_VIGNE.search(titre):
            notes_carte.append("Cépage hybride ou américain (pas un Vitis vinifera pur) : à vérifier")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        if not c["formats"]:
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, lien, "", "EUR", "", "Rupture",
                          "", aujourdhui, "", "À vérifier", " ; ".join(notes_carte + ["Indisponible"]), nom_latin, "")]
        lignes = []
        for f in c["formats"]:
            libelle = f.get("libelle") or ""
            cle = _cle(libelle, libelle)
            notes = list(notes_carte)
            prix = f.get("prix")
            if prix is None:
                paliers = c["grille"].get(cle) or []
                prix = paliers[0][1] if paliers else None
                if len(paliers) > 1:
                    notes.append("Prix dégressif : " + ", ".join(
                        f"{prix_fr(p)} € " + re.sub(r"(?i)^a partir de", "dès", q) for q, p in paliers[1:] if q and p))
                if prix is None:
                    notes.append(f"Prix absent pour « {libelle} »")
            cont = "Racines nues" if cle[0] == "racines nues" else "Pot"
            if cle[0] == "pot pergola":
                notes.append("Pot spécial pergola")
            if cle[1]:
                notes.append(f"Âge : {cle[1]} an{'s' if cle[1] > 1 else ''}")
            hauteur = ""
            if cle[2]:
                h = re.search(r"(\d+)\s*cm", libelle)
                hauteur = f"{h.group(1)} cm" if h else ""
                notes.append("Petit sujet")
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, lien,
                      prix_fr(prix) if prix is not None else "", "EUR", cont, "En stock", "", aujourdhui, "",
                      "À vérifier", " ; ".join(notes), nom_latin, hauteur)
            o.tri = (0 if cont == "Racines nues" else 1000) + (cle[1] or 0) * 10 + (prix or 0) / 1000
            lignes.append(o)
        lignes.sort(key=lambda o: o.tri)
        return lignes[: config.MAX_LIGNES_PAR_PRODUIT] if getattr(config, "MAX_LIGNES_PAR_PRODUIT", 0) else lignes
