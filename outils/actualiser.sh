#!/usr/bin/env bash
# Relevé automatique complet d'une pépinière (toutes les plantes de la BDD), sans Claude, par lots de 100 plantes.
# Usage : outils/actualiser.sh <pepiniere> [partie total]
#   <pepiniere> : nom du fichier adapters/<pepiniere>.py
#   partie/total : pour les sites trop longs, ce job ne fait qu'un lot sur <total> (lots partie, partie+total, ...)
# Chaque lot réussi devient un relevé à part : releves/auto_ok/<PREFIXE>-<date>-AUTO-L<n>.tsv et .json
# (variétés nettoyées, statut Actif), envoyé même si un lot suivant échoue ou si le job est coupé.
# Lot en erreur : on passe au suivant. Site bloqué (code 2 : 403, 429, 503, captcha) : arrêt des lots restants.
# Site bloqué (01/12/2026) : le lot arrêté et les lots non lancés deviennent des relevés « Échec » sans aucune offre
# (releves/auto_ok/<ID>.json et un TSV vide) : la Sheet les note dans l'onglet Relevés (colonnes Résultat et Erreurs),
# sans rien remplacer dans Offres, et la page /admin/comparateur/ du site montre que le relevé est incomplet.
# Les lots ratés sont listés à la fin (relance à la main : outils/lot.sh <ID> data/plantes_<lot>.csv).
# Reprise (02/12/2026) : un lot déjà présent dans releves/auto_ok (téléchargé d'une étape précédente) est sauté.
# Temps limité : avec TEMPS_MAX_S (secondes), aucun lot n'est lancé s'il risque de dépasser (durée du plus long lot
# déjà fait + 20 %) ; les lots restants sont notés dans releves/reste/<pep>-<partie> et l'étape suivante du workflow
# les reprend (sortie 0 : ce n'est pas une erreur). Sans TEMPS_MAX_S : pas de limite (ordinateur de l'utilisatrice).
# Lot coupé (07/12/2026, Plantes Avenue L7 bloqué 3 h 30 puis job annulé : lots 7 à 11 perdus sans trace) : avec
# TEMPS_MAX_S, chaque lot est coupé (commande timeout) quand le temps restant est écoulé ; il est reporté avec les lots
# suivants à l'étape suivante (marque releves/auto_ok/<ID>.coupe, transmise avec les lots faits). Coupé une 2e fois :
# relevé « Échec » pour ce lot et passage au suivant.
# Publication lot par lot (Mac, 02/12/2026) : avec PUBLIER_CHAQUE_LOT=<copie de travail séparée>, chaque lot réussi est
# publié aussitôt (outils/publier_releves.sh lancé dans cette copie) : un arrêt ne fait perdre que le lot en cours.
# Refus temporaire (15/12/2026, Botanic 429 et Promesse de Fleurs 503 : tous les lots restants perdus) : core/http.py
# fait d'abord des pauses (5 puis 15 min, ou Retry-After) ; si le refus 429/503 persiste, run.py sort avec le code 3
# (sans fiche « Échec ») : avec TEMPS_MAX_S, le lot et les suivants sont reportés à l'étape suivante (marque
# releves/auto_ok/<ID>.bloque, transmise avec les lots faits), qui attend 30 min avant de le reprendre. Refusé une
# 2e fois (ou sans TEMPS_MAX_S) : relevé « Échec » et arrêt du site, comme pour un blocage (code 2).
# Ne fait ni commit ni push (.github/workflows/actualiser.yml s'en charge). Code 0 : tous les lots réussis.
set -uo pipefail
cd "$(dirname "$0")/.."
PEP="${1:?pépinière manquante}"; PARTIE="${2:-1}"; TOTAL="${3:-1}"
TAILLE_LOT="${TAILLE_LOT:-100}"   # modifiable pour un essai
# Essai d'une nouvelle pépinière (ESSAI=1, case « Essai » du workflow Mac) : les 10 premières plantes seulement,
# relevé <PREFIXE>-<date>-ESSAI, publié mais pas importé dans Offres (outils/publier_releves.sh, 15/12/2026)
ESSAI="${ESSAI:-}"; [ "$ESSAI" = "true" ] && ESSAI=1; [ "$ESSAI" = "false" ] && ESSAI=""
PREFIXE="$(grep -m1 '^PREFIXE' "adapters/$PEP.py" | cut -d'"' -f2)"
# Mise en service progressive (15/12/2026) : MISE_EN_SERVICE en tête de l'adaptateur (absent = auto).
# essai : toujours relevé en essai ; rodage : seulement le lot 1 (100 plantes), sauf lots choisis ; auto : tout.
PALIER="$(grep -m1 '^MISE_EN_SERVICE' "adapters/$PEP.py" | cut -d'"' -f2)"; PALIER="${PALIER:-auto}"
[ "$PALIER" = "essai" ] && ESSAI=1
[ "$PALIER" = "rodage" ] && [ -z "$ESSAI" ] && [ -z "${LOTS_CHOISIS:-}" ] && LOTS_CHOISIS=1 \
  && echo "$PEP en rodage : seulement le lot 1 (100 plantes)."
# Plantes de l'essai : data/essai/<pep>.txt (IDs que le site vend, choisis à la création de l'adaptateur), sinon les 10 premières
ESSAI_IDS=""; [ -n "$ESSAI" ] && [ -f "data/essai/$PEP.txt" ] && ESSAI_IDS="data/essai/$PEP.txt"
[ -n "$ESSAI" ] && TAILLE_LOT=10 && [ -n "$ESSAI_IDS" ] && TAILLE_LOT=1000
DATE="${DATE_RELEVE:-$(date +%F)}"   # date du début du run (étapes suivantes le lendemain : mêmes identifiants)
mkdir -p releves/auto_ok
python outils/extraire_lot.py P001 P999999 > /dev/null || exit 1   # bilan non affiché (liste des numéros libres très longue)

# Découpe en lots de 100 plantes (dans l'ordre de l'export) : data/auto_<PEP>_L<n>.csv ; affiche « n premier dernier »
LOTS="$(python - "data/plantes_P001-P999999.csv" "$PEP" "$TAILLE_LOT" "$PARTIE" "$TOTAL" "$ESSAI_IDS" <<'PY'
import csv, re, sys
chemin, pep, taille, partie, total = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
lignes = list(csv.reader(open(chemin, encoding="utf-8")))
tete, corps = lignes[0], lignes[1:]
if sys.argv[6]:   # essai sur une liste d'IDs (un par ligne, commentaires après #)
    ids = set(re.findall(r"\bP\d+\b", re.sub(r"#.*", "", open(sys.argv[6], encoding="utf-8").read())))
    corps = [l for l in corps if l and l[0] in ids]
for n, i in enumerate(range(0, len(corps), taille), start=1):
    if (n - 1) % total != partie - 1: continue
    lot = corps[i:i + taille]
    csv.writer(open(f"data/auto_{pep}_L{n}.csv", "w", encoding="utf-8", newline="")).writerows([tete] + lot)
    print(n, lot[0][0], lot[-1][0])
PY
)" || exit 1
[ -n "$ESSAI" ] && LOTS="$(head -1 <<< "$LOTS")"
# Relance ciblée (16/12/2026) : LOTS_CHOISIS="9,11,13" ne relève que ces lots (entrée « botanic:9,11,13 » du workflow).
# Le choix est gardé dans releves/auto_ok/FILTRE-<pép>-<partie>.txt, transmis aux étapes suivantes avec les lots faits.
FILTRE_F="releves/auto_ok/FILTRE-$PEP-$PARTIE.txt"
[ -z "${LOTS_CHOISIS:-}" ] && [ -f "$FILTRE_F" ] && LOTS_CHOISIS="$(cat "$FILTRE_F")"
if [ -n "${LOTS_CHOISIS:-}" ]; then
  echo "$LOTS_CHOISIS" > "$FILTRE_F"
  LOTS="$(awk -v l=",${LOTS_CHOISIS// /}," 'index(l, "," $1 ",")' <<< "$LOTS")"
fi
TOUS_LES_LOTS="$(awk '{print $1}' <<< "$LOTS" | tr '\n' ' ')"

OK=(); RATES=(); BLOQUE=""; RESTE=(); DEBUT=$SECONDS; PLUS_LONG=0
TEMPS_MAX_S="${TEMPS_MAX_S:-0}"
# Relevé « Échec » d'un lot non lancé (site bloqué plus tôt) : fiche sans offre, pour l'onglet Relevés
echec_non_lance() {
  python - "$1" "$2" "$3" "$PEP" "${4:-Lot non lancé : site bloqué.}" \
    "${5:-Non lancé, site bloqué sur un lot précédent : $2 à $3 non relevées}" <<'PY'
import csv, datetime as dt, json, sys
sys.path.insert(0, ".")
from core.export import COLONNES
rid, premier, dernier, pep, remarques, erreurs = sys.argv[1:7]
nom = pep
for l in open(f"adapters/{pep}.py", encoding="utf-8"):
    if l.startswith("NOM"):
        nom = l.split("=", 1)[1].strip().strip('"').strip("'")
        break
tsv = f"releves/auto_ok/{rid}.tsv"
csv.writer(open(tsv, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerow(COLONNES)
json.dump({"releve": rid, "pepiniere": nom, "date": dt.date.today().strftime("%d/%m/%Y"), "par": "Automatique",
           "plantes": [], "nb_lignes": 0, "fichier": tsv.replace("auto_ok/", ""), "branche": "", "remarques": remarques,
           "resultat": "Échec", "erreurs": erreurs},
          open(f"releves/auto_ok/{rid}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PY
}
while read -r N PREMIER DERNIER; do
  [ -n "$N" ] || continue
  ID="$PREFIXE-$DATE-AUTO-L$N"; [ -n "$ESSAI" ] && ID="$PREFIXE-$DATE-ESSAI"; CSV="data/auto_${PEP}_L$N.csv"
  if [ -f "releves/auto_ok/$ID.json" ]; then echo "=== Lot $N déjà fait ($ID)"; continue; fi
  if [ "$TEMPS_MAX_S" -gt 0 ] && [ -z "$BLOQUE" ] && { [ "${#RESTE[@]}" -gt 0 ] || \
       [ $(( SECONDS - DEBUT + PLUS_LONG * 12 / 10 )) -gt "$TEMPS_MAX_S" ]; }; then
    RESTE+=("$N"); continue
  fi
  if [ -n "$BLOQUE" ]; then
    RATES+=("$ID ($PREMIER-$DERNIER) : non lancé, site bloqué")
    echec_non_lance "$ID" "$PREMIER" "$DERNIER"
    continue
  fi
  if [ "$TEMPS_MAX_S" -gt 0 ] && [ -f "releves/auto_ok/$ID.bloque" ]; then
    echo "Lot $N refusé à l'étape précédente (429/503) : attente de 30 min avant de le reprendre."
    sleep 1800
  fi
  echo "=== Lot $N : $PREMIER à $DERNIER ($ID)"
  T0=$SECONDS
  lancer_lot() {
    if [ "$TEMPS_MAX_S" -gt 0 ]; then   # coupé au bout du temps restant (sinon le job entier est annulé sans rien garder)
      LIMITE=$(( TEMPS_MAX_S - (SECONDS - DEBUT) )); [ "$LIMITE" -lt 60 ] && LIMITE=60
      timeout -k 60 "$LIMITE" python run.py --pepiniere "$PEP" --plantes "$CSV" --releve "$ID" --par "Automatique" --silencieux
    else
      python run.py --pepiniere "$PEP" --plantes "$CSV" --releve "$ID" --par "Automatique" --silencieux
    fi
  }
  lancer_lot
  CODE=$?
  # Refus 429/503 persistant (code 3) : une 2e tentative dans le même job après 30 min, sans attendre la fin des autres
  # jobs de l'étape, s'il reste assez de temps (au moins 1 h de plus que le lot le plus long déjà fait) ; sinon le lot
  # est reporté à l'étape suivante (plus bas).
  if [ "$CODE" -eq 3 ] && [ ! -f "releves/auto_ok/$ID.bloque" ]; then
    RESTANT=$(( TEMPS_MAX_S - (SECONDS - DEBUT) )); BESOIN=$(( 1800 + 3600 + PLUS_LONG * 12 / 10 ))
    if [ "$TEMPS_MAX_S" -eq 0 ] || [ "$RESTANT" -gt "$BESOIN" ]; then
      echo "Lot $N refusé (429/503) : nouvelle tentative dans ce job après 30 min."
      rm -f "releves/$ID.tsv" "releves/$ID.json" "releves/${ID}_anomalies.tsv"
      sleep 1800; T0=$SECONDS
      lancer_lot
      CODE=$?
      [ "$CODE" -eq 3 ] && touch "releves/auto_ok/$ID.bloque"   # déjà réessayé ici : au prochain refus, « Échec »
    fi
  fi
  if [ "$TEMPS_MAX_S" -gt 0 ] && { [ "$CODE" -eq 124 ] || [ "$CODE" -eq 137 ]; }; then
    rm -f "releves/$ID.tsv" "releves/$ID.json" "releves/${ID}_anomalies.tsv"
    if [ -f "releves/auto_ok/$ID.coupe" ]; then
      echo "Lot $N coupé une 2e fois ($(( SECONDS - T0 )) s) : relevé « Échec », lot suivant."
      rm -f "releves/auto_ok/$ID.coupe"
      echec_non_lance "$ID" "$PREMIER" "$DERNIER" "Lot coupé deux fois : trop long ou bloqué." \
        "Lot coupé deux fois (temps dépassé, site très lent ou bloqué) : $PREMIER à $DERNIER non relevées"
      RATES+=("$ID ($PREMIER-$DERNIER) : coupé deux fois (temps)")
    else
      echo "Lot $N coupé au bout de $(( SECONDS - T0 )) s : repris à l'étape suivante avec les lots restants."
      touch "releves/auto_ok/$ID.coupe"; RESTE+=("$N")
    fi
    continue
  fi
  if [ "$CODE" -eq 3 ]; then   # refus 429/503 resté après les pauses de core/http.py
    rm -f "releves/$ID.tsv" "releves/$ID.json" "releves/${ID}_anomalies.tsv"
    if [ "$TEMPS_MAX_S" -gt 0 ] && [ ! -f "releves/auto_ok/$ID.bloque" ]; then
      echo "Lot $N refusé (429/503) : repris à l'étape suivante avec les lots restants."
      touch "releves/auto_ok/$ID.bloque"; RESTE+=("$N")
    else
      echo "Lot $N refusé (429/503) une 2e fois : relevé « Échec »."
      rm -f "releves/auto_ok/$ID.bloque"
      echec_non_lance "$ID" "$PREMIER" "$DERNIER" "Lot arrêté : le site refuse l'accès (429/503 persistant)." \
        "Refus temporaire (429/503) persistant : $PREMIER à $DERNIER non relevées"
      RATES+=("$ID ($PREMIER-$DERNIER) : refus 429/503 persistant")
      BLOQUE=1; echo "ARRÊT : site bloqué (refus 429/503 persistant), lots suivants non lancés."
    fi
    continue
  fi
  [ $(( SECONDS - T0 )) -gt "$PLUS_LONG" ] && PLUS_LONG=$(( SECONDS - T0 ))
  if [ "$CODE" -eq 0 ] && python outils/corriger_offres.py --releve "releves/$ID.tsv" --actif; then
    python outils/resume.py "releves/$ID.tsv"
    mv "releves/$ID.tsv" "releves/$ID.json" releves/auto_ok/
    rm -f "releves/${ID}_anomalies.tsv"
    OK+=("$ID")
    if [ -n "${PUBLIER_CHAQUE_LOT:-}" ]; then
      rm -rf releves/un_lot && mkdir -p releves/un_lot && cp "releves/auto_ok/$ID.tsv" "releves/auto_ok/$ID.json" releves/un_lot/
      ( cd "$PUBLIER_CHAQUE_LOT" && "$OLDPWD/outils/publier_releves.sh" "$OLDPWD/releves/un_lot" ) || echo "Publication de $ID échouée (refaite à la fin du site)."
    fi
  else
    if [ "$CODE" -eq 2 ] && [ -f "releves/$ID.json" ]; then
      # Fiche « Échec » écrite par run.py (aucune offre) : transmise à la Sheet comme trace
      mv "releves/$ID.tsv" "releves/$ID.json" releves/auto_ok/
      rm -f "releves/${ID}_anomalies.tsv"
    else
      rm -f "releves/$ID.tsv" "releves/$ID.json" "releves/${ID}_anomalies.tsv"
    fi
    RATES+=("$ID ($PREMIER-$DERNIER) : code $CODE")
    [ "$CODE" -eq 2 ] && BLOQUE=1 && echo "ARRÊT : site bloqué (code 2), lots suivants non lancés."
  fi
done <<< "$LOTS"
rm -f data/auto_"${PEP}"_L*.csv

BILAN="$PEP : ${#OK[@]} lot(s) réussi(s), ${#RATES[@]} raté(s)"
if [ "${#RESTE[@]}" -gt 0 ]; then
  mkdir -p releves/reste && echo "${RESTE[*]}" > "releves/reste/$PEP-$PARTIE"
  BILAN="$BILAN, ${#RESTE[@]} reporté(s) à l'étape suivante (temps) : lots ${RESTE[*]}"
fi
echo "$BILAN"
for r in "${RATES[@]+"${RATES[@]}"}"; do echo "  raté : $r"; done
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  { echo "### $BILAN"; for r in "${RATES[@]+"${RATES[@]}"}"; do echo "- raté : $r"; done; } >> "$GITHUB_STEP_SUMMARY"
fi
# Essai (15/12/2026) : verdict lisible dans le résumé du run, pour décider GitHub ou Mac, puis le passage en rodage
if [ -n "$ESSAI" ]; then
  VERDICT="$(python outils/verdict_essai.py "releves/auto_ok/$PREFIXE-$DATE-ESSAI.json" "$PEP" "${BLOQUE:+1}")"
  echo "$VERDICT"
  [ -n "${GITHUB_STEP_SUMMARY:-}" ] && echo "**$VERDICT**" >> "$GITHUB_STEP_SUMMARY"
fi
# Bilan de cette étape pour le résumé de fin de run (outils/bilan_run.py), publié en artefact par etape.yml
{ for i in "${OK[@]+"${OK[@]}"}"; do echo "OK $i"; done
  for r in "${RATES[@]+"${RATES[@]}"}"; do echo "RATE $r"; done
  for n in "${RESTE[@]+"${RESTE[@]}"}"; do echo "RESTE $n"; done
  echo "LOTS $TOUS_LES_LOTS"; } | python outils/bilan_run.py ecrire "$PEP" "$PARTIE" "$TOTAL" "${ETAPE:-0}" "${BLOQUE:+1}"
[ -n "$BLOQUE" ] && exit 2
[ "${#RATES[@]}" -eq 0 ] || exit 1
