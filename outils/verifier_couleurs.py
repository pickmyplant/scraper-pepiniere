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


def fiches_par_espece(plantes):
    """(nom accepté -> ID, synonyme latin -> ID s'il ne désigne qu'une fiche) ; « groupe Coccineus » -> « thymus coccineus group »."""
    acceptes, syn = {}, C.defaultdict(set)
    for i, p in plantes.items():
        n = norme(p.nom_latin)
        m = re.fullmatch(r"(\S+) groupe (.+)", n)
        if m or len(n.split()) == 2:
            acceptes.setdefault(f"{m.group(1)} {m.group(2)} group" if m else n, i)
        for x in p.synonymes_latins:
            if re.fullmatch(r"[A-Z][a-z]+ (?:× ?)?[a-z-]+", x.strip()):
                syn[norme(x)].add(i)
    return acceptes, {n: next(iter(i)) for n, i in syn.items() if len(i) == 1 and n not in acceptes}


def espece_de(nom, especes, p, wc):
    """Fiche où range ce nom : p.id (même espèce, ou cultivar sans espèce du même genre), l'ID d'une autre fiche, sinon None."""
    acceptes, synonymes = especes
    mots = norme(nom).split()
    for cle in (" ".join(mots[:3]), " ".join(mots[:2])):
        if acceptes.get(cle, p.id) != p.id:
            return acceptes[cle]
    if any(norme(nom).startswith(n + " ") or norme(nom) == n for n in noms_plante(p, wc)):
        return p.id
    if " ".join(mots[:2]) in synonymes:
        return synonymes[" ".join(mots[:2])]
    return p.id if re.match(r"\S+ '", nom) and mots[0] == norme(p.genre) else None


def verifier(ind, wc, especes, p, vendu, couleur=""):
    """Ligne de data/couleurs_varietes.csv pour ce couple. La RHS l'emporte ; Kew ne sert que si elle ne tranche pas ; un nom
    qu'aucune des deux n'accepte est une espèce type avec sa couleur (décisions du propriétaire du 22/12/2026)."""
    ligne = {"ID": p.id, "Nom vendu": vendu, "Décision": "", "Nom retenu": "", "Couleur": couleur or K.couleur_de(vendu), "Source": "",
             "Lien": "", "Détail": "", "Vérifié le": dt.date.today().strftime("%d/%m/%Y")}

    def nom_fiche(court, fiche):   # « Coccineus Group », dans la fiche du groupe Coccineus : « Coccineus »
        groupe = re.sub(r" Group$", "", court)
        return groupe if groupe != court and any(i == fiche and n.endswith(" " + norme(court)) for n, i in especes[0].items()) else court

    def rattacher(nom, detail, source, lien, decision):
        fiche, court = espece_de(nom, especes, p, wc), nom_court(nom, p)
        ligne.update({"Source": source, "Lien": lien, "Détail": detail})
        mots = K.norm(re.sub(r"\s\(.*", "", court)).split()
        if re.search(r"misapplied|ambig", detail.split(" : synonyme")[0]):   # nom mal employé selon la RHS : pas une variété sûre
            ligne["Décision"] = K.ESPECE_TYPE
        elif not court or (len(mots) == 2 and mots[0] in ("f", "var", "subsp") and mots[1] == K.norm(p.espece).split()[-1]):
            ligne["Décision"] = K.ESPECE_TYPE   # l'espèce elle-même (« Clematis montana var. montana »)
        elif fiche == p.id:
            ligne.update({"Décision": decision, "Nom retenu": court})
        elif fiche:   # vrai nom d'une autre espèce, qui a sa fiche : l'offre y va, sous le nom accepté
            ligne.update({"Décision": K.AUTRE_FICHE, "Nom retenu": f"{fiche}:{nom_fiche(court, fiche)}"})
        else:
            ligne.update({"Décision": K.NOM_GARDE, "Nom retenu": vendu, "Détail": detail + " ; espèce sans fiche"})
        return ligne

    fiches = sorted(((RANG_STATUT.get(s, 2), n, s, acc, u) for u in candidats(ind, p, vendu, wc)
                     for n, s, acc in [fiche_rhs(u)]), key=lambda x: x[0])
    vus = []
    for _, nom, statut, acc, url in fiches:
        if statut in ACCEPTE:
            return rattacher(nom, f"{nom} : {statut}", "RHS", url, K.VARIETE)
        if statut == "Synonym" and acc and acc != url:
            nom2, statut2, _ = fiche_rhs(acc)
            if statut2 in ACCEPTE:
                return rattacher(nom2, f"{nom} : synonyme de {nom2} ({statut2})", "RHS", acc, K.SYNONYME)
            vus.append((f"{nom} : synonyme de {nom2} ({statut2})", acc))
        else:
            vus.append((f"{nom} : {statut}", url))
    avant = vus[0][0] + " ; " if vus else ""
    w = wc.chercher(p, vendu)
    epithete = K.latin(vendu) and K.latin(vendu) in {K.latin(n.split()[1]) for n in noms_plante(p, wc) if " " in n}
    autonyme = w and w[2] and (lambda m: m[-1] == m[1])(K.norm(re.sub(r"[×]", "", w[2])).split())   # « … var. purpurea » de D. purpurea = l'espèce
    if w and w[2] and not autonyme and espece_de(w[2], especes, p, wc) == p.id:
        lien = "accepté" if w[0] == "Accepted" else f"synonyme de {w[2]}"
        rattacher(w[2], f"{avant}{w[1]} : {lien}", "RHS ; WCVP (Kew)" if vus else "WCVP (Kew)", w[3],
                  K.VARIETE if w[0] == "Accepted" else K.SYNONYME)
    elif w and not epithete:   # Kew le réunit à l'espèce, ou à une autre : aucune source n'accepte ce nom pour cette plante
        ligne.update({"Décision": K.ESPECE_TYPE, "Source": "RHS ; WCVP (Kew)", "Lien": w[3],
                      "Détail": f"{avant}{w[1]} : " + (f"synonyme de {w[2]}" if w[2] else w[0])})
    elif vus:
        ligne.update({"Décision": K.ESPECE_TYPE, "Source": "RHS ; WCVP (Kew)", "Lien": vus[0][1],
                      "Détail": avant + "accepté par aucune source"})
    elif epithete:
        ligne.update({"Décision": K.ESPECE_TYPE, "Couleur": "", "Source": "WCVP (Kew)", "Détail": "épithète du nom de l'espèce, pas une variété"})
    else:
        ligne.update({"Décision": K.ESPECE_TYPE, "Source": "RHS ; WCVP (Kew)", "Détail": "nom absent des deux sources"})
    # Épithète venue d'un synonyme seulement (« Nerium luteum ») : le vendeur parle bien de la couleur (29/12/2026)
    if ligne["Détail"].startswith("épithète") and K.latin(vendu) != K.latin(norme(p.nom_latin).split()[-1]):
        ligne.update({"Couleur": couleur or K.couleur_de(vendu), "Détail": "épithète d'un synonyme seulement : couleur gardée"})
    if ligne["Décision"] == K.ESPECE_TYPE and couleur and not K.couleur_de(vendu) and not re.match(r"(ou|nain) ", K.norm(vendu)):
        ligne.update({"Décision": K.NOM_GARDE, "Nom retenu": vendu})   # plus qu'une couleur (« Butterfly Red ») : nom de série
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
    especes = fiches_par_espece(plantes)
    connus = K.Liste()
    couples = {(r["ID"], r["Nom vendu"]): r.get("Couleur") or "" for r in csv.DictReader(open(a.couples, encoding="utf-8"))}
    couples = {k: c for k, c in couples.items() if k[0] in plantes and not connus.decision(*k)}
    wc = Wcvp([plantes[i] for i in {i for i, _ in couples}])
    n = C.Counter()
    for (i, v), c in couples.items():
        l = verifier(ind, wc, especes, plantes[i], v, c)
        n[l["Décision"]] += 1
        if a.ecrire:
            connus.ajouter(l)
        print(" | ".join(l.values()), flush=True)
    print(dict(n))


if __name__ == "__main__":
    main()
