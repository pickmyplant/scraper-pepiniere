"""Verdict d'un essai de nouvelle pépinière (15/12/2026), écrit dans le résumé du run par outils/actualiser.sh.

Usage : python outils/verdict_essai.py releves/auto_ok/<PREFIXE>-<date>-ESSAI.json <pepiniere> [bloque]
Dit d'où l'essai a tourné (serveurs de GitHub, Mac), s'il a été accepté ou refusé, et ce qu'il faut faire ensuite.
"""
import json
import os
import sys


def verdict(chemin, pep, bloque=False, os_runner=None):
    os_runner = os.environ.get("RUNNER_OS", "") if os_runner is None else os_runner
    ou = {"macOS": "le Mac", "Linux": "les serveurs de GitHub"}.get(os_runner, "cet ordinateur")
    try:
        f = json.load(open(chemin, encoding="utf-8"))
    except (OSError, ValueError):
        return f"Essai {pep} : aucun relevé écrit (voir le journal du job)."
    if f.get("resultat") == "Échec" or bloque:
        suite = ("à relever par le Mac : l'ajouter à la liste MAC" if ou == "les serveurs de GitHub"
                 else "site bloqué, à signaler à l'utilisatrice")
        return f"Essai {pep} : REFUSÉ depuis {ou} ({f.get('erreurs') or 'site bloqué'}) : {suite}."
    return (f"Essai {pep} : accepté depuis {ou}, résultat {f.get('resultat')}, {f.get('nb_lignes')} offre(s) pour "
            f"{len(f.get('plantes', []))} plante(s). Relevé publié, non importé : {f.get('releve')}.")


if __name__ == "__main__":
    print(verdict(sys.argv[1], sys.argv[2], len(sys.argv) > 3 and sys.argv[3] == "1"))
