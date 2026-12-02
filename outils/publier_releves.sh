#!/usr/bin/env bash
# Publie sur la branche commune les relevés automatiques d'un dossier (fichiers <ID>.tsv/.json) et les ajoute
# à releves/a_importer.txt (la Sheet importe seule ceux absents de son registre). Appelé par les workflows.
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
  # La liste garde les 600 derniers relevés (lots de 100 plantes) : la Sheet n'importe que ceux absents de son registre.
  { cat releves/a_importer.txt 2>/dev/null; ls "$DOSSIER"/*.json | xargs -n1 basename -s .json; } | awk '!vu[$0]++' | tail -600 > liste.tmp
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
