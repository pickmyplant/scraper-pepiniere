"""Adaptateur Pépinière de la Jarine (https://www.pepinieredelajarine.fr, boutique Socleo, producteur local).

Étude du 20/12/2026 : robots.txt autorise les fiches (interdits : /enl/, /scripts/, /files, /dwr/ ... sans effet ici) ;
catalogue = sitemap.xml (environ 915 fiches « <nom>-p<id>.htm »). Pas de nom latin séparé : le titre mêle nom latin,
nom commun, forme et hauteur (« Viburnum Opulus L. 1753, Viorne Obier, plant de 2 ans. 30/70cm »), d'où un
rapprochement par le slug et le titre. Le nom commun doit commencer un des noms du titre, forme et porte-greffe ôtés
(« Pommier Melrose, Quenouille… » n'est pas la massette, dite aussi quenouille) ; la variété est ce qui suit ce nom. Le prix est dans le HTML de la fiche (« Prix de vente : 6.00 € l'unité »).
Le stock n'est pas publié : l'API interne (/stp/eshop/...) exige une session, elle n'est pas utilisée. Une fiche
dont la mention « Produit commandable » est présente est donc relevée « En stock » avec une note.
Livraison : pas de tarif publié, expédition sur devis (minimum 100 € de commande) ; retrait sur place sinon.
"""
import html
import logging
import re
import urllib.parse

import config
from core import matching as M
from core.formatting import Offre, contenant, forme, hauteur, prix_fr
from core.http import ClientPoli, InterditParRobots

log = logging.getLogger("scraper")

NOM = "Pépinière de la Jarine"
MISE_EN_SERVICE = "auto"
PREFIXE = "JAR"  # préfixe des identifiants de relevé (outils/lot.sh)
BASE = "https://www.pepinieredelajarine.fr"
SITEMAP = BASE + "/sitemap.xml"
FICHE = re.compile(r"-p\d+\.htm$")
LOT = re.compile(r"^(?:lot|pack|collection)\b|\blot de\b", re.I)

# Fin du nom dans le titre : forme de l'arbre, porte-greffe, âge, taille ou conditionnement (« Pommier Melrose,
# Quenouille sur porte-greffe M9 »). « Quenouille » est aussi un nom de la massette, « Poirier de Chine » un porte-greffe.
FIN_NOM = re.compile(r"(?i)[\s,(—-]*(?:\b(?:scion|gobelet|baliveau|quenouille|(?:haute|demi|basse)[- ]?tiges?|porte[- ]greffe|"
                     r"greffée?|sur (?:porte|franc|m ?\d|mm ?\d|gf)|issue? de|division de|touffe|la canne|les \d+ plants|"
                     r"(?:petit |grand |jeune )?plants?\b|contener|conteneur|godet|pot|motte|rn|p[bce]|diam[eè]tre)\b|"
                     r"[<>]?\s*\d+(?:[.,]\d+)?\s*(?:[-/à ]\s*\d+\s*)?(?:cm|m|l|cc|ans?)\b).*$")
AUTEUR = re.compile(r"(?:,?\s*\b(?:L|Mill|Thunb)\.|,?\s*\b1[78]\d\d\b)+")   # « Sorbus Domestica L.1753 », « Thunb., 1884 »
# Mots qui suivent le nom commun sans nommer une variété
PAS_VARIETE = re.compile(r"(?i)^(?:commune?s?|sauvages?|vraie?|ordinaire|rouges?|blanc(?:he)?s?|noire?s?|jaunes?|roses?|violet(?:te)?s?|pourpres?)$")
# Nom commun d'une plante de la BDD qui désigne autre chose sur ce site (« Pommier Cannelle blanche », une pomme ;
# « Poivrier du Sichuan », Zanthoxylum) : le nom latin est exigé
NOMS_AMBIGUS = {"pommier cannelle", "poivrier"}


def _nom(titre):
    """Titre sans forme, porte-greffe ni taille : « Nashi Seri, Scion sur porte-greffe Poirier de Chine » -> « Nashi Seri »."""
    nom = AUTEUR.sub("", FIN_NOM.sub("", titre)).strip(" ,.-–—")
    # « Cerisier Griotte de Montmorency » est un griottier ; « Bigarreau Jaboulay », un cerisier
    nom = re.sub(r"(?i)^cerisier (?=griott)", "", nom)
    return re.sub(r"(?i)^(?=bigarreau\b)", "Cerisier ", nom)


def _greffe_multiple(titre):
    """« Pommier 3 variétés anciennes : Double Rose, Court Pendu, Reinette d'Armorique, Gobelet sur Franc » -> (3, « Double
    Rose, Court Pendu, Reinette d'Armorique ») : un seul arbre, gardé et signalé (décision du propriétaire, 22/12/2026)."""
    m = re.search(r"(?i)\b(\d+) vari[ée]t[ée]s(?: anciennes)?\s*:?\s*(.+)$", _nom(titre))
    return (int(m.group(1)), re.sub(r"\s*/\s*", " / ", m.group(2)).strip(" ,.:")) if m else (0, "")


def _morceaux(nom):
    """« Ribes Uva Crispa, Groseillier à maquereau » -> les deux noms."""
    return [m.strip(" .") for m in re.split(r"\s*,\s*|\s+[-–—]\s+", nom) if m.strip(" .")]


def _apres_nom(morceau, noms):
    """Ce qui suit le nom de la plante quand le morceau commence par lui (« Framboisier Paris » -> « Paris »), sinon None."""
    for n in sorted(noms, key=len, reverse=True):
        mn, nn = M.norm(morceau), M.norm(n)
        if nn and mn == nn:
            return ""
        if nn and mn.startswith(nn + " "):
            # texte d'origine (« Mignonnette d'Herbassy » garde son apostrophe)
            suite = mn[len(nn) + 1:]
            return next((morceau[i:] for i in range(1, len(morceau)) if not morceau[i - 1].isalnum()
                         and morceau[i].isalnum() and M.norm(morceau[i:]) == suite), suite)
    return None


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x or ""))).replace("\xa0", " ").strip()


def _format(titre):
    """Contenant, hauteur et forme depuis le titre (« plant de 2 ans. 30/70cm », « pot 30-60cm », « godet »)."""
    cont = contenant(titre)
    m = re.search(r"(?i)\bpot\s*(?:de\s*)?([\d.,]+)\s*(?:l|litres?)\b", titre)
    if m and not cont.startswith("Pot "):
        cont = f"Pot {m.group(1).replace('.', ',')} L"
    if not cont:
        m = re.search(r"(?i)\bcontener\s*([\d.,]*\d)\s*l\b", titre)   # « Olivier Frantoio, Contener 3L. »
        cont = f"Pot {m.group(1).replace('.', ',')} L" if m else ""
    if not cont and re.search(r"\bRN\b", titre):   # « Populus Tremula, Peuplier tremble, RN »
        cont = "Racines nues"
    if not cont and re.search(r"(?i)\bgodet\b", titre):
        cont = "Godet"
    if not cont and re.search(r"(?i)\bpot\b|\bpb\b", titre):
        cont = "Pot"
    h = hauteur(titre)
    if not h:
        m = re.search(r"(?i)(\d+)\s*[-/à]\s*(\d+)\s*cm\b", titre)
        if m:
            h = f"{m.group(1)}-{m.group(2)} cm"
        else:
            m = re.search(r"(?i)\b(\d{2,3})\s*cm\b", titre)
            h = f"{m.group(1)} cm" if m else ""
    if not cont:
        # Les plants à racines nues (scion, baliveau, gobelet, plant de N ans) sont la vente de cette pépinière
        if re.search(r"(?i)scion|baliveau|gobelet|plant de|jeune plant|haute? tige|bouture|racines? nues?", titre):
            cont = "Racines nues"
    f = forme(titre) or ("Quenouille" if re.search(r"(?i),\s*quenouille\b", titre) else "")
    return cont, h, f


class Adaptateur:
    def __init__(self):
        dmin, dmax = config.DELAIS_PAR_SITE.get("pepinieredelajarine", (None, None))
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
                if not FICHE.search(url):
                    continue
                slug = urllib.parse.unquote(url.rsplit("/", 1)[-1])
                slug = re.sub(r"-p\d+\.htm$", "", slug)
                self.catalogue.append({"url": url, "titre": slug.replace("-", " ")})
            log.info("Pépinière de la Jarine : %d fiches dans le sitemap", len(self.catalogue))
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
            m = re.search(r'<p class="detail-info-prix">(.*?)</p>', t, re.S)
            prix = None
            if m:
                pm = re.search(r"([\d]+[.,]\d{2})\s*(?:&nbsp;|\s)*€", html.unescape(m.group(1)).replace("\xa0", " ")
                               .replace("&nbsp;", " "))
                if pm:
                    prix = pm.group(1).replace(",", ".")
            tm = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            if not tm:
                tm = re.search(r"<title>(.*?)</title>", t, re.S)
            titre = _texte(tm.group(1)) if tm else ""
            dm = re.search(r'class="produit-info-complement">(.*?)<script', t, re.S)
            self.fiches[url] = {
                "titre": titre,
                "prix": prix,
                "unite": _texte(m.group(1)) if m else "",
                "commandable": "Produit commandable" in t,
                "description": _texte(dm.group(1))[:1500] if dm else "",
            }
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

    @staticmethod
    def _autre_plante(plante, morceaux):
        """Nom latin d'une autre plante de la BDD en tête d'un des noms du titre (« Poivrier du Sichuan, Zanthoxylum
        piperitum » n'est pas Piper nigrum ; « Malus sylvestris, Pommier Sauvage » a sa propre fiche), sinon None."""
        genres = {M.norm(n).split()[0] for n in M.noms_latins(plante) if M.norm(n)}
        noms = {M.norm(n).split()[0] for n in [plante.nom_commun] + plante.autres_noms if M.norm(n)}
        soeurs = M.especes_bdd().get(M.norm(plante.genre), {})
        for m in morceaux:
            mots = M.norm(m).split()
            if len(mots) > 1 and mots[1] in soeurs and soeurs[mots[1]][0] != plante.id:
                return " ".join(mots[:2])   # « Eleagnus angustifolia » (genre mal écrit) n'est pas l'éléagnus d'Ebbinge
            especes = M.especes_bdd().get(mots[0]) if mots else None
            if not especes or mots[0] in noms or len(mots) < 2:
                continue
            if mots[0] not in genres or (mots[1] in especes and especes[mots[1]][0] != plante.id):
                return " ".join(mots[:2])
        return None

    def _variete(self, plante, titre, noms):
        """Variété écrite dans le titre : connue de Fiches, sinon ce qui suit le nom latin ou le nom commun
        (« Framboisier Paris, la canne », « Pommier Melrose, Quenouille… ») ; vide = espèce type."""
        nom = _nom(titre)
        n, reunies = _greffe_multiple(titre)
        if n:
            return reunies, False
        v = M.variete_fiches(plante, nom)
        if v:
            return v, True
        for liste in (M.noms_latins(plante), noms):
            for morceau in _morceaux(nom):
                reste = _apres_nom(morceau, liste)
                if reste is None:
                    continue
                if re.match(r"(?i)(?:sans|avec) épines?$", reste):   # « Mûre sans épine, Triple Crown, ronce fruitière »
                    reste = re.sub(r"(?i)^variété\s+", "", (_morceaux(nom) + ["", ""])[_morceaux(nom).index(morceau) + 1])
                reste = re.sub(r"\([^)]*\)?", " ", reste)
                reste = re.sub(r"\s+", " ", reste).strip(" '\"‘’.:")
                especes = {M.norm(n).split(" ", 1)[-1] for n in M.noms_latins(plante)}
                if any(M._distance(M.norm(reste), e) <= 2 for e in especes):   # « Groseillier à maquereau Uva crispa »
                    return "", True
                if not reste or PAS_VARIETE.match(reste) or any(M.contient(M.norm(reste), n) for n in noms):
                    return "", True
                return reste, False
        return "", True

    def _analyser(self, plante, url, d, aujourdhui):
        titre = d["titre"] or url
        noms = sorted({n for n in [plante.nom_commun] + plante.autres_noms if n}, key=len, reverse=True)
        tn = M.norm(titre)
        par_latin = M.latin_sur_fiche(plante, [titre, url.rsplit("/", 1)[-1].replace("-", " ")], url=url, titre=titre)
        morceaux = _morceaux(_nom(titre))
        if par_latin and not M.latin_sur_fiche(plante, [_nom(titre), url.rsplit("/", 1)[-1].replace("-", " ")
                                                         if titre == url else ""], url=url, titre=titre):
            par_latin = False   # nom latin cité seulement comme porte-greffe
        if not par_latin:
            # Le nom commun doit commencer un des noms du titre (22/12/2026) : « Pommier Melrose, Quenouille… » était
            # rangé sous la massette (« Quenouille »), « Pommier Winter Banana » sous le bananier (« Banana »)
            communs = [n for n in noms if M.norm(n) not in NOMS_AMBIGUS]
            if not any(_apres_nom(m, communs) is not None for m in morceaux):
                return [], [(url, f"Nom « {titre} » sans le nom commun de {plante.nom_latin} : non relevé")]
            autre = self._autre_plante(plante, morceaux)
            if autre:
                return [], [(url, f"Autre plante (« {titre} » : {autre}) : non relevé")]
        if LOT.search(titre) or M.est_melange(titre):
            return [], [(url, f"Lot ou mélange (« {titre} ») : aucun prix relevé")]
        if M.autre_espece(plante, titre):
            return [], [(url, f"Autre espèce citée sur la fiche « {titre} » : non relevé")]
        if not d["prix"]:
            return [], [(url, f"Prix introuvable sur la fiche « {titre} »")]
        notes = [] if par_latin else ["Nom latin absent du titre ; rapproché par le nom commun"]
        notes.append("Stock non publié (fiche commandable)")
        variete, connue = self._variete(plante, titre, noms)
        n_var = _greffe_multiple(titre)[0]
        if n_var:
            notes.append(f"Un seul arbre greffé de {n_var} variétés")
        if variete and not connue:
            notes.append(f"Variété trouvée : {variete} (absente de l'onglet Fiches)")
        m = re.search(r"(?i)\b(\d+)\s*ans?\b", titre)
        if m:
            notes.append(f"Plant de {m.group(1)} an{'s' if int(m.group(1)) > 1 else ''}")
        m = re.search(r"(?i)\bles (\d+) plants\b", titre)   # « Fraisier d'antan, Les 6 plants. » : prix des six
        if m:
            notes.append(f"lot de {m.group(1)}")
        nom_latin = f"{plante.nom_latin} '{variete}'" if variete else plante.nom_latin
        cont, h, f = _format(titre)
        if not cont:
            notes.append(f"Format : « {titre} »")
        if f and h:
            notes.append(f"Forme : {f}")
        if not re.search(r"(?i)l'unité", d["unite"]):
            notes.append(f"Prix : « {d['unite']} »")
        o = Offre(plante.id, plante.nom_commun, variete or "Espèce type", NOM, url, prix_fr(d["prix"]), "EUR",
                  cont, "En stock" if d["commandable"] else "Rupture", "", aujourdhui, "", "À vérifier",
                  " ; ".join(notes), nom_latin, h or f or "")
        return [o], []
