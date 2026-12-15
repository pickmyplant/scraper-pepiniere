# Consignes pour toute session Claude sur ce dépôt

Tout le travail est sur la branche `claude/vibrant-keller-jibr76` (`main` ne contient presque rien).

1. Au démarrage : `git fetch origin claude/vibrant-keller-jibr76` puis `git checkout claude/vibrant-keller-jibr76`
   (ou la fusionner dans la branche de la conversation). C'est la branche commune : elle contient tous les adaptateurs.
   **Toujours y publier le travail** avec `outils/publier.sh` après le commit (`outils/lot.sh` le fait tout seul).
2. **Map Graphify d'abord** (économie de tokens) : avant de lire un `.md` ou de fouiller le code, interroger `graphify-out/`
   (`pip install graphifyy` si la commande manque) : `graphify query "<3 ou 4 mots>" --budget 800`, `graphify section "<titre>"`,
   `graphify def <fonction>`, `graphify importers <fichier>` ; ne lire ensuite que le passage indiqué.
   Après un changement de code ou de docs : `python3 outils/graphify/construire-map.py` dans le même commit (si elle affiche
   « À relire : DEMARRAGE.md », mettre à jour `graphify-out/notions/DEMARRAGE.json`, puis `python3 outils/graphify/notions.py signer …`).
   Le site et la BDD ont leur map dans le dépôt `pickmyplant` (map réunie : `scripts/graphify/fusionner-maps.py` de ce dépôt-là).
3. Lire **seulement `DEMARRAGE.md`** sur cette branche (ou la seule section utile). PASSATION.md et le README uniquement en cas de doute précis.
4. Coordination (15/12/2026) : `COORDINATION.md` (la Sheet de coordination est archivée, ne plus la lire). Question à trancher :
   une ligne dans l'onglet Remarques de la BDD, « Qui fait le travail » = « Ugo (à trancher) ».
5. Extraire un lot sans lire la BDD : `python outils/extraire_lot.py P0xx P0yy` (lien de l'onglet Export dans
   `BDD_EXPORT_URL`, sinon le demander à l'utilisatrice ; ne jamais le commiter). Lancer : `outils/lot.sh <ID> <CSV>`.
   Nouvelle pépinière : compétence `.claude/skills/nouvel-adaptateur/SKILL.md` (à lire en entier, sur la branche commune).
6. Ne jamais écrire dans l'onglet Offres (l'utilisatrice importe avec le bouton). Rien de secret ni de personnel dans les commits.
7. Réponses concises : un résumé court et seulement les cas à vérifier.
