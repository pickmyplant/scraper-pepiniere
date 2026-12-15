#!/usr/bin/env python3
"""Bilan d'un run « Actualiser les offres » (16/12/2026).

  ecrire <pép> <partie> <total> <étape> <bloqué>   (stdin : lignes OK <id>, RATE <id (P-P) : cause>, RESTE <n>, LOTS <n n …>)
      écrit releves/bilan/<pép>-<partie>.json (outils/actualiser.sh, à la fin de chaque étape)
  resumer <dossier>
      lit tous les bilan-*.json du dossier (artefacts des étapes), écrit en Markdown le tableau de fin de run et la ligne
      à coller dans le champ « Pépinières à relever » pour relancer seulement les lots à reprendre (« botanic:9,11 aquastore:1 »).
"""
import glob
import json
import os
import re
import sys

RE_RATE = re.compile(r"-L(\d+) \((P\d+)-(P\d+)\) : (.*)$")


def ecrire(pep, partie, total, etape, bloque):
    ok, rates, reste, lots = [], [], [], []
    for ligne in sys.stdin.read().splitlines():
        genre, _, reste_ligne = ligne.partition(" ")
        if genre == "OK":
            m = re.search(r"-L(\d+)$", reste_ligne)
            if m:
                ok.append(int(m.group(1)))
        elif genre == "RATE":
            m = RE_RATE.search(reste_ligne)
            if m:
                rates.append({"lot": int(m.group(1)), "de": m.group(2), "a": m.group(3), "cause": m.group(4)})
        elif genre == "RESTE":
            reste.append(int(reste_ligne))
        elif genre == "LOTS":
            lots = [int(x) for x in reste_ligne.split()]
    os.makedirs("releves/bilan", exist_ok=True)
    with open(f"releves/bilan/{pep}-{partie}.json", "w", encoding="utf-8") as f:
        json.dump({"pepiniere": pep, "partie": int(partie), "total": int(total), "etape": int(etape),
                   "bloque": bool(bloque), "lots": lots, "ok": ok, "rates": rates, "reste": reste},
                  f, ensure_ascii=False)


def fusionner(fichiers):
    """Par (pépinière, partie) : état final de chaque lot d'après toutes les étapes."""
    par_partie = {}
    for chemin in fichiers:
        d = json.load(open(chemin, encoding="utf-8"))
        par_partie.setdefault((d["pepiniere"], d["partie"]), []).append(d)
    peps = {}
    for (pep, partie), liste in sorted(par_partie.items()):
        liste.sort(key=lambda d: d["etape"])
        lots = sorted({n for d in liste for n in d["lots"]})
        ok = {n for d in liste for n in d["ok"]}
        derniere = liste[-1]
        causes = {r["lot"]: r["cause"] for d in liste for r in d["rates"]}
        reste = set(derniere["reste"])
        p = peps.setdefault(pep, {"lots": 0, "ok": 0, "relancer": {}})
        for n in lots:
            p["lots"] += 1
            if n in ok:
                p["ok"] += 1
            elif n in causes:
                p["relancer"][n] = causes[n]
            elif n in reste:
                p["relancer"][n] = "non terminé (temps dépassé)"
            else:
                p["relancer"][n] = "non relevé (job interrompu ou en erreur avant la fin)"
    return peps


def resumer(dossier):
    fichiers = glob.glob(os.path.join(dossier, "**", "*.json"), recursive=True)
    if not fichiers:
        print("### Bilan du relevé\n\nAucun bilan d'étape trouvé (jobs annulés avant leur fin ?).")
        return
    peps = fusionner(fichiers)
    total_ok = sum(p["ok"] for p in peps.values())
    total = sum(p["lots"] for p in peps.values())
    print(f"### Bilan du relevé : {total_ok} lot(s) réussi(s) sur {total}\n")
    a_relancer = {k: p for k, p in peps.items() if p["relancer"]}
    if not a_relancer:
        print("Tous les lots ont réussi.")
        return
    print("| Pépinière | Lots réussis | Lots à relancer | Cause |\n|---|---|---|---|")
    for pep, p in a_relancer.items():
        causes = sorted({c.split(" sur http")[0] for c in p["relancer"].values()})
        lots = ", ".join(f"L{n}" for n in sorted(p["relancer"]))
        print(f"| {pep} | {p['ok']}/{p['lots']} | {lots} | {' ; '.join(causes)[:200]} |")
    ligne = " ".join(f"{pep}:{','.join(str(n) for n in sorted(p['relancer']))}" for pep, p in a_relancer.items())
    print("\n**Pour relancer seulement ces lots** (Run workflow, champ « Pépinières à relever ») :\n")
    print(f"```\n{ligne}\n```")
    print("\nUn nouveau run crée de nouveaux relevés (date du jour) pour ces lots ; les lots déjà réussis ne sont pas refaits.")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "ecrire":
        ecrire(*sys.argv[2:7])
    elif len(sys.argv) == 3 and sys.argv[1] == "resumer":
        resumer(sys.argv[2])
    else:
        sys.exit(__doc__)
