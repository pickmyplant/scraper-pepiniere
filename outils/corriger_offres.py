#!/usr/bin/env python3
"""Analyse l'onglet Offres et prépare les corrections de la colonne Variété.

Lit les onglets publiés de la BDD (lien de l'onglet Export dans BDD_EXPORT_URL ; le numéro d'onglet est remplacé),
nettoie la colonne Variété (formes, tailles, cache-pots, nom d'espèce répété), relie aux variétés de Fiches
(orthographes, synonymes : data/corrections_varietes.txt) et écrit :
  corrections/<ID>.tsv            lignes d'Offres à modifier ou supprimer (appliquées par le bouton de la BDD)
  corrections/<ID>_varietes.tsv   variétés absentes de Fiches, à ajouter
  corrections/<ID>_plantes.tsv    fiches d'hybrides à créer (Plantes et Fiches)
  corrections/<ID>_resume.txt     résumé chiffré
Usage : python outils/corriger_offres.py CORR-AAAA-MM-JJ-A1 [dossier_csv]
        python outils/corriger_offres.py --releve releves/<ID>.tsv   [--actif]   (nettoie un relevé avant son import ; fait par outils/lot.sh ;
        --actif : statut Actif partout, pour le relevé automatique)
"""
import csv, difflib, io, os, re, sys, unicodedata, urllib.request, collections as C

GID = {"Offres": 1200, "Export": 1815189843}
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RACINE)
from core import bdd as B, couleurs as Q, matching as M   # noqa: E402
NOUVELLES = {  # fiches d'hybrides à créer : ID -> (nom commun, genre, espèce, famille)
    "P584": ("Gazania hybride", "Gazania", "Hybrides horticoles", "Astéracées"),
    "P585": ("Lilas des Indes hybride", "Lagerstroemia", "Hybrides horticoles", "Lythracées"),
    "P586": ("Agave hybride", "Agave", "Hybrides horticoles", "Asparagacées"),
    "P587": ("Coprosma hybride", "Coprosma", "Hybrides horticoles", "Rubiacées"),
    "P588": ("Magnolia hybride", "Magnolia", "Hybrides horticoles", "Magnoliacées"),
    "P589": ("Tamaris de printemps", "Tamarix", "tetrandra", "Tamaricacées"),
    "P590": ("Piment habanero", "Capsicum", "chinense", "Solanacées"),
    "P591": ("Piment tabasco", "Capsicum", "frutescens", "Solanacées"),
    "P592": ("Olivier de Bohême", "Elaeagnus", "angustifolia", "Éléagnacées"),
    "P593": ("Agave de Havard", "Agave", "havardiana", "Asparagacées"),
    "P594": ("Agave bleu", "Agave", "tequilana", "Asparagacées"),
    "P595": ("Aloès arborescent hybride", "Aloidendron", "Hybrides horticoles", "Asphodélacées"),
    "P596": ("Arbousier hybride", "Arbutus", "Hybrides horticoles", "Éricacées"),
    "P597": ("Capucine de Lobb", "Tropaeolum", "lobbianum", "Tropéolacées"),
    "P598": ("Figuier de Barbarie", "Opuntia", "ficus-indica", "Cactacées"),
    "P599": ("Bougainvillier glabre", "Bougainvillea", "glabra", "Nyctaginacées"),
    "P600": ("Citron caviar", "Citrus", "australasica", "Rutacées"),
    "P601": ("Agrume hybride", "Citrus", "Hybrides horticoles", "Rutacées"),
    "P602": ("Plaqueminier lotier", "Diospyros", "lotus", "Ébénacées"),
    "P603": ("Poirier sauvage", "Pyrus", "pyraster", "Rosacées"),
    "P604": ("Pothos dragon", "Epipremnum", "pinnatum", "Aracées"),
    "P605": ("Copalme de Formose", "Liquidambar", "formosana", "Altingiacées"),
    "P606": ("Griottier", "Prunus", "cerasus", "Rosacées"),
    "P607": ("Cytise de Voss", "Laburnum", "× watereri", "Fabacées"),
    "P608": ("Herbe aux diamants", "Calamagrostis", "brachytricha", "Poacées"),
    "P613": ("Épinette blanche", "Picea", "glauca", "Pinacées"),
    "P614": ("Cerisier du Japon", "Prunus", "serrulata", "Rosacées"),
    "P615": ("Pittospore à petites feuilles", "Pittosporum", "tenuifolium", "Pittosporacées"),
    "P616": ("Yucca glorieux", "Yucca", "gloriosa", "Asparagacées"),
    "P617": ("Chou de Milan", "Brassica", "oleracea groupe Sabauda", "Brassicacées"),
    "P618": ("Ficus à feuilles longues", "Ficus", "maclellandii", "Moracées"),
    "P619": ("Ficus ginseng", "Ficus", "microcarpa", "Moracées"),
    "P620": ("Combava", "Citrus", "hystrix", "Rutacées"),
    "P621": ("Amandier de Chine", "Prunus", "glandulosa", "Rosacées"),
    "P622": ("Cordyline de Banks", "Cordyline", "banksii", "Asparagacées"),
    "P623": ("Cordyline des montagnes", "Cordyline", "indivisa", "Asparagacées"),
}

COMPLEMENTS = {  # ID -> (Autres noms, Synonymes) écrits par le bouton dans Plantes à la création de la fiche
    "P613": ("Épicéa blanc, Sapinette blanche, Épicéa glauque, White spruce, Canadian spruce, Weißfichte", "Picea canadensis ; Picea alba"),
    "P614": ("Cerisier à fleurs du Japon, Cerisier japonais, Sakura, Japanese cherry, Japanese flowering cherry", "Prunus serrulata var. lannesiana ; Cerasus serrulata"),
    "P615": ("Pittosporum de Nouvelle-Zélande, Kohuhu, Tawhiwhi, Black matipo", ""),
    "P616": ("Dague espagnole, Yucca superbe, Spanish dagger, Mound lily yucca, Moundlily yucca", "Yucca recurvifolia ; Yucca gloriosa var. recurvifolia"),
    "P617": ("Chou cloqué, Chou frisé de Milan, Savoy cabbage, Wirsing, Verza", "Brassica oleracea Sabauda Group ; Brassica oleracea var. sabauda"),
    "P618": ("Ficus Alii, Banana-leaf fig, Alii fig", "Ficus binnendijkii"),
    "P619": ("Laurier d'Inde, Figuier à petits fruits, Chinese banyan, Indian laurel, Ginseng ficus", "Ficus retusa (au sens horticole) ; Ficus nitida"),
    "P620": ("Lime de Kaffir, Citron combava, Kaffir lime, Makrut lime", ""),
    "P621": ("Cerisier à fleurs nain, Prunier glanduleux, Dwarf flowering almond, Chinese bush cherry", "Cerasus glandulosa"),
    "P622": ("Chou palmiste des forêts, Forest cabbage tree, Tī ngahere", ""),
    "P623": ("Mountain cabbage tree, Tōī, Blue dracaena", "Dracaena indivisa G.Forst."),
}

def lire(nom, dossier):
    if dossier:
        f = open(os.path.join(dossier, "g%d.csv" % GID[nom]), encoding="utf-8")
    else:
        url = re.sub(r"gid=\d+", "gid=%d" % GID[nom], os.environ["BDD_EXPORT_URL"])
        f = io.StringIO(urllib.request.urlopen(url, timeout=120).read().decode("utf-8"))
    return list(csv.reader(f))

def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

PARTICULES = {"de", "d", "du", "des", "la", "le", "l", "s", "f1", "hf1", "x", "et", "and", "the", "of"}
def cle(s):
    return "".join(t for t in norm(s).split() if t not in PARTICULES) or norm(s).replace(" ", "")

FORMES = [(r"1/2[- ]?tige|demi[- ]tige|half stem|½", "Demi-tige"), (r"¼|1/4 de tige|quart de tige", "Quart de tige"),
 (r"mini[- ]tige", "Mini-tige"), (r"(sur |forme |on )?(haute[- ])?tiges?\b|\bstem\b|\bstam\b|\bstandard\b|\bon trunk\b|\btrunk\b", "Tige"),
 (r"touffe|multi[- ]?troncs?|multi[- ]stam|c[ée]p[ée]e", "Touffe"), (r"boules?\b|\bball\b", "Boule"), (r"pyramide|\bc[oô]ne\b", "Pyramide"),
 (r"(taill[ée]e? en |forme )?nuages?|niwaki", "Nuage"), (r"bonsa[iï]", "Bonsaï"), (r"paliss[ée]e?s?|espalier|treillis|sur tuteur|tuteur[ée]e?", "Palissé"),
 (r"ramifi[ée]e?s?|branched|branchu", "Ramifié"), (r"buisson|\bbush\b|arbustif|forme arbustive", "Buisson"), (r"gobelet", "Gobelet"), (r"scion", "Scion"),
 (r"(en |à |pot à )?suspen(sion|dre|du)|hanging", "Suspension"), (r"sp[ée]cimen|grande taille", "Spécimen"), (r"spirale", "Spirale"),
 (r"tress[ée]e?s?|braided", "Tressé"), (r"colonne", "Colonne"), (r"\btree\b|\barbre\b|boom( de luxe)?", "Arbre"), (r"\bx+l\b|\bde luxe\b", "Grand sujet"),
 (r"quenouille", "Quenouille"), (r"fuseau", "Fuseau"), (r"\bhaie\b", "Haie"), (r"topiaire", "Topiaire")]
FORMES = [(re.compile(r"(?<![\w'])(?:" + a + r")(?![\w'])", re.I), b) for a, b in FORMES]
# Forme ou support vendu sans nom de variété (22/12/2026) : seulement quand il ne reste rien d'autre du nom, pour ne pas
# abîmer un vrai nom (« Mini Star ») ; ajouté à « Hauteur ou forme » (« 50-60 cm, Tuteur »)
FORMES_SEULES = [(re.compile(a), b) for a, b in [
 (r"(avec )?tuteurs?|sur tuteur", "Tuteur"), (r"(forme |vieux )?troncs?( vieillis?)?", "Tronc"), (r"(en |avec )?paniers?", "Panier"),
 (r"(en )?cylindres?", "Cylindre"), (r"retombante?s?", "Retombant"), (r"(forme )?pleureu(r|rs|se|ses)", "Pleureur"), (r"(en )?hydroculture", "Hydroculture"), (r"mini", "Mini"),
 (r"arbustes?|shrub", "Buisson"), (r"pompons?", "Pompon"), (r"sur", ""), (r"(x ?)?h ?\d+( \d+)?( cm)?", ""), (r"(en )?racines nues", ""),
 (r"semis|(en )?pots?|bio", "")]]
DECHETS = [re.compile(x, re.I) for x in [
 r"(?:\b(?:ab|nt)\b)?\s*[-–]?\s*\banti-?gaspi\b.*$",   # Ferme de Sainte Marthe : « Carbon Ab - Antigaspi » (fin de série)
 r"\b(with|including|incl\.?|incluant|y compris|avec|et son|en|in|dans( un)?|sur|\+)\s+(sofia |torun |p&pure |support |cache[- ]?)?(basket|elho|viber|cache[- ]pot|panier|pot|godet|coupe|mand|bac|jardini[èe]re|support|lot|c[ée]ramique)\b.*$",
 r"\bcache[- ]pot\b.*$", r"\bplante de haie.*$", r"\bplante vivace.*$", r"\bpot \d+.*$", r"\bhauteur\b.*$", r"[Øø⌀↕]\s*\d+\s*(cm)?",
 r"\b\d+(\s*[/-]\s*\d+)?\s*(cm|m|l|litres?)?\b(?!\s*saisons)", r"\b(botanic|bio|coloris( vert)?|multicolore)\b\s*[–-]?\s*$", r"\.Le$", r"\bcov\b", r"\baka\b", r"[®™©?♀♂⚥–]",
 r"\bs[ée]lection\b", r"\btaill[ée]e?s?( en)?\b", r"\b(m[ée]lange|mix|mixed|mixture)\b", r"\b(femelle|m[âa]le|autofertile|auto-fertile)\b", r"\bfruit me\b", r"-? ?nain de jardin",
 r"\bobt(ention|\.)? clause\b", r"\bvari[ée]t[ée] auto.*$", r"\ben plants?( greff[ée]s)?\b", r"\bgraines( pelliculées)?\b", r"\bbesoin de pied.*$", r"\bforme m[âa]le.*$"]]
COULEURS = {"rose", "rouge", "blanc", "blanche", "violet", "violette", "mauve", "jaune", "bleu", "marron", "vert", "orange", "argent", "vif", "clair", "fonce"}
GENERIQUES = {"x", "var", "subsp", "ssp", "f", "ou", "de", "du", "des", "d", "le", "la", "les", "a", "et", "l", "commun", "commune", "vrai", "vraie",
 "officinal", "officinale", "plante", "arbre", "palmier", "faux", "appele", "dit", "type", "espece", "sp"}

RANG = re.compile(r"(?:f|var|subsp)\. \S")   # variété botanique, sans guillemets (consignes de la BDD)

class Analyse:
    def __init__(self, dossier=None, offres=None):
        self.offres = offres if offres is not None else lire("Offres", dossier)
        self.plantes = {r[0]: r for r in lire("Export", dossier)[1:] if r and r[0]}
        for i, (nom, g, e, fam) in NOUVELLES.items():
            self.plantes.setdefault(i, [i, nom, "", "", g, e, ""])
        self.mots = {p: set(norm(" ".join(r[1:6])).split()) | GENERIQUES for p, r in self.plantes.items()}
        self.fiche = {p: self._fiche(r[6]) for p, r in self.plantes.items()}
        eql = B.lire_equivalences_latin(os.path.join(RACINE, "data", "equivalences_latin.csv"))
        self.objets = {p: B.Plante(p, r[1], [], B._liste(r[3]), r[4].strip(), r[5].strip(), B.lire_varietes(r[6]),
                                   eql.get(p, [])) for p, r in self.plantes.items() if len(r) > 6}
        self.couleurs = Q.Liste(); self.couleurs_inconnues = C.Counter(); self.supports = set()   # data/couleurs_varietes.csv ; (ID, nom vendu) absents de la liste
        self.regles = C.defaultdict(list); self.liens = []; self.entiers = C.defaultdict(list)
        for l in open(os.path.join(RACINE, "data", "corrections_varietes.txt"), encoding="utf-8"):
            l = l.rstrip("\n")
            if not l or l.startswith("#"): continue
            p, reste = l.split("|", 1)
            motifs, dec = reste.rsplit("|", 1)
            if dec.startswith(">") and dec.lstrip(">!").partition(":")[0] not in self.plantes:   # fiche pas encore créée dans la Sheet
                print("Règle ignorée, fiche absente de l'export : " + l, file=sys.stderr); continue
            for m in motifs.split(";"):
                if m.startswith("lien:"): self.liens.append((p, m[5:], dec))
                elif m.startswith("entier:"): self.entiers[p].append((m[7:], dec))
                else: self.regles[p].append((re.compile(m), dec))

    @staticmethod
    def _fiche(cellule):
        out, autres = {}, []
        for l in cellule.split("\n"):
            l = l.strip()
            if not l: continue
            n = l.split(" = ")[0].strip() if " = " in l else l.split(":")[0].strip()
            n = n.strip("'‘’\" ")   # jamais d'apostrophe en tête : Sheets la supprime à l'écriture
            out.setdefault(cle(n), n)
            autres += [(x, n) for s in B.lire_synonymes(l) for x in s.split(" ou ")]
            m = re.match(r"^[^=]+= '([^']+)'", l)
            if m: autres.append((m.group(1), n))
        for x, n in autres:   # après tous les noms : le synonyme d'une variété ne prend jamais la place du vrai nom d'une autre
            if cle(x): out.setdefault(cle(x), n)
        out.pop("", None)
        return out

    def nettoyer(self, p, v):
        formes, code, t = [], "", self.mots[p]
        m = re.search(r"[®™]\s*'?\s*['‘]\s*([A-Za-z0-9 -]+)$", v)
        if m: code, v = m.group(1).strip(), v[:m.start()]
        v = re.sub(r"\(([^)]*)\)?", lambda m: " " if set(norm(m.group(1)).split()) <= t | {"nain", "naine", "geant"} or len(m.group(1)) > 25 else " " + m.group(1) + " ", v)
        v = re.sub(r"\bsyn\.? .*$", "", v.replace(")", " "))
        for rx in DECHETS: v = rx.sub(" ", v)
        for rx, f in FORMES:
            if rx.search(v): formes.append(f); v = rx.sub(" ", v)
        vs = re.sub(r"\s+", " ", v).strip(" -,;.'‘’\"/+").split()
        while vs and set(norm(vs[0]).split()) <= t: vs.pop(0)
        while vs and norm(vs[-1]) in ("commun", "type", ""): vs.pop()
        if all(set(norm(x).split()) <= t for x in vs): vs = []
        return " ".join(vs), formes, code

    def decider(self, p, v):
        """-> (ID, variété ou '' pour espèce type, formes, code, action, raison) ; action : '', ERR, SUPPR"""
        f = self.fiche[p]
        ent = self.nom_entier(p, v)
        if ent: return ent
        dep = self.rangement(p, v)
        if dep: return dep
        dc = self.decider_couleur(p, v)
        if dc: return dc
        if cle(v) in f: return p, f[cle(v)], [], "", "", ""
        c, formes, code = self.nettoyer(p, v)
        if not c: return p, "", formes, code, "", ""
        if cle(c) in f: return p, f[cle(c)], formes, code, "", ""
        n = norm(c)
        for rx, forme in FORMES_SEULES:
            if rx.fullmatch(n):
                self.supports.add((p, v))
                return p, "", self._support(v, formes, forme), code, "", ""
        for q in (p, "*"):
            for rx, dec in self.regles[q]:
                m = rx.fullmatch(n)
                if not m or dec.startswith(">!"): continue
                return self.appliquer(p, c, formes, code, dec, m)
        return p, c, formes, code, "", ""

    def nom_entier(self, p, v):
        """Règle « entier:… » : vrai nom qui contient un mot de forme (« Boule d'Or », « Branchu du Poitou »), gardé entier (23/12/2026).
        Les formes du reste du titre comptent toujours (« Eight Ball touffe »)."""
        n = " " + norm(re.sub("[’‘]", "'", v)) + " "
        for bout, nom in sorted(self.entiers[p], key=lambda x: -len(x[0])):
            if " " + bout + " " in n:
                formes = self.nettoyer(p, n.replace(" " + bout + " ", " ").strip())[1]
                return p, self.fiche[p].get(cle(nom), nom), formes, "", "", ""
        return None

    def rangement(self, p, v):
        """Règle « >P123:Nom » écrite mot pour mot (sans joker) pour ce nom : elle passe avant la fiche de départ, où le nom est parfois
        déjà décrit (agapanthe 'Queen Mum'), et avant les couleurs (thym 'Coccineus')."""
        c, formes, code = self.nettoyer(p, v)
        for rx, dec in self.regles[p]:
            if dec.startswith(">!") and rx.fullmatch(norm(c)):
                cible, _, nom = dec[2:].partition(":")
                return cible, "" if nom == "-" else self.fiche[cible].get(cle(nom), nom), formes, code, "", ""
        return None

    @staticmethod
    def _support(v, formes, forme):
        """Formes à noter pour un nom qui n'est qu'une forme ou un support : « 2 troncs » -> « 2 troncs », « Tronc Tressé » -> « Tronc tressé »."""
        m = re.search(r"\b(\d) troncs\b", v, re.I)
        if m: return formes + [m.group(0).lower()]
        if forme == "Tronc" and "Tressé" in formes: return [x for x in formes if x != "Tressé"] + ["Tronc tressé"]
        return formes + ([forme] if forme and forme not in formes else [])

    def _ampute(self, p, v):
        """Le nettoyage a-t-il retiré autre chose que le nom de la plante, une taille ou une forme ? « Valley Rose » (Pieris, « lily of
        the valley shrub ») ou « White Ball » ne sont pas « Rose » et « Blanc »."""
        r, n = self.plantes[p], " " + norm(v) + " "
        connus = set(norm(" ".join([r[1], r[3], r[4], r[5]])).split()) | GENERIQUES
        for x in re.split(r"[,;]", r[2]):
            if norm(x) and " " + norm(x) + " " in n: connus |= set(norm(x).split())
        for rx in DECHETS: v = rx.sub(" ", v)
        for rx, forme in FORMES:
            if forme != "Boule" or not re.search(r"\bball\b", v, re.I): v = rx.sub(" ", v)
        return any(not Q.mot_couleur(t) and t not in connus and not t.isdigit() for t in norm(v).split())

    def decider_couleur(self, p, v):
        """Nom vendu qui n'est qu'une couleur (« Alba », « à fleurs roses ») : décision vérifiée de data/couleurs_varietes.csv.
        None si ce n'est pas une couleur, ou si une règle propre à la plante (data/corrections_varietes.txt) s'en charge."""
        f, d = self.fiche[p], self.couleurs.decision(p, v)
        c, formes, code = self.nettoyer(p, v)
        if not d:
            if not Q.couleur_de(c) or (cle(v) in f and not Q.couleur_de(v)): return None   # nom complet décrit dans la fiche (« Lennei Alba »)
            if any(rx.fullmatch(norm(c)) for rx, _ in self.regles[p]): return None
            ampute = self._ampute(p, v)
            d = None if ampute else self.couleurs.decision(p, c)
            if not d:   # jamais décidé au hasard : le nom du vendeur reste, signalé (relancer outils/verifier_couleurs.py)
                self.couleurs_inconnues[(p, v)] += 1
                nom = v if ampute else c
                return p, f.get(cle(nom), nom), formes, code, "", "Couleur à vérifier"
        if d["Décision"] == Q.ESPECE_TYPE:
            return p, "", formes, code, "", "Couleur : " + d["Couleur"] if d["Couleur"] else ""
        if d["Décision"] in (Q.VARIETE, Q.SYNONYME):
            nom = d["Nom retenu"]
            for x in (nom, d["Nom vendu"]):   # nom déjà écrit dans la BDD, sauf une couleur en français
                if cle(x) in f and (Q.latin(f[cle(x)]) or not Q.couleur_de(f[cle(x)])): return p, f[cle(x)], formes, code, "", ""
            return p, nom, formes, code, "", ""
        if d["Décision"] == Q.AUTRE_FICHE:
            cible, _, nom = d["Nom retenu"].partition(":")
            return cible, self.fiche[cible].get(cle(nom), nom), formes, code, "", ""
        nom = v if self._ampute(p, v) else c or v   # « à trancher » ou « non vérifié » : le nom vendu reste, sans traduction
        return p, (f[cle(nom)] if cle(nom) in f and not (Q.latin(nom) and not Q.latin(f[cle(nom)])) else nom), formes, code, "", "" if d["Décision"] == Q.NOM_GARDE else "Couleur à trancher"

    def appliquer(self, p, c, formes, code, dec, m=None):
        """Applique une décision de data/corrections_varietes.txt au nom nettoyé c (m : motif reconnu, pour \\1)."""
        f = self.fiche[p]
        if dec.startswith("=ET"): return p, "", formes, code, "", dec[4:]
        if dec.startswith("=ERR"): return p, c, formes, code, "ERR", dec[5:]
        if dec.startswith("=SUPPR"): return p, c, formes, code, "SUPPR", dec[7:]
        if dec.startswith(">"):
            cible, _, nom = dec[1:].partition(":")
            nom = self._nom(m.expand(nom)) if m and "\\" in nom else ("" if nom == "-" else (nom or c))
            g = self.fiche[cible]
            if not nom.strip() or all(set(norm(x).split()) <= self.mots[cible] for x in nom.split()): nom = ""
            return cible, g.get(cle(nom), nom), formes, code, "", ""
        dec, _, couleur = dec.partition("=COUL:")   # « Variété=COUL:Jaune » : la couleur va dans sa colonne (26/12/2026)
        nom = self._nom(m.expand(dec)) if m and "\\" in dec else dec
        return p, f.get(cle(nom), nom), formes, code, "", "Couleur : " + couleur if couleur else ""

    def decision_lien(self, r):
        """Règle « lien:… » autre qu'une suppression (déplacement, variété, espèce type), sinon None."""
        for p, bout, d in self.liens:
            if p == r[0] and bout in r[4] and not d.startswith("=SUPPR"):
                c, formes, code = self.nettoyer(r[0], r[2]) if r[2] not in ("", "Espèce type") else ("", [], "")
                return self.appliquer(r[0], c, formes, code, d)
        return None

    @staticmethod
    def _nom(s):
        petits = {"de", "du", "des", "d", "la", "le", "et", "of", "and", "in", "vom", "von", "van", "der", "di", "a"}
        mots = s.split()
        if RANG.match(s): return s   # « f. alba », « var. rosea » : jamais de majuscule
        if s != s.lower() and s != s.upper(): return s
        return " ".join(w.lower() if i and w.lower() in petits else w.capitalize() for i, w in enumerate(mots))

    def autre_espece(self, r):
        """Épithète d'une autre espèce nommée sur une fiche « rapprochée par la variété », sinon None."""
        if "rapproché par la variété" not in r[13] or r[0] not in self.objets: return None
        m = re.search(r"Espèce absente de la fiche \(« (.*?) »\)", r[13])
        return M.autre_espece(self.objets[r[0]], m.group(1)) if m else None

    def latin(self, p, v):
        r = self.plantes[p]
        return ("%s %s" % (r[4], r[5])).strip() + (" %s" % v if RANG.match(v) else " '%s'" % v if v else "")

    def run(self):
        en_tete = self.offres[0]
        dec = {}; compte = C.Counter(); cand = C.defaultdict(C.Counter); suppr = {}
        lignes = []
        for r in self.offres[1:]:
            r = r + [""] * (18 - len(r))
            if not r[0].strip() or r[0].startswith("(exemple)") or r[0] not in self.plantes: continue
            if r[13] == "Non trouvé" or not r[4]: compte["non trouvé"] += 1; continue
            lignes.append(r)
            for p, bout, d in self.liens:   # produit qui n'est pas la plante, reconnu par son lien
                if p == r[0] and bout in r[4] and d.startswith("=SUPPR"):
                    suppr[(r[0], r[3], r[4], r[2], r[15])] = ["SUPPR", r[0], r[1], r[2], "", "", r[14], r[15], "", d[7:]]
            esp = self.autre_espece(r)
            if esp and not self.decision_lien(r):   # « rapproché par la variété » alors que la fiche nomme une autre espèce du même genre ; une règle « lien: » la range d'abord
                suppr[(r[0], r[3], r[4], r[2], r[15])] = ["SUPPR", r[0], r[1], r[2], "", "", r[14], r[15], "",
                                                          "autre espèce sur la fiche (%s %s)" % (self.plantes[r[0]][4], esp)]
            if re.fullmatch(r"0+(?:[.,]0*)?", r[5].strip()):   # prix nul : format non lu sur le site (afficherait « dès 0 € »)
                suppr[(r[0], r[3], r[4], r[2], r[15])] = ["SUPPR", r[0], r[1], r[2], "", "", r[14], r[15], "", "prix nul (format non lu sur le site)"]
            hp = M.hors_plante(r[0], [r[2], r[14], r[4]])   # data/hors_plante.csv (nom latin faux sur le site)
            if hp and not hp[0]:
                suppr[(r[0], r[3], r[4], r[2], r[15])] = ["SUPPR", r[0], r[1], r[2], "", "", r[14], r[15], "", hp[2]]
            if (r[0], r[3], r[4], r[2], r[15]) in suppr: compte["à supprimer"] += 1; continue
            if hp:
                c, formes, code = self.nettoyer(r[0], r[2]) if r[2] not in ("", "Espèce type") else ("", [], "")
                if hp[1]:   # variété donnée par la règle (gardée même si ses mots sont dans le nom commun de la cible)
                    dl = (hp[0], self.fiche[hp[0]].get(cle(hp[1]), hp[1]), formes, code, "", hp[2])
                else:
                    dl = self.appliquer(r[0], c, formes, code, ">%s:" % hp[0])[:5] + (hp[2],)
            else:
                dl = self.decision_lien(r)
            if dl: dec[("lien", r[0], r[4], r[2])] = dl
            elif r[2] in ("", "Espèce type"): compte["espèce type (inchangé)"] += 1; continue
            k = ("lien", r[0], r[4], r[2]) if dl else (r[0], r[2])
            if k not in dec: dec[k] = self.decider(*k)
            p, v = dec[k][0], dec[k][1]
            if v and cle(v) not in self.fiche[p] and not dec[k][4]: cand[p][v] += 1
        # fusion des orthographes voisines parmi les noms absents de Fiches
        ref = {}
        retenus = {tuple(r["Nom retenu"].split(":", 1)) if r["Décision"] == Q.AUTRE_FICHE else (r["ID"], r["Nom retenu"])
                   for r in self.couleurs.lignes.values()}   # leur orthographe officielle l'emporte
        for p, noms in cand.items():
            f = self.fiche[p]; groupes = {}
            for v in sorted(noms, key=lambda x: ((p, x) not in retenus, -noms[x], x.islower() or x.isupper(), x)):
                k = cle(v); toks = norm(v).split()
                cible = None
                m = difflib.get_close_matches(k, list(f), 1, 0.92) if len(k) >= 7 else []
                if m: cible = ("F", f[m[0]])
                else:
                    while len(toks) > 1 and toks[-1] in COULEURS:   # « Electric Pink rose » -> « Electric Pink »
                        toks = toks[:-1]; k2 = cle(" ".join(toks))
                        if k2 in f: cible = ("F", f[k2]); break
                        if k2 in groupes: cible = ("N", groupes[k2]); break
                    if not cible:
                        m = difflib.get_close_matches(k, list(groupes), 1, 0.92) if len(k) >= 7 else ([k] if k in groupes else [])
                        if m: cible = ("N", groupes[m[0]])
                if not cible:
                    groupes[k] = self._nom(v); cible = ("N", groupes[k])
                ref[(p, v)] = cible
        self.ref = ref
        # corrections ligne par ligne
        corr = {}; nouv = C.defaultdict(lambda: {"n": 0, "pep": C.Counter(), "lien": {}, "codes": set(), "vus": set()})
        corr.update(suppr)
        for r in lignes:
            if (r[0], r[3], r[4], r[2], r[15]) in suppr: continue
            k = ("lien", r[0], r[4], r[2]) if ("lien", r[0], r[4], r[2]) in dec else (r[0], r[2])
            if k not in dec: continue   # espèce type sans règle de lien
            p, v, formes, code, action, raison = dec[k]
            statut = ""
            if v and not action:
                typ, v = ref.get((p, v)) or ("F", self.fiche[p].get(cle(v), v))
                if typ == "N":
                    d = nouv[(p, v)]; d["n"] += 1; d["pep"][r[3]] += 1; d["lien"].setdefault(r[3], r[4]); d["vus"].add(self.nettoyer(r[0], r[2])[0])
                    if code: d["codes"].add(code)
                    compte["nouvelle variété (à ajouter à Fiches)"] += 1
                else: compte["reliée à une variété de Fiches"] += 1
            elif action == "ERR": compte["autre plante (à vérifier)"] += 1; statut = "À vérifier"
            elif action == "SUPPR": compte["à supprimer"] += 1
            else: compte["ramenée à l'espèce type"] += 1
            if p != r[0]: compte["  dont déplacée vers une autre fiche"] += 1
            nv = v or "Espèce type"
            ajouts = []                      # notes ajoutées ; la mention « Variété trouvée… » est retirée par le bouton
            if action == "ERR": ajouts.append("Autre plante : " + raison); nv = r[2]
            elif raison and action != "SUPPR": ajouts.append(raison[0].upper() + raison[1:])
            if cle(nv) != cle(r[2]) and action != "ERR" and r[2] not in ("", "Espèce type") and k[0] != "lien": ajouts.append("Vendu sous : " + r[2])
            if p != r[0]: ajouts.append("Déplacé depuis " + r[0])
            forme = r[15]
            if formes and not forme: forme = ", ".join(formes)
            elif formes and k in self.supports: forme = ", ".join([forme] + [x for x in formes if norm(x) not in norm(forme)])
            elif formes and "Forme :" not in r[13]: ajouts.append("Forme : " + ", ".join(formes))
            reliee = action != "ERR" and (nv == "Espèce type" or cle(nv) in self.fiche[p])
            latin = self.latin(p, "" if nv == "Espèce type" else nv) if action != "ERR" else r[14]
            nouvelle = [p, self.plantes[p][1], nv, statut, " ; ".join(ajouts), latin, forme, "oui" if reliee else ""]
            if action == "SUPPR" or nouvelle[:3] + nouvelle[5:7] != [r[0], r[1], r[2], r[14], r[15]] or statut or ajouts or (reliee and "Variété trouvée" in r[13]):
                corr[(r[0], r[3], r[4], r[2], r[15])] = ["SUPPR" if action == "SUPPR" else "MODIF"] + nouvelle + ([raison] if action == "SUPPR" else [""])
        return corr, nouv, compte, len(lignes)

# Lots : voir core/lots.py (prix d'un plant, colonne Lot « N ; prix du lot » si vendu seulement par lot).
from core.lots import COL_COULEUR, completer, regrouper_lots   # noqa: E402
from core.formatting import COLONNES, age_de, circonference_de   # noqa: E402

def plantes_relevees(plantes, lignes):
    """Plantes vraiment relevées d'une fiche .json : sans les fiches d'arrivée ajoutées à la fin (toutes leurs lignes sont
    « Déplacé depuis » ; même règle que plantesRelevees_ d'outils/import_releve.gs)."""
    venues = {}
    for r in lignes:
        venues[r[0]] = "Déplacé depuis" in r[13] and venues.get(r[0], True)
    fin = len(plantes)
    while fin and venues.get(plantes[fin - 1]): fin -= 1
    return plantes[:fin]

def lignes_arrivee(chemin, ids, rang=0):
    """Offres que la même pépinière a déjà dans les fiches d'arrivée ids, sans celles venues d'une autre fiche : dernier
    relevé enregistré de chaque plante (celui de cette campagne s'il est déjà fait), hors relevé en cours, essais et échecs.
    rang=1 : le relevé d'avant le dernier."""
    import json
    nom = os.path.basename(chemin)[:-4]
    ordre = lambda f: ((re.search(r"\d{4}-\d{2}-\d{2}", f) or [""])[0], f)
    res, reste, passes = [], set(ids), C.Counter()
    fiches = [f for f in os.listdir(os.path.dirname(os.path.abspath(chemin)))
              if f.startswith(nom.split("-")[0] + "-") and f.endswith(".json") and f != nom + ".json" and "ESSAI" not in f]
    for f in sorted(fiches, key=ordre, reverse=True):
        if not reste: break
        base = os.path.join(os.path.dirname(os.path.abspath(chemin)), f[:-5])
        with open(base + ".json", encoding="utf-8") as h: d = json.load(h)
        if d.get("resultat") == "Échec" or not reste & set(d["plantes"]) or not os.path.exists(base + ".tsv"): continue
        with open(base + ".tsv", encoding="utf-8") as h: lignes = [r + [""] * (len(COLONNES) - len(r)) for r in csv.reader(h, delimiter="\t")][1:]
        vues = reste & set(plantes_relevees(d["plantes"], lignes))
        ici = {i for i in vues if passes[i] == rang}
        passes.update(vues)
        res += [r for r in lignes if r[0] in ici and r[4] and "Déplacé depuis" not in r[13]]
        reste -= ici
    return res

def retirer_doublons_arrivee(lignes, arrivee, precedente=()):
    """Ligne déplacée déjà présente dans la fiche d'arrivée (même pépinière, page, variété, format, prix) : retirée (22/12/2026).
    Seul le prix diffère : gardée, et signalée dans Notes. Rend (lignes, nombre retirées, [(ID, lien, prix, autre prix)])."""
    def cles(r):
        # Colonnes telles qu'écrites, et relues dans Notes quand elles sont vides : la fiche d'arrivée peut venir d'un
        # relevé d'avant ces colonnes (26/12/2026 : sinon la copie déplacée n'était pas reconnue). L'une ou l'autre suffit.
        lues = (r[20] or circonference_de(r[13], r[15]), r[21] or age_de(r[13], r[15]), r[22])
        return [(r[0], r[3], r[4], cle(r[2]), norm(r[7]), norm(r[15]), *map(norm, d), r[16] and "lot", r[17])
                for d in (r[20:23], lues)]
    prix = lambda x: x.strip().replace(".", ",")
    jour = lambda x: x.strip().split("/")[::-1]
    # Fiche d'arrivée relevée avant la ligne (29/12/2026 : la plante d'origine passe souvent avant elle dans la campagne) : son
    # prix ou sa forme ont pu changer depuis (« Baliveau » ajouté, promotion). Elle lit la même page et la redonnera à son tour :
    # la même page et la même variété suffisent, sinon la copie déplacée doublait la ligne native.
    # Deux relevés de suite de la fiche d'arrivée doivent l'avoir eue : vue une seule fois, elle peut ne pas revenir
    # (sauges du 13/12/2026, rangées en P1046 par correction et que le relevé de P1046 ne redonnait pas).
    page = lambda r: (r[0], r[3], r[4], cle(r[2]))
    ancienne, stables = C.defaultdict(list), {page(r) for r in precedente}
    for r in arrivee:
        if r[4] and r[10] and page(r) in stables: ancienne[page(r)].append(jour(r[10]))
    prix_arrivee = C.defaultdict(set)
    lignes = [completer(r) for r in lignes]
    for r in [completer(x) for x in arrivee] + lignes:
        if r[4] and "Déplacé depuis" not in r[13]:
            for k in cles(r): prix_arrivee[k].add(prix(r[5]))
    garde, retirees, autres = [], 0, []
    for r in lignes:
        if "Déplacé depuis" in r[13] and any(d < jour(r[10]) for d in ancienne.get(page(r), ())):
            retirees += 1; continue
        la = set().union(*(prix_arrivee.get(k, ()) for k in cles(r))) if "Déplacé depuis" in r[13] else None
        if la and prix(r[5]) in la: retirees += 1; continue
        if la:
            autre = " / ".join(sorted(x or "sans prix" for x in la))
            note = "Autre prix dans la fiche %s : %s" % (r[0], autre)
            if note not in r[13]: r = r[:13] + [r[13] + " ; " + note] + r[14:]
            autres.append((r[0], r[4], r[5], autre))
        garde.append(r)
    return garde, retirees, autres

def corriger_releve(chemin, actif=False):
    """Applique les mêmes corrections à un relevé (releves/<ID>.tsv) avant son import ; met à jour la fiche .json."""
    import json
    lignes = list(csv.reader(open(chemin, encoding="utf-8"), delimiter="\t"))
    a = Analyse(offres=lignes)
    corr, _, compte, _ = a.run()
    sortie, n, vus = [lignes[0] + COLONNES[len(lignes[0]):]], 0, set()   # relevés d'avant les colonnes Lot et Expédié de
    for r in lignes[1:]:
        r = r + [""] * (len(COLONNES) - len(r))
        c = corr.get((r[0], r[3], r[4], r[2], r[15]))
        if c:
            if c[0] == "SUPPR": n += 1; continue
            notes = [x.strip() for x in r[13].split(";") if x.strip() and not (c[8] == "oui" and x.strip().startswith("Variété trouvée"))]
            couleur, ajouts = Q.couleur_vendue(c[5].split(" ; "))   # dans sa colonne (W), pas dans Notes
            notes += [x for x in ajouts if x and x not in notes]
            r = [c[1], c[2], c[3]] + r[3:12] + [c[4] or r[12], " ; ".join(notes), c[6], c[7]] + r[16:]
            r[COL_COULEUR] = couleur or r[COL_COULEUR]
            n += 1
        if actif and "Autre plante" not in r[13]: r[12] = "Actif"   # relevé automatique : pas de relecture
        k = (r[0], r[4], r[2], r[5], r[7], r[8], r[15], *r[20:23],
             "Déplacé depuis" in r[13])   # doublon (deux déclinaisons identiques) ; ligne déplacée : voir retirer_doublons_arrivee
        if r[4] and k in vus: n += 1; continue
        vus.add(k)
        sortie.append(r)
    corps, nlots = regrouper_lots(sortie[1:])
    venues = {r[0] for r in corps if "Déplacé depuis" in r[13]}
    corps, narr, autres_prix = retirer_doublons_arrivee(corps, lignes_arrivee(chemin, venues), lignes_arrivee(chemin, venues, 1))
    sortie = [sortie[0]] + corps
    n += narr
    n += nlots
    csv.writer(open(chemin, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows(sortie)
    fiche = chemin[:-4] + ".json"
    if os.path.exists(fiche):
        d = json.load(open(fiche, encoding="utf-8"))
        d["nb_lignes"] = len(sortie) - 1
        deplaces = {r[0] for r in sortie[1:] if "Déplacé depuis" in r[13]}
        d["plantes"] = d["plantes"] + sorted(deplaces - set(d["plantes"]))
        json.dump(d, open(fiche, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Variétés corrigées : %d ligne(s) sur %d (dont %d ligne(s) de lot regroupées)" % (n, len(lignes) - 1, nlots))
    if narr: print("Offres déplacées retirées, déjà dans la fiche d'arrivée : %d" % narr)
    for i, lien, p1, p2 in autres_prix:
        print("À vérifier : %s, même offre à deux prix (%s ; dans la fiche : %s) %s" % (i, p1 or "sans prix", p2, lien))
    if a.couleurs_inconnues:
        print("Couleurs à vérifier (absentes de data/couleurs_varietes.csv, nom du vendeur gardé) : "
              + " ; ".join("%s %s (%d)" % (i, v, x) for (i, v), x in a.couleurs_inconnues.most_common()))

if __name__ == "__main__":
    if sys.argv[1] == "--releve":
        corriger_releve(sys.argv[2], "--actif" in sys.argv); sys.exit(0)
    ident = sys.argv[1]; dossier = sys.argv[2] if len(sys.argv) > 2 else None
    a = Analyse(dossier); corr, nouv, compte, n = a.run()
    os.makedirs(os.path.join(RACINE, "corrections"), exist_ok=True)
    base = os.path.join(RACINE, "corrections", ident)
    with open(base + ".tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["ID", "Pépinière", "Lien du produit", "Variété", "Hauteur ou forme", "Action", "Nouvel ID", "Nouvelle plante", "Nouvelle variété", "Nouveau statut", "Notes à ajouter", "Nom latin", "Nouvelle hauteur ou forme", "Retirer « Variété trouvée »", "Raison"])
        for k in sorted(corr): w.writerow(list(k) + corr[k])
    with open(base + "_varietes.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["ID", "Plante", "Nom latin", "Variété", "Vendue aussi sous", "Offres", "Pépinières", "Lien source"])
        for (p, v), d in sorted(nouv.items()):
            autres = sorted({x for x in d["vus"] if x and len(x) <= 30 and cle(x) != cle(v) and cle(v) not in cle(x)} | d["codes"])
            pep = [x for x, _ in d["pep"].most_common()]
            w.writerow([p, a.plantes[p][1], a.latin(p, v), v, " ; ".join(autres), d["n"], ", ".join(pep), d["lien"][pep[0]]])
    with open(base + "_plantes.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["ID", "Nom commun", "Genre", "Espèce", "Famille", "Autres noms", "Synonymes"])
        for i in sorted({v[1] for v in corr.values()} & set(NOUVELLES)): w.writerow([i] + list(NOUVELLES[i]) + list(COMPLEMENTS.get(i, ("", ""))))
    res = ["Offres avec un lien : %d" % n] + ["%s : %d" % kv for kv in sorted(compte.items(), key=lambda x: -x[1])]
    res += ["Lignes à modifier ou supprimer (clés distinctes) : %d" % len(corr), "Variétés absentes de Fiches : %d (sur %d plantes)" % (len(nouv), len({p for p, _ in nouv}))]
    open(base + "_resume.txt", "w", encoding="utf-8").write("\n".join(res) + "\n")
    print("\n".join(res))
