"""Réglages du relevé d'offres. Aucune clé ni mot de passe ici."""

# Identité du robot (envoyée dans chaque requête)
USER_AGENT = "scraper-pepiniere/0.1 (comparateur de prix BDD Plante; robot de test, 1 requete toutes les 3-5 s)"

# Politesse : délai aléatoire entre deux requêtes, jamais de parallélisme
DELAI_MIN_S = 3.0
DELAI_MAX_S = 5.0
TIMEOUT_S = 30
# Délais propres à un site (min, max), quand le site le permet (pas de Crawl-delay) et sur accord de l'utilisatrice
DELAIS_PAR_SITE = {
    "lesjardinssereins": (4.0, 6.0),   # petite pépinière, site sur mesure (Laravel) : délai prudent
    "planfor": (3.0, 5.0),   # 403 le 23/12/2026 après 4 h 30 à 1-2 s : délai ordinaire, et recherches limitées (core/recherches.py)
    "pentyfruits": (4.0, 6.0),   # micro-pépinière Shopify : relevé léger, délai prudent
    "jardindupicvert": (5.0, 7.0),   # 503 après 3 h à 3-5 s (17/11/2026) : relevé ralenti, en 2 parties successives
    "gammvert": (4.0, 6.0),   # Cloudflare : relevé lent, par le Mac (liste MAC)
    # 429 (Botanic) et 503 (Promesse de Fleurs) le 14/12/2026 à 3-5 s, avec 2-3 parties en parallèle : relevé ralenti
    "botanic": (6.0, 9.0),
    "promessedefleurs": (6.0, 9.0),
}
# Une seule nouvelle tentative en cas de coupure réseau (pas pour 403/405/captcha)
PAUSE_AVANT_NOUVEL_ESSAI_S = 5.0
COUPURES_MAX = 5  # pages de suite injoignables (connexion refusée ou coupée) avant d'arrêter le lot
# Refus 429/503 (souvent temporaires) : pauses successives (secondes) puis nouvel essai de la même page ; si le refus
# persiste après la dernière, le lot est reporté (outils/actualiser.sh). L'en-tête Retry-After, s'il est plus long,
# remplace la pause (plafonné par RETRY_AFTER_MAX_S).
PAUSES_REFUS_TEMPORAIRE_S = (300, 900)
RETRY_AFTER_MAX_S = 1800

# Plafonds de lignes
# Par fiche produit (une fiche = une variété) : au-delà, formats les mieux répartis
MAX_LIGNES_PAR_PRODUIT = 100  # garde-fou contre un bug (formats répétés) ; en pratique tous les formats sont gardés
# Par plante et par pépinière : None = pas de limite (toutes les fiches, tous les formats en stock)
MAX_LIGNES_PAR_PLANTE = None
# Nombre maximal de fiches produit lues par plante (garde-fou)
MAX_FICHES_PAR_PLANTE = 1000

# Fichiers
FICHIER_PLANTES = "data/plantes_test.csv"
# Équivalences de noms de variétés (site -> Fiches)
FICHIER_EQUIVALENCES = "data/equivalences_varietes.csv"
# Noms latins écrits autrement sur les sites, validés par l'utilisatrice
FICHIER_EQUIVALENCES_LATIN = "data/equivalences_latin.csv"
DOSSIER_CACHE = "cache"
DOSSIER_LOGS = "logs"
