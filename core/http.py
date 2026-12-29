"""Client HTTP poli : robots.txt, délai entre requêtes, arrêt net en cas de blocage."""
import logging
import random
import re
import time
from urllib.parse import urlsplit

import requests

import config

log = logging.getLogger("scraper")


class Bloque(Exception):
    """Le site refuse l'accès (403, 405, captcha, ou 429/503 qui persistent après les pauses) : on arrête tout.
    temporaire=True : refus 429/503 resté après les pauses (config.PAUSES_REFUS_TEMPORAIRE_S) ; le lot peut être
    repris plus tard (outils/actualiser.sh), au lieu d'être déclaré en échec tout de suite."""

    def __init__(self, message="", temporaire=False):
        super().__init__(message)
        self.temporaire = temporaire


class InterditParRobots(Exception):
    pass


def jeton_robot():
    """Jeton produit du robot : début de USER_AGENT avant l'espace ou la barre oblique (« scraper-pepiniere »)."""
    return re.split(r"[\s/]", config.USER_AGENT.strip(), maxsplit=1)[0].lower()


def _vise_notre_robot(val):
    """Une ligne « User-agent: <val> » vise-t-elle notre robot ? Comparaison du jeton produit, insensible à la casse
    (lecture standard) ; non par sous-chaîne de toute la signature (« oBot » ne vise pas « …robot de test »)."""
    val = val.strip().lower()
    return bool(val) and jeton_robot().startswith(val)


class Robots:
    """Lecture de robots.txt pour les groupes « * » et du jeton du robot (jokers * et $ gérés)."""

    def __init__(self, texte):
        self.regles = []  # (allow: bool, regex, longueur)
        self.crawl_delay = 0.0
        groupe_actif = False
        dans_agents = False
        for ligne in texte.splitlines():
            ligne = ligne.split("#", 1)[0].strip()
            if ":" not in ligne:
                continue
            cle, val = (x.strip() for x in ligne.split(":", 1))
            cle = cle.lower()
            if cle == "user-agent":
                if not dans_agents:
                    groupe_actif = False
                dans_agents = True
                if val == "*" or _vise_notre_robot(val):
                    groupe_actif = True
                continue
            dans_agents = False
            if groupe_actif and cle == "crawl-delay":
                try:
                    self.crawl_delay = max(self.crawl_delay, float(val))
                except ValueError:
                    pass
                continue
            if not groupe_actif or cle not in ("allow", "disallow") or not val:
                continue
            if not val.startswith("/") and not val.startswith("*"):
                val = "/" + val
            motif = re.escape(val).replace(r"\*", ".*")
            if motif.endswith(r"\$"):
                motif = motif[:-2] + "$"
            self.regles.append((cle == "allow", re.compile(motif), len(val)))

    def autorise(self, url):
        p = urlsplit(url)
        chemin = p.path + ("?" + p.query if p.query else "")
        meilleur = None
        for allow, rx, lg in self.regles:
            if rx.match(chemin) and (meilleur is None or lg > meilleur[1] or (lg == meilleur[1] and allow)):
                meilleur = (allow, lg)
        return True if meilleur is None else meilleur[0]


def pause_refus(reponse, defaut):
    """Durée de la pause après un 429/503 : en-tête Retry-After (en secondes) s'il est plus long que la pause prévue,
    dans la limite de config.RETRY_AFTER_MAX_S."""
    try:
        demande = float(reponse.headers.get("Retry-After", ""))
    except (TypeError, ValueError):
        demande = 0.0
    return min(max(defaut, demande), config.RETRY_AFTER_MAX_S)


class ClientPoli:
    def __init__(self, base_url, delai_min=None, delai_max=None):
        """Délais propres au site (sinon ceux de config) ; le Crawl-delay de robots.txt est toujours respecté."""
        self.base = base_url.rstrip("/")
        self.delai_min = config.DELAI_MIN_S if delai_min is None else delai_min
        self.delai_max = config.DELAI_MAX_S if delai_max is None else delai_max
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": config.USER_AGENT, "Accept-Language": "fr-FR,fr;q=0.9"})
        self._derniere = 0.0
        self.nb_requetes = 0
        self._coupures = 0
        try:
            texte = self._get(self.base + "/robots.txt", verifier_robots=False).text
        except requests.ConnectionError as e:
            # Connexion refusée dès robots.txt (Pic Vert, 26/12/2026) : le lot plantait sans fiche ni arrêt et chaque lot suivant
            # réessayait le site. Traité comme un refus temporaire : repris une fois plus tard, puis « Échec » et arrêt.
            raise Bloque(f"Connexion impossible à {self.base}/robots.txt ({e.__class__.__name__})", temporaire=True)
        except requests.HTTPError as e:
            # Pas de robots.txt (404) : tout est permis. Autre refus (405 de Truffaut sur les serveurs, 401, 410…) :
            # robots.txt illisible, donc site traité comme bloqué (arrêt propre, relevé « Échec ») et non plantage.
            if e.response is None:
                raise
            if e.response.status_code != 404:
                raise Bloque(f"HTTP {e.response.status_code} sur {self.base}/robots.txt")
            texte = ""
        self.robots = Robots(texte)
        if self.robots.crawl_delay > self.delai_min:
            log.info("robots.txt demande Crawl-delay %.0f s : délai relevé", self.robots.crawl_delay)
            self.delai_min = self.robots.crawl_delay
            self.delai_max = max(self.delai_max, self.delai_min + 1)

    def _attendre(self):
        delai = random.uniform(self.delai_min, self.delai_max)
        reste = self._derniere + delai - time.time()
        if reste > 0:
            time.sleep(reste)

    def _get(self, url, verifier_robots=True):
        if verifier_robots and not self.robots.autorise(url):
            log.warning("ROBOTS interdit, non lu : %s", url)
            raise InterditParRobots(url)
        essai, pauses = 1, 0   # essai : tentatives après coupure réseau ou erreur 5xx (les pauses 429/503 sont à part)
        while True:
            self._attendre()
            t0 = time.time()
            try:
                r = self.session.get(url, timeout=config.TIMEOUT_S)
            except requests.RequestException as e:
                self._derniere = time.time()
                self.nb_requetes += 1
                log.warning("ERREUR réseau (essai %d) %s : %s", essai, url, e.__class__.__name__)
                if essai == 1:
                    essai += 1
                    time.sleep(config.PAUSE_AVANT_NOUVEL_ESSAI_S)
                    continue
                if isinstance(e, requests.ConnectionError) and verifier_robots:
                    # Plusieurs pages de suite injoignables : le site ne répond plus, inutile de continuer plante par plante
                    self._coupures = getattr(self, "_coupures", 0) + 1
                    if self._coupures >= config.COUPURES_MAX:
                        raise Bloque(f"{self._coupures} pages de suite injoignables, la dernière : {url}", temporaire=True)
                raise
            self._coupures = 0
            self._derniere = time.time()
            self.nb_requetes += 1
            log.info("GET %s -> %s (%.1f s, %d o)", url, r.status_code, time.time() - t0, len(r.content))
            if r.status_code in (429, 503):
                # Refus souvent temporaire (limite de débit, site surchargé) : pauses longues puis nouvelle
                # tentative de la même page, au lieu d'arrêter le lot à la première fois (15/12/2026).
                if pauses < len(config.PAUSES_REFUS_TEMPORAIRE_S):
                    attente = pause_refus(r, config.PAUSES_REFUS_TEMPORAIRE_S[pauses])
                    pauses += 1
                    log.warning("HTTP %s sur %s : pause de %.0f s, nouvel essai (%d/%d)", r.status_code, url, attente,
                                pauses, len(config.PAUSES_REFUS_TEMPORAIRE_S))
                    time.sleep(attente)
                    continue
                raise Bloque(f"HTTP {r.status_code} sur {url}", temporaire=True)
            if r.status_code in (403, 405):   # 405 sur un GET : refus anti-robot (Truffaut)
                raise Bloque(f"HTTP {r.status_code} sur {url}")
            if r.status_code >= 500 and essai == 1:
                essai += 1
                time.sleep(config.PAUSE_AVANT_NOUVEL_ESSAI_S)
                continue
            r.raise_for_status()
            # Les réglages reCAPTCHA invisible (v3) d'un formulaire ne sont pas un défi : on les ignore, ni le simple
            # chargement du script reCAPTCHA de Google pour les formulaires (Georges Delbard, 12/12/2026)
            debut = re.sub(r'"recaptcha":\{"type":"v3"', "", r.text[:20000].lower())
            debut = re.sub(r'<script[^>]*src="https://www\.google\.com/recaptcha/api\.js[^"]*"[^>]*>', "", debut)
            if ("captcha" in debut and "application/ld+json" not in r.text) or "cf-challenge" in debut:
                raise Bloque(f"Captcha / défi anti-robot sur {url}")
            return r

    def get(self, url):
        return self._get(url)
