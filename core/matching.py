"""Rapprochement plante / produit par nom latin et variétés de l'onglet Fiches."""
import re
import unicodedata

VARIETES_IGNOREES = {"espece type", "autres varietes"}
MOTS_MELANGE = ("collection", "duo", "trio", "kit", "melange", "assortiment", "mix")


def norm(texte):
    """Minuscules, sans accents ni ponctuation ; le signe hybride (× ou x isolé) est retiré."""
    t = unicodedata.normalize("NFKD", (texte or "").lower()).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    t = re.sub(r"(^| )x(?= )", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def contient(texte_norm, motif):
    m = norm(motif)
    return bool(m) and re.search(rf"(^| ){re.escape(m)}( |$)", texte_norm) is not None


def noms_latins(plante):
    """Nom accepté + synonymes latins de la BDD + équivalences validées (data/equivalences_latin.csv)."""
    return [plante.nom_latin] + plante.synonymes_latins + list(getattr(plante, "equivalences_latin", []))


def equivalence_utilisee(plante, textes):
    """Équivalence validée trouvée sur la fiche alors que les noms de la BDD n'y sont pas (sinon None)."""
    tn = norm(" ".join(textes))
    if any(contient(tn, n) for n in [plante.nom_latin] + plante.synonymes_latins):
        return None
    for n in getattr(plante, "equivalences_latin", []):
        if contient(tn, n):
            return n
    return None


# Mots qui suivent parfois le genre sans être une autre espèce (botanique, français, anglais)
_PAS_UNE_ESPECE = set("""var subsp ssp cv hybride hybrides hybrid hybrida pour avec sans dans nain naine type variete
varietes groupe group arbre arbuste plante plantes demi blanc blanche rouge rose jaune pourpre panache panachee violet
orange mauve white pink yellow purple golden gold silver green black blue glorieux superbe commun commune japon chine
fleur fleurs double simple grand grande petit petite tige touffe boule multi ramifie bonsai topiaire html
fenouil japonais japonaise odeur feuilles feuille tropical tropicale garden magical little hortense communis
collection serie series""".split())


_ESPECES = None


def especes_bdd():
    """Espèces de toute la BDD (data/especes_bdd.csv, écrit par outils/extraire_lot.py) :
    genre -> {épithète: (ID, {noms de variétés normalisés, synonymes compris})} (10/12/2026)."""
    global _ESPECES
    if _ESPECES is None:
        import csv
        import os
        chemin = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "especes_bdd.csv")
        _ESPECES = {}
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8", newline="") as f:
                for r in csv.DictReader(f):
                    g, e = norm(r.get("Genre")), norm(r.get("Espèce")).split()
                    if g and e and e[0] not in ("hybrides", "hybride", "groupe") and r.get("ID", "").strip():
                        noms = {norm(v) for v in (r.get("Variétés") or "").split("|") if norm(v)}
                        _ESPECES.setdefault(g, {}).setdefault(e[0], (r["ID"].strip(), noms))
    return _ESPECES


_NOMS = None


def noms_bdd():
    """[(ID, nom latin normalisé, nom commun ou autre nom normalisé)] de toute la BDD (colonne « Noms » de data/especes_bdd.csv)."""
    global _NOMS
    if _NOMS is None:
        import csv
        import os
        chemin = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "especes_bdd.csv")
        _NOMS = []
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8", newline="") as f:
                _NOMS = [(r["ID"].strip(), norm(f"{r['Genre']} {r['Espèce']}"), norm(n)) for r in csv.DictReader(f)
                         for n in (r.get("Noms") or "").split("|") if norm(n)]
    return _NOMS


# Titres où le nom long d'une autre fiche est en fait une variété de la plante (31/12/2026) : « Pommier Cannelle Blanche » est une
# pomme, pas un pommier cannelle (Annona) ; « Rhubarbe Géante 'Victoria' » est une rhubarbe, pas un Gunnera.
_VARIETE_HOMONYME = {"P470": re.compile(r"\bpommier cannelle (?:verte|blanche)\b"), "P1122": re.compile(r"\brhubarbe geante victoria\b")}


def nom_d_une_autre_fiche(plante, titre):
    """ID d'une autre fiche dont un nom plus long, écrit dans le titre, contient chacun des noms de la plante qui y sont :
    « Citron caviar » n'est pas un citron, « Cognassier du Japon … Citron du Nord » non plus (26/12/2026). Sinon None.
    Une fiche de la même espèce ne compte pas."""
    tn = f" {norm(titre)} "
    miens = [m for m in (norm(n) for n in [plante.nom_commun] + plante.autres_noms) if m and f" {m} " in tn]
    if not miens or plante.id in _VARIETE_HOMONYME and _VARIETE_HOMONYME[plante.id].search(tn):
        return None
    longs = [(pid, n) for pid, latin, n in noms_bdd()
             if pid != plante.id and latin != norm(plante.nom_latin) and f" {n} " in tn]
    trouves = [next((pid for pid, n in longs if n != m and f" {m} " in f" {n} "), None) for m in miens]
    return trouves[0] if all(trouves) else None


# Noms français en tête de titre qui disent le genre (22/12/2026) : « Pommier Winter Banana » n'est pas un bananier.
# Seulement des noms sûrs ; « Vigne vierge », « Olivier de Bohême »… passent par le nom commun entier de leur fiche.
_GENRE_DU_NOM = {nom: genre for genre, noms in {
    "malus": "pommier pommiers", "pyrus": "poirier poiriers", "cydonia": "cognassier",
    "prunus": "pecher pechers nectarinier brugnonier abricotier prunier pruniers cerisier cerisiers bigarreautier "
              "griottier amandier mirabellier quetschier",
    "ribes": "groseillier groseilliers cassissier cassis", "rubus": "framboisier framboisiers",
    "fragaria": "fraisier fraisiers", "vitis": "vigne vignes", "olea": "olivier oliviers", "ficus": "figuier figuiers",
    "juglans": "noyer noyers", "corylus": "noisetier noisetiers", "castanea": "chataignier", "lactuca": "laitue laitues",
    "spinacia": "epinard epinards", "zea": "mais", "rheum": "rhubarbe", "ocimum": "basilic", "apium": "celeri",
}.items() for nom in noms.split()}
# … mais « Vigne vierge », « Laitue d'eau », « Cognassier du Japon », « Olivier de Bohême », « Prunier du Natal »,
# « Fraisier stérile » sont d'autres genres : nom composé = on ne conclut pas (sauf « pêcher de vigne »).
_NOM_COMPOSE = re.compile(r"^[a-z]+ (?:(?:de|du|des|d|a|au|aux|en) (?!vigne)|(?:vierge|sterile|japon|japonais|boheme|chocolat|kiwi|"
                          r"arbre|odorant|epineux|cannelle|melon|cerise|rose|chine|indes|barbarie|pecan)(?: |$))")


def autre_genre(plante, titre):
    """Genre latin d'une autre plante quand le titre commence par son nom français (« Pommier Winter Banana » pour Musa),
    sinon None. Rien si un nom latin ou le genre de la plante est cité, ni si le titre commence par un nom commun
    de la plante (« Rhubarbe géante ») ou par un nom composé (« Vigne vierge », « Figuier de Barbarie »)."""
    tn = re.sub(r"^(?:(?:\d+|jeunes?|plants?|pieds?|graines?|semences?|de|d|bio) )+", "", norm(titre))
    genre = _GENRE_DU_NOM.get(tn.split(" ", 1)[0])
    if not genre or genre == norm(plante.genre) or _NOM_COMPOSE.match(tn):
        return None
    if contient(tn, plante.genre) or any(contient(tn, n) for n in noms_latins(plante)):
        return None
    if any(re.match(rf"{re.escape(norm(n))}( |$)", tn) for n in [plante.nom_commun] + plante.autres_noms if norm(n)):
        return None
    return genre


_VARIETES_PAR_GENRE = None


def varietes_par_genre():
    """genre -> [(ID, nom de variété ou synonyme normalisé)] de toute la BDD, hybrides compris (data/especes_bdd.csv)."""
    global _VARIETES_PAR_GENRE
    if _VARIETES_PAR_GENRE is None:
        import csv
        import os
        chemin = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "especes_bdd.csv")
        _VARIETES_PAR_GENRE = {}
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8", newline="") as f:
                for r in csv.DictReader(f):
                    _VARIETES_PAR_GENRE.setdefault(norm(r.get("Genre")), []).extend(
                        (r["ID"].strip(), norm(v)) for v in (r.get("Variétés") or "").split("|")
                        # nom mal saisi « Rhapsody In Blue'Frantasia » : pas un nom plus long, la BDD est à corriger
                        if norm(v) and not re.search(r"[a-z]{2}['’][A-Z]", v))
    return _VARIETES_PAR_GENRE


def nom_tronque(plante, texte):
    """ID d'une autre fiche du même genre dont un nom de variété plus long, écrit dans le texte, contient chacune des variétés de la
    plante qui y sont : « Midnight Sky » n'est pas l'agapanthe 'Sky', « Peace and Love » pas le rosier 'Peace' (26/12/2026). Sinon None.
    Rien si l'espèce de la plante est écrite, ni si le nom long est aussi à elle."""
    tn = f" {norm(texte)} "
    if any(f" {norm(n)} " in tn for n in noms_latins(plante) if len(norm(n).split()) > 1):
        return None
    tous = {norm(n) for v in plante.varietes for n in [v.nom] + v.synonymes}
    miens = [n for n in tous if n and n != "espece type" and f" {n} " in tn]
    if not miens or plante.id in _VARIETE_HOMONYME and _VARIETE_HOMONYME[plante.id].search(tn):
        return None
    longs = [(pid, n) for pid, n in varietes_par_genre().get(norm(plante.genre), [])
             if pid != plante.id and n not in tous and f" {n} " in tn]
    trouves = [next((pid for pid, n in longs if n != m and f" {m} " in f" {n} "), None) for m in miens]
    return trouves[0] if all(trouves) else None


def autre_espece(plante, texte):
    """Autre genre annoncé par le titre français (autre_genre), autre espèce du même genre (_autre_espece_latin), ou nom de
    variété d'une autre fiche pris en partie (nom_tronque)."""
    return autre_genre(plante, texte) or _autre_espece_latin(plante, texte) or nom_tronque(plante, texte)


def _autre_espece_latin(plante, texte):
    """Épithète d'une autre espèce du même genre nommée dans le texte (« Prunus laurocerasus » pour
    Prunus avium), sinon None. Rien si l'espèce de la plante (ou un synonyme) est aussi citée, ni pour
    une plante « Genre a / b ».
    Règle ajoutée le 10/12/2026 (remarque 190 de la Sheet) : l'épithète de l'espèce d'une AUTRE fiche de la BDD
    (data/especes_bdd.csv) l'emporte sur le rapprochement par la variété, et aussi pour une plante
    « Genre Hybrides… » ou « Genre Groupe… », quand a) un nom de variété de la fiche est fait de cette épithète
    (« Tamarix africana » rapproché par la variété 'Africana' de Tamarix tetrandra) ou b) le texte cite une
    variété de l'autre fiche (« Cornus mas 'Aurea' » sous Cornus alba, si Cornus mas a 'Aurea')."""
    tn = norm(texte)
    genre = norm(plante.genre)
    esp = norm(plante.espece)
    if not genre or not esp or "/" in plante.espece:
        return None
    mots_esp = esp.split()
    groupe = mots_esp[0] in ("hybrides", "hybride", "groupe")
    epithetes = set()
    for n in noms_latins(plante):
        t = norm(n).split()
        if len(t) > 1 and t[0] == genre:
            epithetes.add(t[1])
    mots = tn.split()
    if any(e in mots for e in epithetes if e not in ("hybrides", "hybride", "groupe")):
        return None
    mots_varietes = set()
    for v in plante.varietes:
        for nom in [v.nom] + v.synonymes:
            mots_varietes.update(norm(nom).split())
    # Règle du 10/12/2026 : autre fiche de la BDD (épithète du nom du groupe exclue : « Clematis montana » pour le Groupe Montana)
    for e, (pid, noms_autre) in especes_bdd().get(genre, {}).items():
        if pid == plante.id or e in epithetes or e in mots_esp or e in _PAS_UNE_ESPECE:
            continue
        if not re.search(rf"(?:^| ){re.escape(genre)} {re.escape(e)}(?: |$)", tn):
            continue
        if e in mots_varietes or any(re.search(rf"(^| ){re.escape(n)}( |$)", tn) for n in noms_autre if len(n) >= 3):
            return e
    if groupe or not epithetes:
        return None
    proches = epithetes | mots_varietes
    for m in re.finditer(rf"(?:^| ){re.escape(genre)} ([a-z]+)", tn):
        e = m.group(1)
        if len(e) < 4 or e in _PAS_UNE_ESPECE:
            continue
        # faute de frappe sur l'espèce ou sur une variété (« fragans », « edlweiss ») : pas une autre espèce
        if any(_distance(e, w) <= 2 or (len(w) >= 5 and (w.startswith(e) or e.startswith(w)))
               for w in proches if len(w) >= 4):
            continue
        return e
    return None


# Synonymes de l'onglet Variétés qui ne désignent pas toujours la variété (25/12/2026) : nom d'arbre (« Mirabellier 'Mirabelle de Nancy' ») et
# porte-greffe écrit dans le titre d'une autre variété (« Prunier Madame Bonnard St Julien »)
_NOMS_D_ARBRE = {"mirabellier"}
_PORTE_GREFFES = {"st julien"}
# … et nom d'obtenteur laissé en synonyme (« Madame A. Meilland » saisi « Madame A. » + « Meilland ») : toute rose Meilland la citerait (26/12/2026)
_OBTENTEURS = {"meilland", "delbard", "poulsen"}


def variete_fiches(plante, texte):
    """Variété de l'onglet Fiches citée dans le texte (nom ou synonyme), sinon None.
    None aussi quand le texte nomme une autre espèce du même genre (laurier-cerise 'Van Nes' ≠ cerisier 'Van')."""
    tn = norm(texte)
    if _autre_espece_latin(plante, texte):
        return None
    # Le nom cité le plus tôt dans le texte, puis le plus long (19/11/2026) : « Endless Summer The Bride » ->
    # The Bride (synonyme « Endless Summer The Bride ») et non Endless Summer ; « Cherry Bouquet Rouge » -> Cherry Bouquet ;
    # « Poirier Angélys … pollinisé par Conférence » -> Angélys.
    # Un synonyme bâti sur le nom commun (« Romarin rampant », « Mûrier platane ») décrit la plante : retenu seulement si aucune autre
    # variété n'est citée (« Romarin rampant Corsican Blue » -> Corsican Blue).
    meilleur = None
    commun = (norm(plante.nom_commun).split() or [""])[0]
    for v in plante.varietes:
        if norm(v.nom) in VARIETES_IGNOREES:
            continue
        for nom in [v.nom] + v.synonymes:
            m = norm(nom)
            if nom != v.nom and m in _PORTE_GREFFES | _OBTENTEURS:
                continue
            r = re.search(rf"(^| ){re.escape(m)}( |$)", tn) if m else None
            if r:
                faible = nom != v.nom and (m in _NOMS_D_ARBRE or " " in m and m.split()[0] == commun)
                cle_tri = (faible, r.start(), -len(m))
                if meilleur is None or cle_tri < meilleur[0]:
                    meilleur = (cle_tri, v.nom)
    return meilleur[1] if meilleur else None


# Cultivar entre guillemets, apostrophe intérieure comprise : 'Rambour d'Hiver', ‘Granny Smith’, 'orange dream'
_CITE = re.compile(r"(?:^|[\s(/])['‘’\"“]\s*([A-Za-zÀ-ÿ0-9][^'‘’\"“”]*(?:['’][a-zà-ÿA-ZÀ-Ý][^'‘’\"“”]*)*?)\s*['’\"”](?=$|[\s),.;:®™/-])")


def cultivar_cite(texte):
    """Nom de cultivar écrit entre guillemets dans le texte, sinon None (19/11/2026 : l'apostrophe de
    « d'Hiver », « d'Été », « d'Août » ne coupe plus le nom)."""
    m = _CITE.search(texte or "")
    if not m:
        return None
    v = re.sub(r"[®™*]", "", m.group(1)).strip(" -")
    return v if 2 <= len(v) <= 40 else None


def est_candidat(plante, titre, url):
    """Pré-sélection depuis le sitemap : Genre + espèce, ou Genre + une variété de Fiches."""
    slug = url.rsplit("/", 1)[-1].replace("-", " ")
    tn = norm(f"{titre} {slug}")
    if any(contient(tn, n) for n in noms_latins(plante)):
        return "latin"
    if contient(tn, plante.genre) and variete_fiches(plante, f"{titre} {slug}"):
        return "genre+variete"
    return None


def candidat_nom_commun(plante, titre):
    """Nom commun de la plante écrit dans le titre, sauf si le titre annonce un autre genre (22/12/2026)
    ou si ce nom n'est qu'un morceau du nom d'une autre fiche (26/12/2026)."""
    tn = norm(titre)
    return any(contient(tn, n) for n in [plante.nom_commun] + plante.autres_noms) and not autre_genre(plante, titre) \
        and not nom_d_une_autre_fiche(plante, titre)


def est_melange(titre):
    tn = norm(titre)
    return any(contient(tn, m) for m in MOTS_MELANGE)


# Mélanges de couleurs ou de variétés d'une même plante, écartés du comparateur (décision du propriétaire, 22/12/2026).
# Texte normalisé (sans accents). Ne sont pas des mélanges : ciboulette « Mixed One », pin « Marie Brégeon » (mix 2),
# clématite « Tibetan Mix », dahlia « Mix Max », rosier « Magic Mix », mélange de terreau, pot assorti,
# page de plusieurs variétés au choix (« Oliviers variétés de production »). Un arbre greffé de plusieurs variétés est écarté aussi
# (« Pommier 3 variétés anciennes », « Pommier sur tige 3 variétés en 1 » ; décision du propriétaire, 22/12/2026).
# Lots de plantes identiques que Truffaut appelle « mélange » : « Mélange de 50 - muscari armeniacum », « passiflora-edulis-melange-de-6 »
# (titre : set de 6 'Frederick'). Nommés un à un : « hydrangea-macrophylla-melange-de-3 », écrit pareil, réunit trois couleurs.
_ECARTE = re.compile(
    r"\b(?:(?<!terreau )(?<!terreau en )(?<!passiflora edulis )melange(?:e?s|e)?(?! de \d+ muscari armeniacum)(?! (?:de |pour |a )?(?:terreau|terre|substrat))"
    r"|(?<!tibetan )(?<!magic )mix(?! max\b)(?! \d+\b(?! couleurs))|mixed(?! one\b)|mixture|variee?s|(?<!pot )(?<!pots )assortie?s"
    r""
    r"|(?:[2-9]|deux|trois|quatre|cinq|six) varietes (?:en 1|en un|anciennes)(?! au choix)"   # arbre greffé de plusieurs variétés
    r"|plumes du kansas mauves et blanches|bourrache bleue? et blanche)\b")
# « Varié » au singulier : mélange pour des graines et pour un plant à fleurs (« Pensée variée », « Laurier-rose varié » ;
# décision de l'utilisatrice, 22/12/2026), sauf si une couleur suit (« varié rose »). Pour les autres plantes, c'est souvent
# un feuillage panaché (« Chlorophytum varié », « Pittosporum tenuifolium varié ») : gardé, comme une plante hors de la liste.
_VARIE = re.compile(r"\bvariee?\b(?! (?:a fleurs? )?(?:roses?|oranges?|rouges?|blanc|blanche?s?|jaunes?|bleue?s?|mauves?|violet|violette?s?|vert|verte?s?)\b)")
_A_FLEURS = re.compile(
    r"\b(?:laurier rose|nerium|bruyere|erica|calluna|azalees?|azalea|althea|hibiscus|hortensias?|hydrangea|lilas|syringa|"
    r"lagerstroemia|lavandes?|lavandula|cytisus|genet|rosiers?|rosa|bougainvillee?a?|camelias?|camellia|clematites?|clematis|"
    r"rose tremiere|alcea|rose d inde|oeillets?|dianthus|tagetes?|pensees?|violettes?|viola|giroflees?|matthiola|campanules?|"
    r"campanula|phlox|anemones?|begonias?|geraniums?|pelargoniums?|jacinthes?|hyacinthus|tulipes?|tulipa|narcisses?|narcissus|"
    r"crocus|glaieuls?|gladiolus|dahlias?|iris|lis|lilium|muscaris?|renoncules?|ranunculus|freesias?|paquerettes?|bellis|"
    r"primeveres?|primula|cyclamens?|petunias?|verveines?|verbena|impatiens|balsamines?|lobelias?|lobelie|mufliers?|antirrhinum|"
    r"zinnias?|cosmos|capucines?|tropaeolum|belle de nuit|mirabilis|pavots?|papaver|coquelicots?|soucis?|calendula|"
    r"centaurees?|centaurea|bleuets?|asters?|chrysanthemes?|chrysanthemum|marguerites?|gerberas?|gazanias?|lupins?|lupinus|"
    r"digitales?|digitalis|ancolies?|aquilegia|pivoines?|paeonia|delphiniums?|gaillardes?|gaillardia|lantanas?|fuchsias?|"
    r"portulaca|pourpiers?|celosies?|celosia|statices?|limonium|kalanchoes?|anthuriums?|orchidees?|phalaenopsis)\b")
_GRAINES = re.compile(r"\bgraines?\b")


def est_ecarte(*textes, graines=False, plante=""):
    """Mot qui fait d'un produit un mélange à écarter (« melange », « mix », « varies »…), sinon None.
    textes : titre du produit, variété, fin de l'adresse ; chacun est lu séparément. graines : produit vendu en graines
    (déduit aussi du mot « graines » dans un des textes). plante : nom commun et nom latin, pour reconnaître une plante à
    fleurs quand les textes ne la nomment pas."""
    normes = [norm(t) for t in textes]
    graines = graines or any(_GRAINES.search(t) for t in normes)
    varie_ecarte = graines or any(_A_FLEURS.search(t) for t in normes + [norm(plante)])
    for t in normes:
        m = _ECARTE.search(t) or (varie_ecarte and _VARIE.search(t))
        if m:
            return m.group(0)
    return None


def _tokens(texte):
    return [t for t in re.split(r"\s+", texte.replace("'", " ").replace("’", " ")) if t]


def _apres(segment, motif):
    """Texte (casse d'origine) qui suit `motif` dans `segment`, ou None si absent.
    Les mots composés (« Laurier-rose ») sont comparés morceau par morceau."""
    toks = _tokens(segment)
    sous = [(m, i) for i, t in enumerate(toks) for m in norm(t).split()]
    cible = norm(motif).split()
    if not cible:
        return None
    for k in range(len(sous) - len(cible) + 1):
        if [m for m, _ in sous[k:k + len(cible)]] == cible:
            dernier = sous[k + len(cible) - 1][1]
            return " ".join(toks[dernier + 1:]).strip(" -–,'\"")
    return None


def variete_du_titre(plante, titre):
    """Renvoie (variété, présente_dans_Fiches). Variété vide = espèce type."""
    v = variete_fiches(plante, titre)
    if v:
        return v, True
    c = cultivar_cite(titre)   # « Pommier ‘Granny Smith’ (Malus domestica) » ne donne plus l'espèce type (19/11/2026)
    if c:
        return c, False
    segments = [s.strip() for s in re.split(r"\s[-–]\s?|\s?[-–]\s|,", titre) if s.strip()]
    reste = None
    for seg in segments:
        for n in noms_latins(plante) + [plante.genre]:
            r = _apres(seg, n)
            if r is not None:
                reste = r
                break
        if reste:
            break
    if not reste:
        for seg in segments:
            for n in sorted([plante.nom_commun] + plante.autres_noms, key=len, reverse=True):
                r = _apres(seg, n)
                if r:
                    reste = r
                    break
            if reste:
                break
    reste = (reste or "").strip(" '\"‘’")
    if not reste:
        return "", True  # espèce type
    return reste, False


_HORS_PLANTE = None


def regles_hors_plante():
    """Règles de data/hors_plante.csv : [(ID, motif compilé, Vers, Variété, Raison)] (04/12/2026)."""
    global _HORS_PLANTE
    if _HORS_PLANTE is None:
        import os
        chemin = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "hors_plante.csv")
        _HORS_PLANTE = []
        if os.path.exists(chemin):
            for l in open(chemin, encoding="utf-8"):
                l = l.rstrip("\n")
                if not l.strip() or l.startswith("#") or l.startswith("ID;"):
                    continue
                pid, motifs, vers, variete, raison = (l.split(";", 4) + [""] * 5)[:5]
                rx = re.compile(rf"(^| )(?:{motifs})( |$)")   # motifs écrits sans accents (texte normalisé)
                _HORS_PLANTE.append((pid.strip(), rx, vers.strip(), variete.strip(), raison.strip()))
    return _HORS_PLANTE


def _texte_regle(textes):
    from urllib.parse import unquote   # adresse écrite « p%C3%AAcher » (26/12/2026)
    return norm(" ".join(unquote(t).replace("-", " ").replace("/", " ") for t in textes if t))


def hors_plante(pid, textes):
    """Règle de data/hors_plante.csv qui sort ce produit de la plante pid : (Vers, Variété, Raison), sinon None."""
    tn = _texte_regle(textes)
    for p, rx, vers, variete, raison in regles_hors_plante():
        if p == pid and rx.search(tn):
            return vers, variete, raison
    return None


def recu_d_une_autre_plante(plante, textes):
    """Règle qui range ce produit dans cette plante (nom latin faux sur le site) : (Variété, Raison), sinon None.
    Le genre de la plante doit être cité (même genre que la plante d'origine)."""
    tn = _texte_regle(textes)
    if not contient(tn, plante.genre):
        return None
    for p, rx, vers, variete, raison in regles_hors_plante():
        if vers == plante.id and rx.search(tn):
            return variete, raison
    return None


def latin_sur_fiche(plante, textes, url="", titre=""):
    """Nom latin de la plante (ou synonyme, équivalence) écrit sur la fiche.
    Avec url ou titre (nom du produit, pas la description, qui cite souvent d'autres variétés), les règles de
    data/hors_plante.csv passent avant (04/12/2026) : produit écarté de la mauvaise plante, accepté par la bonne."""
    if url or titre:
        if hors_plante(plante.id, [titre, url]):
            return False
        if recu_d_une_autre_plante(plante, [titre, url]):
            return True
    tn = norm(" ".join(textes))
    return any(contient(tn, n) for n in noms_latins(plante))


def _distance(a, b):
    """Distance d'édition (Levenshtein) entre deux mots courts."""
    prec = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cour = [i]
        for j, cb in enumerate(b, 1):
            cour.append(min(prec[j] + 1, cour[j - 1] + 1, prec[j - 1] + (ca != cb)))
        prec = cour
    return prec[-1]


def _espece_d_une_autre_fiche(plante, genre, epithete):
    """Vrai si « genre épithète » est l'espèce d'une autre fiche de la BDD (data/especes_bdd.csv), sauf si la plante
    porte exactement ce nom (synonyme latin ou équivalence validée) : « Citrus limon var. limonia » ne suffit pas."""
    pid, _ = especes_bdd().get(genre, {}).get(epithete, (None, None))
    return (pid is not None and pid != plante.id
            and not any(norm(n) == f"{genre} {epithete}" for n in noms_latins(plante)))


def latin_approche(plante, textes, tolerance=2):
    """Nom latin écrit un peu autrement sur la fiche (même genre, épithète à 1 ou 2 lettres près).
    Renvoie le nom tel qu'écrit sur la fiche, ou None.
    Règle du 22/12/2026 : l'épithète d'une autre fiche de la BDD n'est pas une faute de frappe
    (« Prunus serrulata », P614, n'est plus accepté pour Prunus serrula, P625 ; « Olea europea » l'est toujours)."""
    genre = norm(plante.genre)
    espece = norm(plante.espece)
    if not genre or len(espece) < 5:
        return None
    mots = norm(" ".join(textes)).split()
    for i in range(len(mots) - 1):
        if (mots[i] == genre and 0 < _distance(mots[i + 1], espece) <= tolerance
                and not _espece_d_une_autre_fiche(plante, genre, mots[i + 1])):
            return f"{plante.genre} {mots[i + 1]}"
    return None
