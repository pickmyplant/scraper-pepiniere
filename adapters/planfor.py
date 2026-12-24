"""Adaptateur Planfor (https://www.planfor.fr).

Méthode : recherche du site en GET (autorisée par robots.txt) pour trouver les fiches,
puis JSON-LD schema.org Product de chaque fiche. Une fiche peut regrouper plusieurs espèces ou
variétés : espèce et variété (entre guillemets) sont lues offre par offre, le titre de la page ne sert qu'à défaut.
"""
import html
import json
import logging
import re
from urllib.parse import quote_plus, urljoin

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, noter_references, prix_fr, repartis, taille_contenant
from core.http import ClientPoli, InterditParRobots
from core.recherches import Varietes

log = logging.getLogger("scraper")

NOM = "Planfor"
PREFIXE = "PLF"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.planfor.fr"
RECHERCHE = BASE + "/index.php?action=formulaire_recherche&motclef={q}&page=1"
# Début de la partie « format » dans le nom d'une offre
DEBUT_FORMAT = re.compile(r"(Photos? disponibles?|Jeune plant|Plante en |Plant |Plants |Lot de|Excellent|(?:Demi|Haute)-[Tt]ige en |Semis en |Sachet de |"
                          r"Livraison|Racines? nues?|Godet|Motte)")
ORIGINE = re.compile(r"\s*-?\s*Cultivé en France\b", re.I)   # mention après le nom, pas une variété
# Noms de variété trop génériques pour une recherche (ils ramènent des dizaines de produits sans rapport)
VARIETES_GENERIQUES = {"alba", "rosea", "rubra", "lutea", "variegata", "nana", "compacta", "pendula", "aurea",
                       "purpurea", "plena", "flore pleno", "pink", "white", "red", "blue", "yellow", "mix",
                       "melange", "dwarf"}
PROMO = re.compile(r"Offre exceptionnelle\s*-\s*(\d+)\s*%\s*", re.I)


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _decoller(t):
    """« litresHauteur » -> « litres Hauteur » ; « PlenifloraPhoto » -> « Pleniflora Photo »."""
    return re.sub(r"([a-zàâçéèêëîïôûù.)'])([A-ZÉ])", r"\1 \2", t)


# Formes taillées sans contenant ni taille : la ligne est gardée, la forme notée (décision du 08/11/2026)
FORMES_SPECIALES = [("nuage", "Nuage"), ("specimen", "Spécimen")]



# Kits et collections de plantes ou de variétés différentes, écartés (décision du propriétaire, 22/12/2026) : le prix
# n'est celui d'aucune des plantes. « Lot de 20 plants » d'une même variété et « Collection Prêt à offrir Bébé Olivier »
# (une plante dans un pochon) sont gardés. Un mélange de coloris (« Crocus … en mélange ») est écarté par run.py (M.est_ecarte).
GROUPE = re.compile(r"^\s*(?:kits?|packs?|collections?(?! prêt à offrir)|assortiments?|duos?|trios?)\b", re.I)


# Nom latin mal appliqué par le site -> nom juste. « Salix alba 'Tristis' » désigne Salix × sepulcralis (RHS,
# https://www.rhs.org.uk/plants/81798/x/details ; décision du propriétaire, 22/12/2026) : saule pleureur doré, pas saule blanc.
LATIN_MAL_APPLIQUE = [(re.compile(r"\bSalix alba '?tristis\b'?", re.I), "Salix sepulcralis Tristis")]


def _latin_juste(t):
    for motif, juste in LATIN_MAL_APPLIQUE:
        t = motif.sub(juste, t)
    return t


def _especes_citees(genre, libelle):
    """Épithètes d'espèce écrites dans le nom d'une offre, entre parenthèses ou après un tiret : « Saule pleureur (Salix
    babylonica) » -> {babylonica} ; « Paulownia ' Minfast' - Paulownia fortunei » -> {fortunei}."""
    return set(re.findall(rf"[(\-–]\s*{re.escape(genre)}\s+(?:[x×]\s*)?([a-zë-]{{4,}})", libelle)) if genre else set()


def _contenant(fmt, libelle):
    """« godet de 1 litre » -> « Godet 1 L » (le « jeune plant en godet » de la même page est plus petit et moins cher) ;
    « micromotte » ≠ « motte » ; plante vendue dans un pochon cadeau (« Prêt à offrir »)."""
    cont = contenant(fmt)
    m = re.search(r"godet de ([\d.,]+)\s*litres?\b", fmt, re.I)
    if m:
        cont = f"Godet {m.group(1).replace('.', ',')} L"
    if re.search(r"micro-?motte", fmt, re.I):
        cont = "Micromotte"
    if cont and re.search(r"prêt à offrir|\bpochon\b", libelle, re.I):
        cont += " en pochon cadeau"
    return cont


def _variete_utile(nom):
    """Nom de variété assez précis pour le moteur de recherche (« Alba », « Rubra » trouveraient n'importe quoi)."""
    n = M.norm(nom)
    return n not in M.VARIETES_IGNOREES and n not in VARIETES_GENERIQUES and len(n) >= 4


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("planfor", (None, None))
        self.http = ClientPoli(BASE, dmin, dmax)
        self.pages = {}
        self.varietes = Varietes(PREFIXE)
        self.incompletes = {}   # plante jamais vendue ici -> nombre de variétés non cherchées

    # ---------- recherche ----------
    def _chercher(self, terme):
        url = RECHERCHE.format(q=quote_plus(terme))
        r = self.http.get(url)
        if "/achat," in r.url:  # un seul résultat : le site redirige vers la fiche
            self.pages[r.url] = r.text
            return [r.url]
        t = r.text
        i = t.find("référence(s)")
        if i < 0:
            return []
        liens = re.findall(r"href=['\"]((?:https://www\.planfor\.fr/)?achat,[^'\"#]+)['\"]", t[i:])
        vus, res = set(), []
        for l in liens:
            u = urljoin(BASE + "/", l)
            if u not in vus:
                vus.add(u)
                res.append(u)
        log.info("Recherche « %s » : %d fiche(s)", terme, len(res))
        return res

    def candidats(self, plante):
        espece = re.sub(r"[×x]\s+", "", plante.espece).strip()
        res = []

        def ajouter(liste):
            for u in liste:
                if u not in res:
                    res.append(u)

        # Le moteur de Planfor trouve mal les recherches à deux mots (« Erythrina crista-galli » : 0),
        # mais un seul mot (« Erythrina ») suffit : d'où la recherche par genre seul.
        # Le nom latin est de toute façon vérifié sur chaque fiche.
        ajouter(self._chercher(f"{plante.genre} {espece}"))
        if not res:  # synonymes latins de la BDD (ex. Solanum rantonnetii pour Lycianthes rantonnetii)
            for syn in plante.synonymes_latins[:2]:
                ajouter(self._chercher(re.sub(r"[×x]\s+", "", syn).strip()))
        if not res:
            ajouter(self._chercher(plante.genre))
        if not res:
            for n in [plante.nom_commun] + plante.autres_noms[:2]:
                ajouter(self._chercher(n))
        if not res:
            noms, sautees, vendue = self.varietes.a_chercher(plante, _variete_utile)
            for n in noms:
                ajouter(self._chercher(n))
            if sautees and not vendue:
                self.incompletes[plante.id] = sautees
        return res[: config.MAX_FICHES_PAR_PLANTE]

    # ---------- fiche ----------
    def _page(self, url):
        if url not in self.pages:
            self.pages[url] = self.http.get(url).text
        return self.pages[url]

    @staticmethod
    def _produit(page):
        for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
            try:
                d = json.loads(b)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("@type") == "Product":
                return d
        return None

    def releve(self, plante, aujourdhui):
        offres, anomalies = [], []
        for url in self.candidats(plante):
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
            o, a = self._analyser(plante, url, page, aujourdhui)
            offres += o
            anomalies += a
        sautees = self.incompletes.get(plante.id)
        if not offres and sautees:   # jamais vendue ici et variétés pas toutes cherchées : pas de ligne « Non trouvé », qui serait fausse
            anomalies.append(("", f"Recherche limitée : {sautees} variété(s) non cherchée(s), plante non déclarée « Non trouvé »"))
        elif not offres:
            offres.append(Offre(plante.id, plante.nom_commun, "", NOM, "", "", "EUR", "", "", "",
                                aujourdhui, "", "À vérifier", "Non trouvé", plante.nom_latin, ""))
        return offres, anomalies

    def _variete(self, plante, libelle, latin_h1):
        """(variété, connue_dans_Fiches) pour une offre ; variété vide = espèce type."""
        # Variété citée par l'offre (« Asiminier trilobé ' Overleese' ») : elle passe avant le titre de la page, qui en
        # regroupe plusieurs (22/12/2026 : deux variétés, deux prix, relevées toutes deux « Espèce type »)
        cite = M.cultivar_cite(libelle)
        if cite:
            v = M.variete_fiches(plante, libelle)  # « ' Endless Summer' The Bride » : nom complet connu de Fiches
            noms = [M.norm(n) for x in plante.varietes if x.nom == v for n in [x.nom] + x.synonymes]
            if v and any(M.contient(n, cite) and M.contient(M.norm(libelle), n) for n in noms):
                return v, True
            v = M.variete_fiches(plante, cite)
            return (v, True) if v else (cite, False)
        # L'offre d'abord (une fiche peut regrouper plusieurs variétés), le titre de la page ensuite
        for texte in (libelle, latin_h1):
            v = M.variete_fiches(plante, texte)
            if v:
                return v, True
            for n in M.noms_latins(plante):
                reste = M._apres(texte, n)
                if reste is not None:
                    reste = re.sub(r"^\(|\)$", "", reste)
                    reste = re.sub(r"\s+\d+$", "", reste).strip(" '\"‘’()")
                    if reste:
                        return reste, False
                    break
        return "", True

    def _analyser(self, plante, url, page, aujourdhui):
        p = self._produit(page)
        h1 = _latin_juste(" ".join(_texte(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S)))
        latin_h1 = h1.split("/", 1)[1].strip() if "/" in h1 else ""
        if not p:
            # Fiche sans offre en vente (ni données produit ni bouton panier) : produit indisponible
            approche = None if M.latin_sur_fiche(plante, [h1], url=url, titre=h1) else M.latin_approche(plante, [h1])
            if M.latin_sur_fiche(plante, [h1], url=url, titre=h1) or approche:
                var, connue = self._variete(plante, "", latin_h1)
                notes = ["Aucune offre en vente sur la fiche (produit indisponible)"]
                if approche:
                    notes.insert(0, f"Nom latin écrit « {approche} » sur la fiche")
                if var and not connue:
                    notes.append(f"Variété trouvée : {var} (absente de l'onglet Fiches)")
                nl = f"{plante.nom_latin} '{var}'" if var else plante.nom_latin
                return [Offre(plante.id, plante.nom_commun, var or "Espèce type", NOM, url, "", "EUR", "",
                              "Rupture", "", aujourdhui, "", "À vérifier", " ; ".join(notes), nl, "")], []
            return [], [(url, f"Pas de données produit (JSON-LD) et nom latin non vérifié (« {h1} »)")]
        nom = _latin_juste(_texte(p.get("name")))
        if GROUPE.search(nom) or GROUPE.search(h1):
            return [], [(url, f"Groupe de plantes différentes (« {h1 or nom} ») : aucun prix relevé")]
        desc = _latin_juste(_texte(p.get("description")))
        textes = [nom, h1, desc]
        notes_page = []
        approche = None if M.latin_sur_fiche(plante, textes, url=url, titre=h1) else M.latin_approche(plante, textes)
        equiv = M.equivalence_utilisee(plante, textes)
        if equiv:
            notes_page.append(f"Nom latin écrit « {equiv} » sur la fiche (équivalence validée)")
        if approche:
            notes_page.append(f"Nom latin écrit « {approche} » sur la fiche")
        elif not M.latin_sur_fiche(plante, textes, url=url, titre=h1):
            var = M.variete_fiches(plante, h1)
            if M.contient(M.norm(" ".join(textes)), plante.genre) and var:
                notes_page.append(f"Espèce absente de la fiche (genre {plante.genre} seul) ; "
                                  f"rapproché par la variété {var} de l'onglet Fiches")
            else:
                return [], [(url, f"Nom latin {plante.nom_latin} absent de la fiche « {h1 or nom} » : aucun prix relevé")]
        if M.est_melange(nom):
            notes_page.append(f"Lot/mélange de la même espèce (« {nom} »)")

        # Page de plusieurs espèces (« Saule pleureur » : Salix babylonica, Salix sepulcralis) : chaque offre va à la sienne
        noms_offres = [_latin_juste(_decoller(_texte(of.get("name")))) for of in p.get("offers") or []]
        de_la_plante = [bool(M.latin_sur_fiche(plante, [n]) or M.latin_approche(plante, [n])) for n in noms_offres]
        autres = [not ok and bool(_especes_citees(plante.genre, n)) for ok, n in zip(de_la_plante, noms_offres)]
        plusieurs = any(de_la_plante) and any(autres)
        ecartees = []

        lignes = []
        for i, of in enumerate(p.get("offers") or []):
            brut = noms_offres[i]
            if plusieurs and autres[i]:
                ecartees.append((url, f"Autre espèce (« {brut[:120]} ») : non relevé"))
                continue
            notes = list(notes_page)
            m = PROMO.search(brut)
            if m:
                notes.append(f"Offre exceptionnelle -{m.group(1)} % (prix avant promotion non affiché sur le site)")
                brut = PROMO.sub("", brut)
            cut = DEBUT_FORMAT.search(brut)
            if GROUPE.search(brut):
                ecartees.append((url, f"Groupe de plantes différentes (« {brut[:120]} ») : aucun prix relevé"))
                continue
            libelle = brut[: cut.start()].strip(" -") if cut else brut
            fmt = brut[cut.start():] if cut else ""
            libelle = ORIGINE.sub("", libelle).strip(" -")
            # le titre d'une page de plusieurs espèces nomme aussi les autres : il ne donne pas la variété
            variete, connue = self._variete(plante, libelle, "" if plusieurs else latin_h1)
            # Formes taillées (nuage, spécimen) : forme notée dans Notes et Hauteur ou forme, pas une variété
            forme_sp = next((f for mot, f in FORMES_SPECIALES if mot in M.norm(f"{h1} {brut}")), "")
            if forme_sp and variete and not connue and any(mot in M.norm(variete) for mot, _ in FORMES_SPECIALES):
                variete = ""
            numero = re.search(r"\bN°\s*(\d+)", brut) if forme_sp else None
            if numero:  # sujets uniques, chacun à son prix : « Olivier specimen - N°2210 »
                forme_sp = f"{forme_sp}, n° {numero.group(1)}"
            if variete and not connue:
                notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
            cont = _contenant(fmt, libelle)
            sachet = re.search(r"\bSachet de [\d.,]+ \w+", fmt)
            if sachet:  # « Basilic Cannelle Semis en Mars/Avril … Sachet de 2 grammes. »
                notes.append(sachet.group(0))
                if not variete and M.norm(libelle) not in {M.norm(n) for n in plante.autres_noms}:
                    reste = M._apres(libelle, plante.nom_commun)
                    if reste:
                        variete, connue = reste, False
            h, f = hauteur(fmt), forme(fmt)
            if h and f:
                notes.append(f"Forme : {f}")
            n_lot = re.search(r"Lot de (\d+)\b", brut)
            if n_lot and int(n_lot.group(1)) > 1:   # « Fraisier Gariguette Lot de 20 plants » : prix des vingt
                notes.append(f"lot de {n_lot.group(1)}")
            age = re.search(r"âgé de (\d+) ans?", fmt)
            if age:
                notes.append(f"Plant de {age.group(1)} ans")
            if "transporteur" in fmt.lower():
                notes.append("Livraison par transporteur sur rendez-vous")
            if not cont and forme_sp:
                notes.append(f"Forme {forme_sp.lower()} (fiche « {h1 or nom} », {brut})")
            elif not cont:
                notes.append(f"Format non reconnu : « {fmt or brut} »")
            dispo = "En stock" if str(of.get("availability", "")).endswith("InStock") else "Rupture"
            nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
            o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(of.get("price")),
                      "EUR", cont, dispo, "", aujourdhui, "", "À vérifier", " ; ".join(notes), nom_latin,
                      h or f or forme_sp)
            o.tri = taille_contenant(cont) * 1000 + float(of.get("price") or 0)
            o.sku = str(of.get("sku") or "").strip()
            lignes.append(o)

        if not lignes:
            return [], ecartees + [(url, "Aucune offre dans les données produit")]
        noter_references(lignes)  # une page, plusieurs produits ou tailles que rien ne distingue : la référence (SKU)
        en_stock = [o for o in lignes if o.disponibilite == "En stock"]
        if not en_stock:
            o = lignes[0]
            return [Offre(plante.id, plante.nom_commun, o.variete, NOM, url, "", "EUR", "", "Rupture", "",
                          aujourdhui, "", "À vérifier", " ; ".join(notes_page + ["Aucun format en stock"]),
                          o.nom_latin, "")], ecartees
        garde, coupe = repartis(en_stock, config.MAX_LIGNES_PAR_PRODUIT)
        garde.sort(key=lambda o: o.tri)
        if coupe:
            garde[-1].notes = " ; ".join(x for x in [garde[-1].notes, "autres formats disponibles"] if x)
        return garde, ecartees
