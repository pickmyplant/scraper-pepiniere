"""Adaptateur Fou de Bassin (https://www.foudebassin.com, Shopify, expédie depuis la Belgique).

Méthode : l'index vient de /collections/<collection>/products.json (collections de plantes aquatiques seulement,
le reste du catalogue est du matériel de bassin), autorisé par robots.txt, mis en cache 7 jours dans cache/.
Il donne titre, description, formats (variantes), prix, prix barré et disponibilité ; aucune page n'est ouverte.
Le nom latin est dans le titre (« Iris Pseudoacorus - Iris de marais jaune - Plante de berge - Par 3 pièces »).
Formats (12/12/2026) :
- plantes en godet de 3,5 cm ou en racines nues, vendues seulement par lots (3, 6, 10, 16, 20 ; « 5+1 gratuit ») :
  chaque lot est une ligne « lot de N » (core/lots.py ramène au prix d'un plant) ;
- kits Moerings « En kit tout-en-un - Pot de 18CM » (plante en panier avec terre et gravier) : une ligne, Pot 18 cm.
Exclus : packs de plusieurs plantes, paniers, îles flottantes, engrais ; kits sans espèce (« Typha - En kit »,
« Kit Nénuphar Rose ») : rapportés en anomalie, pas rapprochés.
Expédition (politique d'expédition lue le 12/12/2026) : port calculé au panier selon le poids et le pays, offert dès
149 € en France et en Belgique ; « Les plantes sont expédiées en kit ou emballées à sec. Les autres plantes sont en
attente jusqu'à fin février 2027 » : noté sur les lignes en godet ou racines nues.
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
from core.formatting import Offre, prix_fr, repartis, taille_contenant
from core.http import ClientPoli

log = logging.getLogger("scraper")

NOM = "Fou de Bassin"
PREFIXE = "FDB"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.foudebassin.com"
COLLECTION = BASE + "/collections/{c}/products.json?limit=250&page={n}"
COLLECTIONS = ["plantes-aquatiques", "plantes-de-berge", "plantes-de-marais", "plantes-flottantes",
               "plantes-immergees", "plantes-oxygenantes", "nenuphars", "plantes-aquatiques-indigenes",
               "plantes-pour-lagunages-et-phyto-epurations", "plantes-filtrantes-ideales-pour-lagunage"]
DUREE_CACHE_JOURS = 7
TYPES_GARDES = {"plantes aquatiques", "plantes"}
EXCLUS_TITRE = re.compile(r"\bpack\b|\btrio\b|panier de plantation|[iî]le\b|[iî]lot|tapis|engrais|booster|"
                          r"stimulant|plantes purifiantes", re.I)
PLUSIEURS_GENRES = re.compile(r"\b[A-Z][a-z]+-[A-Z][a-z]+-[A-Z][a-z]+\b")  # « Pontederia-Acorus-Iris »
KIT = re.compile(r"en kit|kit\b", re.I)
LOT = re.compile(r"^(\d+)\s+(godets?|racines? nues?)\b(?:\s+de\s+([\d.,]+)\s*cm)?(?:\s*\((\d+)\s*\+\s*(\d+)\s*gratuits?)?",
                 re.I)
POT_TITRE = re.compile(r"pot de (\d+)\s*cm", re.I)
NOTE_ATTENTE = "plantes en godet ou racines nues expédiées à partir de fin février 2027 (politique d'expédition)"
NOTE_PORT = "port selon le poids au panier, offert dès 149 € (France, Belgique)"


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _format(titre_variante, titre_produit, texte=""):
    """(contenant, nombre de plants, note) d'une variante ; à défaut, le format écrit dans la description
    (« expédiées en petit godet ( Ø3.5CM) », « uniquement expédié en racine nue (rhyzome) »)."""
    m = LOT.search(titre_variante or "")
    if m:
        nb = int(m.group(1))
        cont = (f"Godet {m.group(3).replace('.', ',')} cm" if m.group(3) else "Godet") \
            if m.group(2).lower().startswith("godet") else "Racines nues"
        note = f"dont {m.group(5)} offert(s)" if m.group(5) else ""
        return cont, nb, note
    if KIT.search(titre_produit):
        p = POT_TITRE.search(titre_produit)
        return (f"Pot {p.group(1)} cm" if p else "Panier"), None, "kit prêt à planter (panier, terre et gravier)"
    m = re.search(r"exp[ée]di[ée]e?s? en (?:petit )?godet\s*\(?\s*Ø?\s*([\d.,]+)\s*cm", texte or "", re.I)
    if m:
        return f"Godet {m.group(1).replace('.', ',')} cm", None, ""
    if re.search(r"exp[ée]di[ée]e?s? en racines? nues?", texte or "", re.I):
        return "Racines nues", None, ""
    return "", None, ""


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("foudebassin", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.produits = None

    # ---------- index du catalogue (collections de plantes) ----------
    def _index(self):
        if self.produits is not None:
            return self.produits
        os.makedirs(config.DOSSIER_CACHE, exist_ok=True)
        limite = dt.date.today() - dt.timedelta(days=DUREE_CACHE_JOURS)
        for f in sorted(glob.glob(os.path.join(config.DOSSIER_CACHE, "index_fdb_*.json")), reverse=True):
            if dt.date.fromisoformat(os.path.basename(f)[10:20]) >= limite:
                with open(f, encoding="utf-8") as fh:
                    self.produits = json.load(fh)
                log.info("Index lu depuis le cache %s (%d produits)", f, len(self.produits))
                return self.produits
        produits, vus = [], set()
        for c in COLLECTIONS:
            for n in range(1, 20):
                lot = self.http.get(COLLECTION.format(c=c, n=n)).json().get("products") or []
                for p in lot:
                    if p["handle"] in vus:
                        continue
                    vus.add(p["handle"])
                    produits.append({
                        "handle": p["handle"], "titre": _texte(p.get("title")), "type": p.get("product_type") or "",
                        "texte": _texte(p.get("body_html")),
                        "variantes": [{"titre": v.get("title") or "", "prix": v.get("price"),
                                       "barre": v.get("compare_at_price"), "dispo": bool(v.get("available"))}
                                      for v in p.get("variants") or []],
                    })
                if len(lot) < 250:
                    break
        f = os.path.join(config.DOSSIER_CACHE, f"index_fdb_{dt.date.today().isoformat()}.json")
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(produits, fh, ensure_ascii=False)
        log.info("Index du catalogue : %d produits (%s)", len(produits), f)
        self.produits = produits
        return produits

    def candidats(self, plante):
        res = []
        for p in self._index():
            if p["type"].lower() not in TYPES_GARDES or EXCLUS_TITRE.search(p["titre"]) \
                    or PLUSIEURS_GENRES.search(p["titre"]):
                continue
            tn = M.norm(f"{p['titre']} {p['handle'].replace('-', ' ')}")
            if M.contient(tn, plante.genre) or any(M.contient(tn, n) for n in M.noms_latins(plante)) \
                    or M.latin_approche(plante, [tn]):
                res.append(p)
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- relevé ----------
    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for p in self.candidats(plante):
            url = f"{BASE}/products/{p['handle']}"
            o, a = self._analyser(plante, url, p, aujourdhui)
            offres += o
            anomalies += a
        if not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, latin_titre):
        """Variété : celle de l'onglet Fiches citée dans le titre, sinon le cultivar entre guillemets
        (« Glyceria Maxima 'Variegata' »), sinon ce qui suit le nom latin (« Iris Laevigata Rose Queen »)."""
        v = M.variete_fiches(plante, latin_titre)
        if v:
            return v, True
        c = M.cultivar_cite(latin_titre)
        if c:
            return c, False
        for n in M.noms_latins(plante):
            r = M._apres(latin_titre, n)
            if r is not None:
                r = re.sub(r"\(.*?\)", "", r).strip(" '\"‘’()")
                return r, not r
        return "", True

    def _analyser(self, plante, url, p, aujourdhui):
        titre = p["titre"]
        # Le nom latin est le premier segment du titre ; les suivants sont le nom commun et la catégorie
        latin_titre = re.split(r"\s[-–]\s", titre)[0].strip()
        entete = f"{latin_titre} {p['handle'].replace('-', ' ')}"
        notes_page = []
        if M.latin_sur_fiche(plante, [entete], url=url, titre=titre):
            equiv = M.equivalence_utilisee(plante, [entete])
            if equiv:
                notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        else:
            approche = M.latin_approche(plante, [latin_titre])
            if approche:
                notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
            elif M.contient(M.norm(latin_titre), plante.genre) and M.variete_fiches(plante, latin_titre):
                notes_page.append("Espèce absente de la fiche ; rapproché par la variété de l'onglet Fiches")
            elif M.autre_espece(plante, latin_titre):
                return [], []  # autre espèce du même genre (dans la BDD) : écartée sans anomalie
            else:
                return [], [(url, f"Fiche « {titre} » : {plante.nom_latin} absent du titre (genre seul ou espèce hors BDD)")]
        variete, connue = self._variete(plante, latin_titre)
        if variete and not connue:
            notes_page.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin

        lignes = []
        for v in p["variantes"]:
            brut = "" if v["titre"] == "Default Title" else v["titre"]
            cont, nb, note_f = _format(brut, titre, p["texte"])
            notes = list(notes_page)
            if nb and nb > 1:
                notes.append(f"lot de {nb}")
            if note_f:
                notes.append(note_f)
            if not cont:
                notes.append(f"Format non reconnu (« {brut or titre} »)")
            try:
                if v["barre"] and float(v["barre"]) > float(v["prix"]):
                    notes.append(f"Promotion (prix barré {prix_fr(v['barre'])} €)")
            except (TypeError, ValueError):
                pass
            if cont.startswith("Godet") or cont == "Racines nues":
                notes.append(NOTE_ATTENTE)
            notes.append(NOTE_PORT)
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(v["prix"]), "EUR",
                      cont, "En stock" if v["dispo"] else "Rupture", "", aujourdhui, "", "À vérifier",
                      " ; ".join(notes), nom_latin, "")
            o.tri = taille_contenant(cont) * 1000 + (nb or 1) * 10 + float(v["prix"] or 0) / 1000
            lignes.append(o)
        if not lignes:
            return [], [(url, "Aucun format sur la fiche")]
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            o = lignes[0]
            return [Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, "", "EUR", o.contenant,
                          "Rupture", "", aujourdhui, "", "À vérifier",
                          " ; ".join(notes_page + ["Aucun format en stock"]), nom_latin, "")], []
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, []
