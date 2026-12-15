#!/usr/bin/env bash
# Publie sur la branche commune les relevés automatiques d'un dossier (fichiers <ID>.tsv/.json) et les ajoute
# à releves/a_importer.txt (la Sheet importe seule ceux absents de son registre). Appelé par les workflows.
# Relevés d'essai (<PREFIXE>-<date>-ESSAI, 15/12/2026) : publiés pour être lus, jamais ajoutés à la liste (non importés).
# Usage : outils/publier_releves.sh <dossier>
set -uo pipefail
DOSSIER="${1:?dossier manquant}"
BRANCHE="${BRANCHE:-claude/vibrant-keller-jibr76}"
ls "$DOSSIER"/*.json >/dev/null 2>&1 || { echo "Aucun relevé réussi."; exit 0; }
git config user.name "Relevé automatique"
git config user.email "actions@users.noreply.github.com"
for essai in 1 2 3 4 5; do
  git fetch -q origin "$BRANCHE" && git reset -q --hard "origin/$BRANCHE"
  cp "$DOSSIER"/*.tsv "$DOSSIER"/*.json releves/ 2>/dev/null
  # La liste garde les 2000 derniers relevés (lots de 100 plantes ; 15/12/2026 : 734 relevés en un run, 134 perdus avec 600) : la Sheet n'importe que ceux absents de son registre.
  { cat releves/a_importer.txt 2>/dev/null; ls "$DOSSIER"/*.json | xargs -n1 basename -s .json | grep -v -- '-ESSAI$'; } | awk '!vu[$0]++' | tail -2000 > liste.tmp
  mv liste.tmp releves/a_importer.txt
  git add releves
  if git diff --cached --quiet; then echo "Rien de nouveau à publier."; break; fi
  git commit -q -m "Relevé automatique du $(date +%F) : $(ls "$DOSSIER"/*.json | wc -l | tr -d ' ') relevé(s)"
  git push -q origin "HEAD:$BRANCHE" && break
  sleep $((essai * 15))
done
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  { echo "### Relevés publiés"; ls "$DOSSIER"/*.json | xargs -n1 basename -s .json | sed 's/^/- /'; } >> "$GITHUB_STEP_SUMMARY"
fi
