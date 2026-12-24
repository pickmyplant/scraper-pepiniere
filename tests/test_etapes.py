"""Enchaînement des étapes du relevé automatique et reprise des sites reportés (.github/workflows), sans rien lancer."""
import json
import os
import re
import subprocess

import pytest

yaml = pytest.importorskip("yaml")
DOSSIER = os.path.join(os.path.dirname(__file__), "..", ".github", "workflows")

# Fausse commande gh : rend les noms de $NOMS par pages de 100, la première seulement sans --paginate (comme la vraie)
FAUX_GH = """#!/bin/bash
case " $* " in *" --paginate "*) cat "$NOMS" ;; *) head -100 "$NOMS" ;; esac
"""


def charger(nom):
    with open(os.path.join(DOSSIER, nom), encoding="utf-8") as f:
        return yaml.safe_load(f)


def lister(tmp_path, etape, noms):
    """Exécute le vrai script « lister » de etape.yml et rend sa matrice."""
    script = charger("etape.yml")["jobs"]["lister"]["steps"][0]["run"]
    for k, v in {"inputs.etape": str(etape), "github.repository": "o/r", "github.run_id": "1"}.items():
        script = script.replace("${{ " + k + " }}", v)
    assert "${{" not in script
    (tmp_path / "gh").write_text(FAUX_GH)
    (tmp_path / "gh").chmod(0o755)
    (tmp_path / "liste").write_text("".join(n + "\n" for n in noms))
    sortie = tmp_path / "sortie"
    sortie.write_text("")
    subprocess.run(["bash", "-e", "-c", script], check=True, cwd=tmp_path, env={
        **os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}", "NOMS": str(tmp_path / "liste"),
        "GITHUB_OUTPUT": str(sortie), "MATRICE": '[{"pepiniere": "a", "partie": 1, "total": 1}]'})
    return json.loads(re.fullmatch(r"matrice=(.*)\n", sortie.read_text()).group(1))


def test_enchainement():
    jobs = charger("actualiser.yml")["jobs"]
    etapes = sorted(j for j in jobs if j.startswith("etape"))
    assert etapes == [f"etape{n}" for n in range(1, 10)]
    for n in range(1, 10):
        j = jobs[f"etape{n}"]
        assert j["with"]["etape"] == n and j["uses"] == "./.github/workflows/etape.yml" and j["secrets"] == "inherit"
        if n > 1:   # l'une après l'autre : un seul lecteur par site
            assert j["needs"] == ["lister", f"etape{n - 1}"]
            assert j["if"] == "always() && needs.lister.result == 'success'"
            assert "matrice" not in j["with"]
    assert jobs["bilan"]["needs"] == ["lister", "etape9"] and jobs["bilan"]["if"].startswith("always()")


def test_etape_sans_reste(tmp_path):
    assert lister(tmp_path, 6, ["releve-botanic-1-e5", "bilan-botanic-1-e5", "reste-botanic-1-2-e4"]) == []
    jobs = charger("etape.yml")["jobs"]
    for j in ("releve", "publier"):   # aucun relevé ni publication quand la matrice est vide
        assert "needs.lister.outputs.matrice != '[]'" in jobs[j]["if"]


def test_reste_au_dela_du_100e_fichier(tmp_path):
    noms = [f"{t}-pep{k}-1-e1" for k in range(72) for t in ("releve", "bilan")]
    assert lister(tmp_path, 2, noms + ["reste-plantesavenue-1-1-e1"]) == [
        {"pepiniere": "plantesavenue", "partie": 1, "total": 1}]


def test_reste_une_seule_fois_par_partie(tmp_path):
    noms = ["reste-botanic-1-2-e1", "reste-botanic-2-2-e1", "reste-botanic-2-2-e2"]
    assert [m["partie"] for m in lister(tmp_path, 2, noms)] == [1, 2]
    assert [m["partie"] for m in lister(tmp_path, 3, noms)] == [2]
