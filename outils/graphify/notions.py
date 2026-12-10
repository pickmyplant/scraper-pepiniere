"""Notions des documents : la couche « lue par une IA » de la map Graphify.

Un Claude lit un document et écrit graphify-out/notions/<chemin du document>.json :
les règles, décisions, chantiers et idées qu'il contient, chacune reliée aux sections
du document et au code qui en parlent. Format (une notion par entrée) :

  {"fichier": "DEMARRAGE.md",
   "empreinte": "<sha256 du document au moment de la lecture>",
   "notions": [
     {"nom": "Jamais d'écriture dans l'onglet Offres",
      "sorte": "concept" | "rationale",
      "pourquoi": "...",   (facultatif)
      "sections": ["Faire un lot"],     (début du titre, dans ce document)
      "code": ["core/matching.py:variete_fiches"],   (fichier[:symbole] ; le fichier seul si le symbole manque)
      "liees": ["Onglet Relevés : Résultat (Complet, Partiel, Échec) et Erreurs"]}         (noms d'autres notions, de n'importe quel document)
   ]}

Une notion porte le même identifiant dans tous les documents (« notion_ » + son nom) :
deux documents qui parlent de la même règle la rejoignent. construire-map.py ajoute ces
notions à la map ; un document dont l'empreinte a changé est signalé « à relire ».
Après avoir écrit ou corrigé les notions d'un document, à la racine du dépôt :
    python3 outils/graphify/notions.py signer graphify-out/notions/<document>.json
"""
import hashlib
import json
from datetime import date
import re
import sys
import unicodedata
from pathlib import Path

DOSSIER = Path("graphify-out/notions")


def empreinte(chemin: Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def ident(nom: str) -> str:
    """Identifiant stable d'une notion : sans accents, minuscules, mots joints par « _ »."""
    sans = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    return "notion_" + re.sub(r"[^a-z0-9]+", "_", sans.lower()).strip("_")[:80]


def _simple(texte: str) -> str:
    sans = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", sans).strip()


introuvables: list[str] = []  # sections et code cités par une notion mais absents de la map


def signer(fichier_notions: Path) -> int:
    """Note dans un fichier de notions l'empreinte, la date et la longueur du document lu."""
    d = json.loads(fichier_notions.read_text(encoding="utf-8"))
    doc = Path(d["fichier"])
    d["empreinte"] = empreinte(doc)
    d["lu_le"] = date.today().strftime("%d/%m/%Y")
    d["lignes_lues"] = len(doc.read_text(encoding="utf-8").splitlines())
    fichier_notions.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(d.get("notions", []))


def _formes(*textes: str) -> str:
    """Singulier et pluriel des mots d'une notion : la recherche de Graphify compare des
    morceaux de texte, et « variétés » ne trouverait pas « variété » sans cela."""
    mots = set()
    for t in textes:
        for m in re.findall(r"[^\W\d_]{4,}", _simple(t)):
            mots.add(m)
            mots.add(m[:-1] if m[-1] in "sx" else m + "s")
    return " ".join(sorted(mots))


def charger(racine: Path, noeuds: list[dict]):
    """(noeuds, liens, à relire, absents) des fichiers de notions, résolus sur les nœuds de la map."""
    sections, par_fichier, symboles = {}, {}, {}
    for n in noeuds:
        sf = n.get("source_file") or ""
        if n.get("file_type") == "document" and sf.endswith(".md"):
            sections.setdefault(sf, []).append((_simple(n.get("label", "")), n["id"], n.get("source_location")))
        if n.get("source_location") in ("L1", None) and Path(sf).name == n.get("label"):
            par_fichier[sf] = n["id"]
        lab = re.sub(r"\(\)$", "", n.get("label", ""))
        symboles.setdefault((sf, lab), n["id"])
    nouveaux, liens, a_relire, absents = {}, [], [], []
    introuvables.clear()
    for f in sorted((racine / DOSSIER).rglob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        doc = d["fichier"]
        chemin = racine / doc
        if not chemin.exists():
            absents.append(doc)
            continue
        if empreinte(chemin) != d.get("empreinte"):
            a_relire.append(doc)
        for no in d.get("notions", []):
            nid = ident(no["nom"])
            heads = []
            for s in no.get("sections", []):
                cle = _simple(s)
                trouve = [h for h in sections.get(doc, []) if h[0].startswith(cle)]
                if trouve:
                    heads.append(trouve[0])
                else:
                    introuvables.append(f"{doc} : section « {s} »")
            loc = heads[0][2] if heads else None
            noeud = nouveaux.setdefault(nid, {
                "id": nid, "label": no["nom"], "file_type": no.get("sorte", "concept"),
                "source_file": doc, "source_location": loc, "_origin": "semantic"})
            if no.get("pourquoi") and "rationale" not in noeud:
                noeud["rationale"] = no["pourquoi"]
            formes = _formes(no["nom"], no.get("pourquoi", ""), " ".join(no.get("questions", [])))
            ancien = noeud.setdefault("attributes", {}).get("mots", "")
            noeud["attributes"]["mots"] = (ancien + " " + formes).strip()

            def lien(cible, relation, confiance, score):
                liens.append({"source": nid, "target": cible, "relation": relation,
                              "confidence": confiance, "confidence_score": score,
                              "source_file": doc, "source_location": loc, "weight": 1.0,
                              "_origin": "semantic"})
            for _, hid, _ in heads:
                lien(hid, "references", "EXTRACTED", 1.0)
            for c in no.get("code", []):
                fichier, _, sym = c.partition(":")
                cible = symboles.get((fichier, sym)) if sym else None
                cible = cible or par_fichier.get(fichier)
                if cible:
                    lien(cible, "references", "EXTRACTED" if sym else "INFERRED", 1.0 if sym else 0.85)
                else:
                    introuvables.append(f"{doc} : code « {c} »")
            for autre in no.get("liees", []):
                lien(ident(autre), "conceptually_related_to", "INFERRED", 0.85)
    connus = set(nouveaux) | {n["id"] for n in noeuds}
    liens = [l for l in liens if l["target"] in connus and l["target"] != l["source"]]
    return list(nouveaux.values()), liens, a_relire, absents


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "empreinte":
        print(empreinte(Path(sys.argv[2])))
    elif len(sys.argv) >= 3 and sys.argv[1] == "signer":
        for f in sys.argv[2:]:
            print(f"{f} : {signer(Path(f))} notions, signé")
    else:
        sys.exit(__doc__)
