"""Construit la map Graphify du dépôt (graphify-out/), sans IA et sans clé.

- Code (.mjs, .js, .py, .html, .css, .yml…) : analyse locale de Graphify (fonctions,
  imports, appels).
- Documents (.md : CLAUDE.md, DEMARRAGE.md, PASSATION.md, README) : lecture
  locale des titres, des liens et des fichiers cités entre accents graves.
  Chaque titre devient un nœud : `graphify section "<titre>"` n'en renvoie que le texte.
- Notions des documents (règles, décisions, chantiers), lues une fois par un Claude et
  rangées dans graphify-out/notions/ (voir outils/graphify/notions.py) : la map les
  recharge sans les relire. Un document modifié depuis sa lecture est signalé « à relire ».
- Groupes nommés d'après leurs fichiers principaux (pas d'appel à un modèle).
- Ce qui est exclu : voir .graphifyignore (relevés, données, corrections…).

Usage, à la racine du dépôt : python3 outils/graphify/construire-map.py
(il faut `pip install graphifyy`, voir CLAUDE.md).
"""
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.detect import detect
from graphify.export import to_html, to_json
from graphify.extract import collect_files, extract
from graphify.report import generate

sys.path.insert(0, str(Path(__file__).resolve().parent))
from notions import charger, introuvables  # noqa: E402

racine = Path(__file__).resolve().parents[2]
sortie = racine / "graphify-out"
sortie.mkdir(exist_ok=True)

detection = detect(racine)
fichiers = []
for sorte in ("code", "document"):
    for f in detection.get("files", {}).get(sorte, []):
        p = Path(f)
        fichiers += collect_files(p) if p.is_dir() else [p]
print(f"{len(fichiers)} fichiers lus")

extraction = extract(fichiers, cache_root=racine, root=racine)
extraction.update(hyperedges=extraction.get("hyperedges", []), input_tokens=0, output_tokens=0)
notions, liens, a_relire, absents = charger(racine, extraction["nodes"])
connus = {n["id"] for n in extraction["nodes"]}
extraction["nodes"] += [n for n in notions if n["id"] not in connus]
extraction["edges"] += liens
print(f"{len(notions)} notions et {len(liens)} liens repris de graphify-out/notions/")
if a_relire:
    print("À relire (modifiés depuis la lecture de leurs notions) : " + ", ".join(a_relire))
if introuvables:
    print(f"{len(introuvables)} renvois de notions introuvables dans la map : " + " ; ".join(introuvables))
if absents:
    print("Notions d'un document disparu (fichier à supprimer) : " + ", ".join(absents))
G = build_from_json(extraction, root=str(racine), directed=False)
if G.number_of_nodes() == 0:
    raise SystemExit("Map vide : rien n'a été lu, rien n'est écrit.")

groupes = cluster(G)
cohesion = score_all(G, groupes)


def nom_du_groupe(membres):
    """Les deux fichiers qui ont le plus de nœuds dans le groupe."""
    compte = Counter(G.nodes[m].get("source_file", "") for m in membres if m in G.nodes)
    noms = [Path(f).name for f, _ in compte.most_common(2) if f]
    return " + ".join(noms) or "divers"


noms = {cid: nom_du_groupe(m) for cid, m in groupes.items()}
commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=racine,
                        capture_output=True, text=True).stdout.strip() or None

to_json(G, groupes, str(sortie / "graph.json"), force=True, built_at_commit=commit, community_labels=noms)
dieux = god_nodes(G)
surprises = surprising_connections(G, groupes)
questions = suggest_questions(G, groupes, noms)
rapport = generate(G, groupes, cohesion, noms, dieux, surprises, detection,
                   {"input": 0, "output": 0}, str(racine), suggested_questions=questions,
                   built_at_commit=commit)
(sortie / "GRAPH_REPORT.md").write_text(rapport, encoding="utf-8")
(sortie / ".graphify_labels.json").write_text(
    json.dumps({str(k): v for k, v in noms.items()}, ensure_ascii=False, indent=1), encoding="utf-8")
(sortie / ".graphify_analysis.json").write_text(json.dumps({
    "communities": {str(k): v for k, v in groupes.items()},
    "cohesion": {str(k): v for k, v in cohesion.items()},
    "gods": dieux, "surprises": surprises, "questions": questions,
}, ensure_ascii=False, indent=1), encoding="utf-8")
to_html(G, groupes, str(sortie / "graph.html"), community_labels=noms)
print(f"Map : {G.number_of_nodes()} nœuds, {G.number_of_edges()} liens, {len(groupes)} groupes "
      f"(commit {commit}) -> graphify-out/")
