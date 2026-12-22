#!/usr/bin/env python3
"""Vérifie auprès des sources officielles les couleurs et noms latins de couleur vendus comme variétés.

Règle du propriétaire (22/12/2026), plante par plante :
  1. nom accepté par la RHS -> vraie variété ; 2. synonyme à la RHS -> rattaché au nom accepté ;
  3. sinon autre source officielle (WCVP, la liste de Kew dont POWO est tiré ; registres saisis à la main) ;
  4. aucune source -> « Espèce type », couleur gardée à part. Un site de vendeur n'est pas une preuve.
« Espèce type » n'est écrit que si les recherches ont vraiment abouti (index RHS complet, WCVP lu), sinon « non vérifié ».

Sources lues :
  - RHS : les plans de site déclarés dans robots.txt (tous les noms, synonymes compris), puis seulement les fiches
    des noms trouvés (« Name Status » : Accepted, Synonym, Unresolved). /api/ est interdit et n'est pas utilisé.
    Une requête toutes les 5 à 8 s, tout est gardé dans cache/rhs/ ; arrêt net sur 403, 405, 429 ou 503.
  - WCVP (Kew, CC BY 3.0) : le fichier public wcvp.zip ; powo.science.kew.org refuse les robots et n'est pas lu.

Usage : python outils/verifier_couleurs.py index                     télécharge les plans de site et WCVP (une fois)
        python outils/verifier_couleurs.py verifier <couples.csv> [--ecrire]   (colonnes ID, Nom vendu, Couleur facultative ;
        BDD : --plantes <csv>)
Les couples déjà dans data/couleurs_varietes.csv ne sont pas revérifiés.
"""
import argparse, collections as C, csv, datetime as dt, glob, html, io, json, os, re, sys, urllib.request, zipfile
from urllib.parse import unquote

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
import config   # noqa: E402
from core import bdd as B, couleurs as K   # noqa: E402
from core.http import ClientPoli   # noqa: E402

RHS = "https://www.rhs.org.uk"
CACHE = os.path.join(RACINE, "cache", "rhs")
WCVP = os.path.join(RACINE, "cache", "wcvp.zip")
URL_WCVP = "https://sftp.kew.org/pub/data-repositories/WCVP/wcvp.zip"
POWO = "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:"
_client = None


def client():
    global _client
    if _client is None:
        config.PAUSES_REFUS_TEMPORAIRE_S = ()   # RHS : un refus (429, 503) arrête tout, sans nouvel essai
        _client = ClientPoli(RHS, 5, 8)
    return _client


def lire(url, fichier):
    """Page de la RHS, lue une seule fois (cache sur disque)."""
    if not os.path.exists(fichier):
        os.makedirs(os.path.dirname(fichier), exist_ok=True)
        texte = client().get(url).text
        with open(fichier + ".tmp", "w", encoding="utf-8") as f:
            f.write(texte)
        os.replace(fichier + ".tmp", fichier)
    with open(fichier, encoding="utf-8") as f:
        return f.read()


def plans_de_site():
    racine = lire(RHS + "/sitemap_index.xml", os.path.join(CACHE, "sitemap_index.xml"))
    urls = [u for u in re.findall(r"<loc>([^<]+)</loc>", racine) if "sitemap-plants-" in u]
    if not urls:
        raise RuntimeError("plan de site de la RHS illisible")
    return [lire(u, os.path.join(CACHE, u.rsplit("/", 1)[-1])) for u in urls]


def norme(nom):
    """« Vinca minor f. alba 'Bowles's White' » -> « vinca minor f alba bowless white » (comme les adresses de la RHS)."""
    return K.norm(re.sub(r"['’‘]", "", nom))


def index_rhs():
    """Genre -> [(nom normalisé, adresse)] pour tous les noms connus de la RHS."""
    ind = C.defaultdict(list)
    for xml in plans_de_site():
        for url, num, slug in re.findall(r"<loc>(https://www\.rhs\.org\.uk/plants/(\d+)/([^/<]+)/details)</loc>", xml):
            n = norme(unquote(slug).replace("-", " "))
            ind[n.split(" ", 1)[0]].append((n, url))
    return ind


# Marques que la RHS ajoute au nom : (v) panaché, (d) double, (Ru), (Vt)… ; « Group », « hort. », « misapplied 1 », « ambig. 2 »
_FIN = r"(?: (?:[a-z]|ru|vt|dvt|ixc|group|agm|hort|misapplied|ambig|\d))*"


def noms_plante(p, wc=None):
    """Noms d'espèce normalisés : nom de la BDD, ses synonymes, puis ceux de Kew (même espèce acceptée)."""
    noms = []
    for n in [p.nom_latin] + p.synonymes_latins + p.equivalences_latin + (wc.synonymes.get(p.id, []) if wc else []):
        n = norme(re.sub(r"\b(var|subsp|f)\. .*", "", n))
        if len(n.split()) >= 2 and "hybrides" not in n and "groupe" not in n and n not in noms:
            noms.append(n)
    if not noms or re.search(r"hybride|groupe", p.espece, re.I):
        noms.append(norme(p.genre))   # fiche d'hybrides : « Rhododendron 'Album' »
    return noms


def candidats(ind, p, vendu, wc=None):
    """Adresses de la RHS pour ce nom sous la plante (nom accepté ou synonymes de la BDD), rang et accord ignorés."""
    rx = K.motif_accord(vendu)
    vus, out = set(), []
    for n in noms_plante(p, wc):
        motif = re.compile(rf"{re.escape(n)} (?:(?:f|var|subsp|forma) )?{rx}{_FIN}")
        for nom, url in ind.get(n.split(" ", 1)[0], []):
            if url not in vus and motif.fullmatch(nom):
                vus.add(url); out.append(url)
    return out


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()


def fiche_rhs(url):
    """(nom, statut, adresse du nom accepté) d'une fiche de la RHS."""
    num = re.search(r"/plants/(\d+)/", url).group(1)
    t = lire(url, os.path.join(CACHE, "fiches", num + ".html"))
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    st = re.search(r"Name Status</dt>\s*<dd[^>]*>(.*?)</dd>", t, re.S)
    ld = re.search(r'"@type":"WebPage","@id":"([^"]+)"', t)
    if not h1 or not st:
        raise RuntimeError("fiche RHS illisible : " + url)
    return _texte(h1.group(1)), _texte(st.group(1)), ld.group(1) if ld else url


class Wcvp:
    """Ce qu'il faut de WCVP (1,4 million de noms, lus en deux passages) : synonymes d'espèce de nos plantes, et
    formes, variétés botaniques et sous-espèces dont l'épithète est une couleur latine."""

    def __init__(self, plantes):
        noms, self.infra, ids, self.nom = C.defaultdict(list), C.defaultdict(list), C.defaultdict(set), {}
        for p in plantes:
            for n in noms_plante(p):
                noms[n].append(p.id)
        for r in self._lire():
            if r["infraspecies"]:
                if K.latin(r["infraspecies"]):
                    self.infra[K.norm(r["genus"] + " " + r["species"])].append(r)
            elif r["taxon_rank"] == "Species" and r["taxon_status"] in ("Accepted", "Synonym"):
                for pid in noms.get(K.norm(r["taxon_name"]), ()):
                    ids[r["accepted_plant_name_id"]].add(pid)
        voulus = {r["accepted_plant_name_id"] for l in self.infra.values() for r in l}
        self.synonymes = C.defaultdict(list)
        for r in self._lire():
            if r["plant_name_id"] in voulus:
                self.nom[r["plant_name_id"]] = r
            if r["taxon_rank"] == "Species" and r["accepted_plant_name_id"] in ids:
                for pid in ids[r["accepted_plant_name_id"]]:
                    self.synonymes[pid].append(r["taxon_name"])

    @staticmethod
    def _lire():
        with zipfile.ZipFile(WCVP) as z, z.open("wcvp_names.csv") as f:
            lignes = csv.reader(io.TextIOWrapper(f, encoding="utf-8"), delimiter="|", quoting=csv.QUOTE_NONE)
            t = next(lignes)
            garde = [(c, t.index(c)) for c in ("plant_name_id", "taxon_rank", "taxon_status", "genus", "species", "infraspecies",
                                               "taxon_name", "accepted_plant_name_id", "powo_id")]
            for l in lignes:
                yield {c: l[i] for c, i in garde}

    def chercher(self, p, vendu):
        """Rang infraspécifique (f., var., subsp.) de ce nom sous l'espèce : (statut, nom, nom accepté, lien), sinon None."""
        rx, trouves = re.compile(K.motif_accord(vendu)), []
        for n in noms_plante(p, self):
            for r in self.infra.get(n, []):
                if rx.fullmatch(K.norm(r["infraspecies"])):
                    acc = self.nom.get(r["accepted_plant_name_id"])
                    trouves.append((r["taxon_status"], r["taxon_name"], acc["taxon_name"] if acc else "", POWO + (acc or r)["powo_id"]))
        trouves.sort(key=lambda x: x[0] != "Accepted")
        return trouves[0] if trouves else None


def nom_court(nom, p):
    """Nom de variété de la BDD : « Vinca minor f. alba » -> « f. alba » ; « Vinca minor 'Alba' » -> « Alba »."""
    m = re.search(r"'(.+)'", nom)
    if m:
        return m.group(1)
    m = re.search(r"\b((?:f|var|subsp)\. .+)$", nom.replace(" forma ", " f. "))
    if m:
        return re.sub(r"\s*\([a-z/]+\)$", "", m.group(1))
    m = re.search(r"\b(\S+ Group)\b", nom)
    if not m and K.latin(nom.split()[-1]) and len(nom.split()) > 2:
        return nom.split()[-1].capitalize()   # « Mentha cervina alba » : sans rang ni guillemets
    return m.group(1) if m else ""   # espèce seule : la RHS ne distingue pas cette couleur


ACCEPTE = ("Accepted", "Correct")   # « Correct » : nom botanique (f., var.) accepté par la RHS
RANG_STATUT = {"Accepted": 0, "Correct": 0, "Synonym": 1}


def verifier(ind, wc, p, vendu, couleur=""):
    """Ligne de data/couleurs_varietes.csv pour ce couple."""
    couleur = couleur or K.couleur_de(vendu)
    ligne = {"ID": p.id, "Nom vendu": vendu, "Décision": "", "Nom retenu": "", "Couleur": couleur, "Source": "", "Lien": "",
             "Détail": "", "Vérifié le": dt.date.today().strftime("%d/%m/%Y")}
    fiches = sorted(((RANG_STATUT.get(s, 2), n, s, acc, u) for u in candidats(ind, p, vendu, wc)
                     for n, s, acc in [fiche_rhs(u)]), key=lambda x: x[0])
    if fiches:
        _, nom, statut, acc, url = fiches[0]
        ligne.update({"Source": "RHS", "Lien": url, "Détail": f"{nom} : {statut}"})
        if statut in ACCEPTE:
            ligne.update({"Décision": K.VARIETE, "Nom retenu": nom_court(nom, p) or vendu})
            return ligne
        if statut == "Synonym" and acc and acc != url:
            nom2, statut2, _ = fiche_rhs(acc)
            court = nom_court(nom2, p)
            ligne.update({"Décision": K.SYNONYME if court else K.ESPECE_TYPE, "Nom retenu": court, "Lien": acc,
                          "Détail": f"{nom} : synonyme de {nom2} ({statut2})"})
            meme = any(norme(nom2).startswith(n + " ") or norme(nom2) == n for n in noms_plante(p, wc))
            if statut2 not in ACCEPTE or not meme:   # nom rattaché lui-même non accepté, ou rangé sous une autre espèce
                ligne.update({"Décision": K.A_TRANCHER, "Nom retenu": ""})
                ligne["Détail"] += "" if meme else " ; autre espèce"
            return ligne
    w = wc.chercher(p, vendu)
    if w and w[0] == "Accepted":
        ligne.update({"Décision": K.VARIETE, "Nom retenu": nom_court(w[1], p), "Source": "WCVP (Kew)", "Lien": w[3],
                      "Détail": (ligne["Détail"] + " ; " if fiches else "") + f"{w[1]} : accepté"})
    elif w and w[2]:
        court = nom_court(w[2], p)
        ligne.update({"Décision": K.SYNONYME if court else K.ESPECE_TYPE, "Nom retenu": court, "Source": "WCVP (Kew)", "Lien": w[3],
                      "Détail": (ligne["Détail"] + " ; " if fiches else "") + f"{w[1]} : synonyme de {w[2]}"})
        if fiches:   # la RHS connaît le nom sans le trancher et Kew ne retient pas ce rang : pas de décision au hasard
            ligne.update({"Décision": K.A_TRANCHER, "Nom retenu": ""})
    elif fiches:
        ligne["Décision"] = K.A_TRANCHER   # la RHS connaît le nom, sans l'accepter ni le rattacher
    elif K.latin(vendu) and K.latin(vendu) in {K.latin(n.split()[1]) for n in noms_plante(p, wc) if " " in n}:
        ligne.update({"Décision": K.ESPECE_TYPE, "Couleur": "", "Source": "WCVP (Kew)", "Détail": "épithète du nom de l'espèce, pas une variété"})
    else:
        ligne.update({"Décision": K.ESPECE_TYPE, "Source": "RHS ; WCVP (Kew)", "Détail": "nom absent des deux sources"})
    return ligne


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["index", "verifier"])
    ap.add_argument("couples", nargs="?")
    ap.add_argument("--plantes", help="CSV des plantes (outils/extraire_lot.py)")
    ap.add_argument("--ecrire", action="store_true", help="ajoute les décisions à data/couleurs_varietes.csv")
    a = ap.parse_args()
    if not os.path.exists(WCVP):
        os.makedirs(os.path.dirname(WCVP), exist_ok=True)
        urllib.request.urlretrieve(URL_WCVP, WCVP + ".tmp"); os.replace(WCVP + ".tmp", WCVP)
    ind = index_rhs()
    if a.action == "index":
        print("Noms RHS :", sum(map(len, ind.values()))); return
    eql = os.path.join(RACINE, "data", "equivalences_latin.csv")
    plantes = {p.id: p for p in B.lire_plantes(a.plantes, equivalences_latin=eql)}
    connus = K.Liste()
    couples = {(r["ID"], r["Nom vendu"]): r.get("Couleur") or "" for r in csv.DictReader(open(a.couples, encoding="utf-8"))}
    couples = {k: c for k, c in couples.items() if k[0] in plantes and not connus.decision(*k)}
    wc = Wcvp([plantes[i] for i in {i for i, _ in couples}])
    n = C.Counter()
    for (i, v), c in couples.items():
        l = verifier(ind, wc, plantes[i], v, c)
        n[l["Décision"]] += 1
        if a.ecrire:
            connus.ajouter(l)
        print(" | ".join(l.values()), flush=True)
    print(dict(n))


if __name__ == "__main__":
    main()
