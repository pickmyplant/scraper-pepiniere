/**
 * Bouton « Importer un relevé » pour la Google Sheet BDD Plante.
 *
 * À coller une fois dans la Sheet : Extensions > Apps Script, remplacer le contenu de Code.gs,
 * enregistrer, puis recharger la Sheet. Un menu « Relevés » apparaît.
 *
 * Ce que fait l'import (sans que Claude ait à recopier les lignes) :
 *  1. lit sur GitHub releves/<ID>.json (fiche du relevé) et le TSV associé ;
 *  2. refuse si ce relevé figure déjà dans l'onglet « Relevés » ;
 *  3. si la même pépinière (ou « <pépinière> - <fournisseur> ») a déjà des lignes pour ces plantes dans « Offres » (mise à jour),
 *     demande confirmation puis supprime ces anciennes lignes ;
 *  4. ajoute toutes les nouvelles lignes en un seul bloc en bas de « Offres » ;
 *  5. ajoute une ligne dans « Relevés » ;
 *  (Depuis le 15/12/2026, plus aucune écriture dans la Sheet de coordination : elle est archivée, la coordination
 *  est dans le dépôt, COORDINATION.md.)
 *
 * Le jeton GitHub (lecture seule, dépôt pickmyplant/scraper-pepiniere) est stocké dans les
 * propriétés du script via le menu « Relevés > Configurer le jeton GitHub ». Il n'est jamais écrit
 * dans la Sheet ni dans le dépôt.
 */

var DEPOT = 'pickmyplant/scraper-pepiniere';
var BRANCHE_PAR_DEFAUT = 'claude/vibrant-keller-jibr76';
var ONGLET_OFFRES = 'Offres';
var ONGLET_REGISTRE = 'Relevés';
var COLONNES = ['ID', 'Plante', 'Variété', 'Pépinière', 'Lien du produit', 'Prix', 'Devise', 'Contenant',
  'Disponibilité', 'Frais de port', 'Relevé le', 'Lien affilié', 'Statut', 'Notes', 'Nom latin',
  'Hauteur ou forme', 'Lot', 'Expédié de', 'Quantité', 'Type de produit', 'Circonférence du tronc', 'Âge', 'Couleur'];   // Lot (Q, 19/11/2026) : « N ; prix du lot » si vendu seulement par lot ;
  // Expédié de (R, 20/11/2026) : lieu d'expédition (Plantes Avenue, un port par lieu)
  // Quantité (S) et Type de produit (T) (20/12/2026) : « 100 graines » ou « 10 g » ; Plants, Graines ou
  // « Bulbes, racines et lots ». Ajouter ces deux titres en S1 et T1 de l'onglet Offres avant d'importer.
  // Circonférence du tronc (U) et Âge (V) (22/12/2026) : « 12-14 cm », « 2 ans », vides si la page ne le dit pas.
  // Couleur (W) (22/12/2026) : couleur vendue sans être une variété (« Blanc », la Variété reste « Espèce type »).
  // Les titres de la ligne 1 d'Offres doivent être ceux de COLONNES, sinon rien n'est importé ni effacé (verifierTitres_).
var COL_PRIX = 5;   // index 0 dans COLONNES
var COL_DATE = 10;
var COL_NOTES = 13;
var COL_COULEUR = 22;
var COL_FRAIS = 9;  // J, voir ci-dessous
// Frais de port (J) : écrits depuis le relevé (port de l'offre achetée seule) depuis le 23/11/2026 ; J1 = simple
// en-tête (l'ancienne formule ARRAYFORMULA de J1, qui lisait Pépinières!K, est retirée). Règles complètes : onglet Livraison.

/**
 * Dernière ligne réellement remplie, d'après la colonne A (ID). getLastRow() compte aussi les
 * cellules où une formule renvoie "" (ex. formule tirée jusqu'en bas de la colonne J).
 */

/**
 * Lignes d'Offres de la pépinière du relevé : même nom, ou « <pépinière> - <fournisseur> » (20/11/2026 :
 * Botanic note « Botanic - La Bambouseraie » pour les plantes livrées par un fournisseur ; ces lignes sont
 * remplacées avec le relevé Botanic).
 */
/* Correctif du 22/12/2026 (offres perdues à l'import). outils/corriger_offres.py range des offres dans une autre fiche
 * (« Déplacé depuis P614 » : relevée avec P614, rangée en P1041) et ajoute cette fiche à la fin de fiche.plantes. L'import
 * effaçait alors toutes les offres de P1041, sans l'avoir relevée ; et le lot de P1041 effaçait les offres venues de P614.
 * Règle : une ligne appartient à la plante du relevé d'où elle vient ; un relevé n'efface que les lignes des plantes
 * qu'il a vraiment relevées. Le résultat ne dépend plus de l'ordre des imports. */

/** Plante du relevé d'où vient une ligne : « Déplacé depuis P614 » -> P614 (premier déplacement), sinon son ID. */
function origine_(id, notes) {
  var m = String(notes || '').match(/Déplacé depuis (P\d+)/);
  return m ? m[1] : String(id).trim();
}

/** Plantes vraiment relevées : fiche.plantes sans les fiches d'arrivée ajoutées à la fin (toutes leurs lignes sont
 *  « Déplacé depuis » ; une plante relevée sans offre a sa ligne « Non trouvé »). */
function plantesRelevees_(plantes, lignes) {
  var arrivee = {};
  lignes.forEach(function (l) {
    var id = String(l[0]).trim(), venue = origine_(id, l[COL_NOTES]) !== id;
    arrivee[id] = venue && arrivee[id] !== false;
  });
  var fin = plantes.length;
  while (fin > 0 && arrivee[plantes[fin - 1]]) fin--;
  return plantes.slice(0, fin);
}

/** Date en nombre (20261222), depuis une cellule (Date) ou « 22/12/2026 » ; 0 si vide. */
function jour_(v) {
  if (v && v.getTime) return v.getFullYear() * 10000 + (v.getMonth() + 1) * 100 + v.getDate();
  var m = String(v || '').match(/^(\d{2})\/(\d{2})\/(\d{4})/);
  return m ? Number(m[3] + m[2] + m[1]) : 0;
}

/** Date de campagne, dans l'identifiant (MPE-2026-12-20-AUTO-L7 -> 20261220) ; 0 si absente. */
function campagne_(id) {
  var m = String(id).match(/(\d{4})-(\d{2})-(\d{2})/);
  return m ? Number(m[1] + m[2] + m[3]) : 0;
}

/**
 * Relevés importés ensemble (22/12/2026) : pour une pépinière et une plante relevée, seul le plus récent compte (date du
 * relevé, puis de la campagne, puis place dans la liste). Renvoie {« pépinière<tab>plante » : relevé}.
 */
function plusRecents_(releves) {
  var res = {};
  releves.forEach(function (x) {
    plantesRelevees_(x.fiche.plantes, x.lignes).forEach(function (p) {
      var k = x.fiche.pepiniere + '\t' + p, y = res[k];
      var ecart = y ? jour_(x.fiche.date) - jour_(y.fiche.date) || campagne_(x.id) - campagne_(y.id) : 0;
      if (ecart >= 0) res[k] = x;
    });
  });
  return res;
}

function memePepiniere_(nom, pepiniere) {
  return nom === pepiniere || nom.indexOf(pepiniere + ' - ') === 0;
}

function derniereLigne_(onglet) {
  var max = onglet.getMaxRows();
  var col = onglet.getRange(1, 1, max, 1).getValues();
  for (var i = max - 1; i >= 0; i--) {
    if (String(col[i][0]).trim() !== '') return i + 1;
  }
  return 1;
}

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Relevés')
    .addItem('Importer un relevé…', 'importerReleve')
    .addItem('Appliquer des corrections d\'offres…', 'appliquerCorrections')
    .addItem('Ajouter des variétés aux fiches…', 'ajouterVarietes')
    .addItem('Activer l\'import automatique', 'activerImportAuto')
    .addItem('Arrêter l\'import automatique', 'arreterImportAuto')
    .addItem('Configurer le jeton GitHub…', 'configurerJeton')
    .addToUi();
  try {   // l'import automatique n'a pas d'écran : le message s'affiche à l'ouverture de la Sheet
    var faux = titresFaux_(SpreadsheetApp.getActiveSpreadsheet().getSheetByName(ONGLET_OFFRES));
    if (faux) SpreadsheetApp.getActiveSpreadsheet().toast(faux, 'Import en attente : titres de l\'onglet Offres', -1);
  } catch (e) { /* onglet absent */ }
}

function configurerJeton() {
  var ui = SpreadsheetApp.getUi();
  var r = ui.prompt('Jeton GitHub',
    'Collez un jeton GitHub en lecture seule (« fine-grained token », accès Contents : Read-only, ' +
    'dépôt ' + DEPOT + ').', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  PropertiesService.getScriptProperties().setProperty('GITHUB_TOKEN', r.getResponseText().trim());
  ui.alert('Jeton enregistré dans les propriétés du script.');
}

function lireGithub_(chemin, branche) {
  var url = 'https://api.github.com/repos/' + DEPOT + '/contents/' + encodeURI(chemin) +
    '?ref=' + encodeURIComponent(branche);
  var rep = UrlFetchApp.fetch(url, {headers: enTetes_(), muteHttpExceptions: true});
  if (rep.getResponseCode() !== 200) {
    throw new Error('GitHub ' + rep.getResponseCode() + ' pour ' + chemin + ' (branche ' + branche + ')');
  }
  return rep.getContentText('UTF-8');
}

/** Titres de l'onglet Offres qui ne sont pas ceux de COLONNES : « U1 : « Âge » au lieu de « … » » ; '' si tout est bon. */
function titresFaux_(onglet) {
  var lire = function (x) { return String(x == null ? '' : x).split('\n')[0].replace(/[\s\u00a0]+/g, ' ').trim(); };
  var vus = onglet.getRange(1, 1, 1, Math.min(COLONNES.length, onglet.getMaxColumns())).getValues()[0].map(lire);
  return COLONNES.map(function (t, i) {
    if ((vus[i] || '').toLowerCase() === t.toLowerCase()) return '';
    return String.fromCharCode(65 + i) + '1 : écrire « ' + t + ' »' + (vus[i] ? ' (aujourd\'hui « ' + vus[i] + ' »)' : ' (vide aujourd\'hui)');
  }).filter(String).join(' ; ');
}

/** Refuse l'import AVANT de lire ou d'effacer quoi que ce soit si les titres ne correspondent pas (22/12/2026). Le relevé n'est
 *  pas noté dans l'onglet Relevés : il est importé tout seul à l'exécution qui suit la correction des titres. */
function verifierTitres_(onglet) {
  var faux = titresFaux_(onglet);
  if (faux) throw new Error('Titres de l\'onglet Offres à corriger, rien n\'a été importé ni effacé. ' + faux);
}

function convertirLigne_(cellules) {
  var v = cellules.slice(0, COLONNES.length);
  while (v.length < COLONNES.length) v.push('');
  var prix = String(v[COL_PRIX]).trim();
  if (prix) v[COL_PRIX] = Number(prix.replace(',', '.'));
  var port = String(v[COL_FRAIS]).trim();
  if (/^\d+(?:[,.]\d+)?$/.test(port)) v[COL_FRAIS] = Number(port.replace(',', '.'));
  var d = String(v[COL_DATE]).match(/^(\d{2})\/(\d{2})\/(\d{4})$/);
  if (d) v[COL_DATE] = new Date(Number(d[3]), Number(d[2]) - 1, Number(d[1]), 12);  // midi : pas de décalage de fuseau
  return v;
}

function lireTsv_(texte) {
  var lignes = texte.replace(/\r/g, '').split('\n').filter(function (l) { return l.length > 0; });
  var entete = lignes[0].split('\t');
  // les relevés d'avant les colonnes Lot et Expédié de (16 à 22 colonnes) restent importables : colonnes vides
  if ([0, 1, 2, 3, 4, 5, 6, 7].every(function (k) { return entete.join('|') !== COLONNES.slice(0, COLONNES.length - k).join('|'); })) {
    throw new Error('En-tête du TSV inattendu : ' + entete.join(', '));
  }
  return lignes.slice(1).map(function (l) { return convertirLigne_(l.split('\t')); });
}

function plages_(numeros) {
  // [5,6,7,10] -> [[5,3],[10,1]] (début, nombre), triées de bas en haut pour la suppression
  numeros.sort(function (a, b) { return a - b; });
  var res = [];
  numeros.forEach(function (n) {
    var der = res[res.length - 1];
    if (der && n === der[0] + der[1]) der[1]++; else res.push([n, 1]);
  });
  return res.reverse();
}

function enTetes_() {
  var jeton = PropertiesService.getScriptProperties().getProperty('GITHUB_TOKEN');
  if (!jeton) throw new Error('Jeton GitHub absent : menu Relevés > Configurer le jeton GitHub.');
  return {Authorization: 'Bearer ' + jeton, Accept: 'application/vnd.github.raw'};
}

/** Toutes les branches du dépôt (chaque conversation Claude pousse sur la sienne). */
function listerBranches_() {
  var noms = [], page = 1;
  while (page < 20) {
    var rep = UrlFetchApp.fetch('https://api.github.com/repos/' + DEPOT + '/branches?per_page=100&page=' + page,
      {headers: enTetes_(), muteHttpExceptions: true});
    if (rep.getResponseCode() !== 200) throw new Error('GitHub ' + rep.getResponseCode() + ' (liste des branches)');
    var lot = JSON.parse(rep.getContentText('UTF-8'));
    lot.forEach(function (b) { noms.push(b.name); });
    if (lot.length < 100) break;
    page++;
  }
  return noms;
}

/**
 * Trouve la branche qui contient releves/<id>.json : branche par défaut d'abord, sinon toutes les
 * branches (requêtes groupées). Si plusieurs branches ont des versions différentes, on demande ID@branche.
 */
function trouverReleve_(id) {
  var chemin = 'releves/' + id + '.json';
  try {
    return {branche: BRANCHE_PAR_DEFAUT, fiche: JSON.parse(lireGithub_(chemin, BRANCHE_PAR_DEFAUT))};
  } catch (e) { /* pas sur la branche par défaut : on cherche ailleurs */ }
  var branches = listerBranches_().filter(function (b) { return b !== BRANCHE_PAR_DEFAUT; });
  var tetes = enTetes_();
  var reps = UrlFetchApp.fetchAll(branches.map(function (b) {
    return {url: 'https://api.github.com/repos/' + DEPOT + '/contents/' + encodeURI(chemin) +
      '?ref=' + encodeURIComponent(b), headers: tetes, muteHttpExceptions: true};
  }));
  var trouves = [], versions = {};
  reps.forEach(function (rep, i) {
    if (rep.getResponseCode() !== 200) return;
    var texte = rep.getContentText('UTF-8');
    trouves.push({branche: branches[i], fiche: JSON.parse(texte)});
    versions[texte] = true;
  });
  if (!trouves.length) throw new Error('Relevé ' + id + ' introuvable sur toutes les branches (pas encore poussé ?)');
  if (Object.keys(versions).length > 1) {
    throw new Error('Plusieurs versions différentes de ' + id + ' : saisir ID@branche parmi ' +
      trouves.map(function (t) { return t.branche; }).join(', '));
  }
  // Même contenu partout : on préfère la branche où le relevé a été fait.
  var origine = trouves.filter(function (t) { return t.branche === t.fiche.branche; })[0];
  return origine || trouves[0];
}

function importerReleve() {
  var ui = SpreadsheetApp.getUi();
  var r = ui.prompt('Importer un relevé',
    'Identifiant du relevé (ex. PLF-2026-11-06-A4). La branche est trouvée automatiquement ' +
    '(ID@branche pour la forcer).', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  // Tolère les copier-coller : parenthèses, guillemets, crochets, espaces, « .json » final.
  var saisie = r.getResponseText().replace(/[()\[\]{}"'`«»\s]/g, '').replace(/\.json$/, '');
  var id = saisie.split('@')[0];
  var brancheForcee = saisie.indexOf('@') > 0 ? saisie.split('@')[1] : '';
  importerUn_(id, brancheForcee, ui);
}

/** Import d'un relevé ; ui absent = import automatique, sans question (voir importerNouveauxReleves). */
function importerUn_(id, brancheForcee, ui) {
  var verrou = LockService.getDocumentLock();
  verrou.waitLock(30000);
  try {
    var classeur = SpreadsheetApp.getActiveSpreadsheet();
    var offres = classeur.getSheetByName(ONGLET_OFFRES);
    var registre = classeur.getSheetByName(ONGLET_REGISTRE);
    verifierTitres_(offres);

    var trouve = brancheForcee
      ? {branche: brancheForcee, fiche: JSON.parse(lireGithub_('releves/' + id + '.json', brancheForcee))}
      : trouverReleve_(id);
    var branche = trouve.branche, fiche = trouve.fiche;
    var lignes = lireTsv_(lireGithub_(fiche.fichier, branche));
    if (lignes.length !== fiche.nb_lignes) {
      throw new Error('Le TSV contient ' + lignes.length + ' lignes, la fiche en annonce ' + fiche.nb_lignes);
    }

    // 1. Relevé déjà importé ?
    var nbReg = registre.getLastRow();
    var ids = nbReg > 1 ? registre.getRange(2, 1, nbReg - 1, 1).getValues().map(function (x) { return x[0]; }) : [];
    if (ids.indexOf(id) >= 0) {
      if (ui) ui.alert('Le relevé ' + id + ' est déjà dans l\'onglet « Relevés ». Rien n\'a été importé.');
      return 'déjà importé';
    }

    // 2. Mise à jour : anciennes lignes de cette pépinière pour ces plantes
    var plantes = {};
    plantesRelevees_(fiche.plantes, lignes).forEach(function (p) { plantes[p] = true; });
    var nbOff = derniereLigne_(offres);
    var anciennes = [];
    if (nbOff > 1) {
      var colA = offres.getRange(2, 1, nbOff - 1, 1).getValues();
      var colD = offres.getRange(2, 4, nbOff - 1, 1).getValues();
      var colN = offres.getRange(2, COL_NOTES + 1, nbOff - 1, 1).getValues();
      for (var i = 0; i < colA.length; i++) {
        if (plantes[origine_(colA[i][0], colN[i][0])] && memePepiniere_(String(colD[i][0]).trim(), fiche.pepiniere)) {
          anciennes.push(i + 2);
        }
      }
    }
    var message = lignes.length + ' ligne(s) ' + fiche.pepiniere + ' à ajouter (relevé ' + id + ').';
    if (anciennes.length) {
      message += '\n\nMISE À JOUR : ' + anciennes.length + ' ancienne(s) ligne(s) ' + fiche.pepiniere +
        ' pour ces plantes seront supprimées et remplacées.';
    }
    if (ui && ui.alert('Confirmer l\'import', message + '\n\nContinuer ?', ui.ButtonSet.YES_NO) !== ui.Button.YES) return 'annulé';

    plages_(anciennes).forEach(function (p) { offres.deleteRows(p[0], p[1]); });

    // 3. Ajout en un seul bloc (rien à ajouter pour un relevé « Échec » : site bloqué, aucune offre)
    var debut = derniereLigne_(offres) + 1;
    if (lignes.length) {
    if (debut + lignes.length - 1 > offres.getMaxRows()) {
      offres.insertRowsAfter(offres.getMaxRows(), debut + lignes.length - 1 - offres.getMaxRows());
    }
    // Toutes les colonnes, frais de port (J) compris.
    offres.getRange(debut, 1, lignes.length, COLONNES.length).setValues(lignes);
    offres.getRange(debut, COL_DATE + 1, lignes.length, 1).setNumberFormat('dd/MM/yyyy');
    }
    var fin = debut + lignes.length - 1;

    // 4. Registre
    var remarques = fiche.remarques || '';
    if (anciennes.length) {
      remarques = (remarques ? remarques + ' ' : '') + 'Mise à jour : ' + anciennes.length +
        ' ancienne(s) ligne(s) ' + fiche.pepiniere + ' supprimée(s).';
    }
    var d = fiche.date.split('/');
    // Colonnes J « Résultat » (Complet, Partiel, Échec) et K « Erreurs » (01/12/2026), lues par la page
    // /admin/comparateur/ du site. Fiche d'avant cette date : Partiel si des plantes étaient en erreur, sinon vide.
    var resultat = fiche.resultat || (/Non relevées \(erreur/.test(fiche.remarques || '') ? 'Partiel' : '');
    registre.appendRow([id, fiche.pepiniere, new Date(Number(d[2]), Number(d[1]) - 1, Number(d[0]), 12),
      fiche.par, fiche.plantes.join(', '), lignes.length ? debut + '-' + fin : '—', lignes.length,
      fiche.fichier + ' (branche ' + branche + ')', remarques, resultat, fiche.erreurs || '']);
    registre.getRange(registre.getLastRow(), 3).setNumberFormat('dd/MM/yyyy');

    if (ui) ui.alert('Import terminé : lignes ' + debut + ' à ' + fin + ' de « Offres »' +
      (anciennes.length ? ', ' + anciennes.length + ' ancienne(s) ligne(s) remplacée(s)' : '') + '.');
    return 'importé';
  } catch (e) {
    if (!ui) throw e;
    ui.alert('Import interrompu, rien n\'a été écrit après l\'erreur : ' + e.message);
  } finally {
    verrou.releaseLock();
  }
}


/* ------------------------------------------------------------------------------------------------
 * Corrections de l'onglet Offres et ajout de variétés dans Fiches (fichiers corrections/<ID>*.tsv,
 * produits par outils/corriger_offres.py et outils/decrire_varietes.py, sur la branche commune).
 * ---------------------------------------------------------------------------------------------- */

function demanderCorrection_(titre) {
  var ui = SpreadsheetApp.getUi();
  var r = ui.prompt(titre, 'Identifiant des corrections (ex. CORR-2026-11-15-A1) :', ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return null;
  return r.getResponseText().trim();
}

function tableau_(texte) {
  return texte.split('\n').filter(function (l) { return l !== ''; }).map(function (l) { return l.split('\t'); });
}

function dejaFait_(cle) {
  return PropertiesService.getScriptProperties().getProperty(cle) === 'oui';
}

/**
 * Modifie ou supprime des lignes d'Offres. Une ligne est reconnue par ID + Pépinière + Lien + Variété + Hauteur ou forme.
 * Seules les colonnes ID, Plante, Variété, Statut, Notes (ajouts), Nom latin, Hauteur ou forme sont réécrites
 * (prix, dates et frais de port ne sont pas touchés). Crée aussi les fiches d'hybrides de <ID>_plantes.tsv.
 */
function appliquerCorrections() {
  var ui = SpreadsheetApp.getUi();
  var id = demanderCorrection_('Corrections d\'offres');
  if (!id) return;
  if (dejaFait_('CORR_' + id)) { ui.alert('Ces corrections ont déjà été appliquées.'); return; }
  var verrou = LockService.getDocumentLock();
  verrou.waitLock(30000);
  try {
    var corr = tableau_(lireGithub_('corrections/' + id + '.tsv', BRANCHE_PAR_DEFAUT)).slice(1);
    var table = {};
    corr.forEach(function (c) { while (c.length < 15) c.push(''); table[c.slice(0, 5).join('\u0001')] = c; });
    var classeur = SpreadsheetApp.getActive();
    var offres = classeur.getSheetByName(ONGLET_OFFRES);
    verifierTitres_(offres);
    var n = derniereLigne_(offres) - 1;
    var plage = offres.getRange(2, 1, n, COLONNES.length);
    var vues = plage.getDisplayValues();
    var gauche = offres.getRange(2, 1, n, 3), droite = offres.getRange(2, 13, n, 4);
    var g = gauche.getValues(), d = droite.getValues();
    var plageCouleur = offres.getRange(2, COL_COULEUR + 1, n, 1), w = plageCouleur.getValues();
    var modifs = 0, aSupprimer = [];
    for (var i = 0; i < n; i++) {
      var v = vues[i];
      var c = table[[v[0], v[3], v[4], v[2], v[15]].join('\u0001')];
      if (!c) continue;
      if (c[5] === 'SUPPR') { aSupprimer.push(i + 2); continue; }
      g[i] = [c[6], c[7], c[8]];
      var notes = String(d[i][1]).split(';').map(function (x) { return x.trim(); }).filter(function (x) {
        return x && !(c[13] === 'oui' && x.indexOf('Variété trouvée') === 0) &&
          !(c[6] !== v[0] && x.indexOf('Autre plante') === 0);
      });
      c[10].split(' ; ').forEach(function (x) {
        if (x.indexOf('Couleur : ') === 0) { w[i] = [x.slice(10)]; return; }   // couleur vendue : colonne W, pas Notes
        if (x && notes.indexOf(x) < 0) notes.push(x);
      });
      d[i] = [c[9] || d[i][0], notes.join(' ; '), c[11], c[12]];
      modifs++;
    }
    var rep = ui.alert('Corrections ' + id, modifs + ' lignes à modifier et ' + aSupprimer.length +
      ' à supprimer dans Offres (sur ' + corr.length + ' corrections prévues). Continuer ?', ui.ButtonSet.OK_CANCEL);
    if (rep !== ui.Button.OK) return;
    offres.getRange(2, 16, n, 1).setNumberFormat('@');
    gauche.setValues(g);
    droite.setValues(d);
    plageCouleur.setValues(w);
    for (var k = aSupprimer.length - 1; k >= 0; k--) offres.deleteRow(aSupprimer[k]);
    var creees = creerFiches_(id);
    PropertiesService.getScriptProperties().setProperty('CORR_' + id, 'oui');
    ui.alert('Terminé : ' + modifs + ' lignes modifiées, ' + aSupprimer.length + ' supprimées, ' +
      creees + ' fiche(s) créée(s) dans Plantes et Fiches.');
  } catch (e) {
    ui.alert('Corrections interrompues : ' + e.message);
  } finally {
    verrou.releaseLock();
  }
}

/** Ajoute en bas de Plantes et de Fiches les fiches de <ID>_plantes.tsv qui n'existent pas encore (ligne minimale). */
function creerFiches_(id) {
  var lignes;
  try { lignes = tableau_(lireGithub_('corrections/' + id + '_plantes.tsv', BRANCHE_PAR_DEFAUT)).slice(1); }
  catch (e) { return 0; }
  var classeur = SpreadsheetApp.getActive();
  var plantes = classeur.getSheetByName('Plantes'), fiches = classeur.getSheetByName('Fiches');
  var titres = plantes.getRange(1, 1, 1, plantes.getLastColumn()).getValues()[0];
  var col = function (nom) { return titres.indexOf(nom) + 1; };
  var nP = derniereLigne_(plantes), nF = derniereLigne_(fiches);
  var existants = plantes.getRange(1, 1, nP, 1).getValues().map(function (x) { return String(x[0]); });
  var creees = 0;
  lignes.forEach(function (l) {
    if (existants.indexOf(l[0]) >= 0) return;
    nP++; nF++; creees++;
    plantes.getRange(nP, 1).setValue(l[0]);
    plantes.getRange(nP, col('Nom commun')).setValue(l[1]);
    plantes.getRange(nP, col('Genre')).setValue(l[2]);
    plantes.getRange(nP, col('Espèce')).setValue(l[3]);
    plantes.getRange(nP, col('Famille')).setValue(l[4]);
    if (l[5] && col('Autres noms')) plantes.getRange(nP, col('Autres noms')).setValue(l[5]);
    if (l[6] && col('Synonymes')) plantes.getRange(nP, col('Synonymes')).setValue(l[6]);
    fiches.getRange(nF, 1, 1, 2).setValues([[l[0], l[1]]]);
  });
  return creees;
}

/**
 * Ajoute à la fin de l'onglet Variétés les lignes de corrections/<ID>_onglet_varietes.tsv (decrire_varietes.py).
 * Depuis le 07/12/2026 (chantier « Variétés cherchables » de PickmyPlant), une variété est une ligne de l'onglet
 * Variétés, et la colonne Variétés de Fiches ne reçoit plus rien. Les colonnes sont reliées par leur titre ; une
 * variété déjà dans l'onglet pour cette plante (nom ou synonyme) ou une plante absente de Fiches est ignorée.
 */
function ajouterVarietes() {
  var ui = SpreadsheetApp.getUi();
  var id = demanderCorrection_('Variétés à ajouter aux fiches');
  if (!id) return;
  if (dejaFait_('VAR_' + id)) { ui.alert('Ces variétés ont déjà été ajoutées.'); return; }
  var verrou = LockService.getDocumentLock();
  verrou.waitLock(30000);
  try {
    var tsv = tableau_(lireGithub_('corrections/' + id + '_onglet_varietes.tsv', BRANCHE_PAR_DEFAUT));
    var entete = tsv[0], lignes = tsv.slice(1).filter(function (l) { return l[0]; });
    var classeur = SpreadsheetApp.getActive();
    var onglet = classeur.getSheetByName('Variétés');
    if (!onglet) throw new Error('Onglet « Variétés » introuvable.');
    var titres = onglet.getRange(1, 1, 1, onglet.getLastColumn()).getValues()[0].map(String);
    var cA = titres.indexOf('ID'), cC = titres.indexOf('Variété'), cD = titres.indexOf('Synonymes');
    if (cA < 0 || cC < 0) throw new Error('Colonnes « ID » ou « Variété » introuvables dans l\'onglet Variétés.');
    var fiches = classeur.getSheetByName('Fiches');
    var idsFiches = fiches.getRange(1, 1, derniereLigne_(fiches), 1).getValues().map(function (x) { return String(x[0]); });
    var simple = function (s) {
      return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '');
    };
    var n = derniereLigne_(onglet);
    var deja = {};
    if (n > 1) onglet.getRange(2, 1, n - 1, titres.length).getValues().forEach(function (r) {
      var noms = [r[cC]].concat(cD >= 0 ? String(r[cD]).split(/\s*[,;]\s*/) : []);
      noms.forEach(function (x) { if (simple(x)) deja[r[cA] + '|' + simple(x)] = true; });
    });
    var nombre = function (titre, v) {   // « Hauteur max (m) », « Rusticité (°C) »… : nombre, pas texte
      if (!/\((m|°C|0-3)\)$/.test(titre) || v === '') return v;
      var x = parseFloat(String(v).replace(',', '.'));
      return isNaN(x) ? v : x;
    };
    var nouvelles = [], ignorees = 0;
    lignes.forEach(function (l) {
      var cle = l[0] + '|' + simple(l[entete.indexOf('Variété')]);
      if (idsFiches.indexOf(l[0]) < 0 || deja[cle]) { ignorees++; return; }
      deja[cle] = true;
      nouvelles.push(titres.map(function (t) {
        var k = entete.indexOf(t);
        return k < 0 ? '' : nombre(t, l[k] || '');
      }));
    });
    var rep = ui.alert('Variétés ' + id, nouvelles.length + ' variétés à ajouter à la fin de l\'onglet Variétés (' + ignorees +
      ' ignorées : déjà présentes ou fiche absente). Continuer ?', ui.ButtonSet.OK_CANCEL);
    if (rep !== ui.Button.OK) return;
    if (nouvelles.length) {
      var manque = n + nouvelles.length - onglet.getMaxRows();
      if (manque > 0) onglet.insertRowsAfter(onglet.getMaxRows(), manque);
      onglet.getRange(n + 1, 1, nouvelles.length, titres.length).setValues(nouvelles);
    }
    PropertiesService.getScriptProperties().setProperty('VAR_' + id, 'oui');
    ui.alert('Terminé : ' + nouvelles.length + ' variétés ajoutées à l\'onglet Variétés (lignes ' + (n + 1) + ' à ' + (n + nouvelles.length) + ').');
  } catch (e) {
    ui.alert('Ajout interrompu : ' + e.message);
  } finally {
    verrou.releaseLock();
  }
}


/* ------------------------------------------------------------------------------------------------
 * Import automatique : le relevé programmé (GitHub Actions) écrit la liste de ses relevés dans
 * releves/a_importer.txt ; toutes les 10 minutes, les relevés de cette liste absents du registre sont importés, par lots
 * (importerLot_ : une seule lecture d'Offres, une suppression, un ajout et une écriture du registre pour tout le lot ;
 * 15/12/2026 : l'import un par un ne faisait que 3 ou 4 relevés par heure, 649 en attente après un run complet).
 * ---------------------------------------------------------------------------------------------- */

function activerImportAuto() {
  arreterImportAuto();
  ScriptApp.newTrigger('importerNouveauxReleves').timeBased().everyMinutes(10).create();
  SpreadsheetApp.getUi().alert('Import automatique activé : vérification toutes les 10 minutes.');
}

function arreterImportAuto() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'importerNouveauxReleves') ScriptApp.deleteTrigger(t);
  });
}

var TAILLE_LOT_IMPORT = 25;      // relevés importés d'un coup
var TEMPS_MAX_IMPORT_MS = 4 * 60 * 1000;   // limite de 6 minutes par exécution : aucun nouveau lot au-delà

function importerNouveauxReleves() {
  var debut = Date.now(), liste;
  var verrou = LockService.getDocumentLock();
  if (!verrou.tryLock(5000)) return;   // un import (manuel ou précédent) est en cours : la prochaine fois
  try {
    try { verifierTitres_(SpreadsheetApp.getActiveSpreadsheet().getSheetByName(ONGLET_OFFRES)); }
    catch (e) { console.error(e.message); return; }   // réessayé dans 10 minutes : rien n'est perdu
    try { liste = lireGithub_('releves/a_importer.txt', BRANCHE_PAR_DEFAUT); } catch (e) { return; }
    var registre = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(ONGLET_REGISTRE);
    var n = registre.getLastRow();
    var faits = {};
    if (n > 1) registre.getRange(2, 1, n - 1, 1).getValues().forEach(function (x) { faits[String(x[0])] = true; });
    var ids = liste.split('\n').map(function (x) { return x.trim(); }).filter(function (x) { return x && !faits[x]; });
    ids = ids.map(function (x, k) { return {x: x, k: k}; })   // du plus ancien au plus récent, puis ordre de la liste
      .sort(function (a, b) { return campagne_(a.x) - campagne_(b.x) || a.k - b.k; }).map(function (o) { return o.x; });
    for (var i = 0; i < ids.length; i += TAILLE_LOT_IMPORT) {
      if (Date.now() - debut > TEMPS_MAX_IMPORT_MS) return;   // la suite à la prochaine exécution
      try { importerLot_(ids.slice(i, i + TAILLE_LOT_IMPORT)); }
      catch (e) { console.error('Import automatique du lot ' + ids[i] + '… : ' + e.message); }
    }
  } finally {
    verrou.releaseLock();
  }
}

/**
 * Importe plusieurs relevés d'un coup (sans question, verrou déjà pris par l'appelant). Mêmes règles que importerUn_ :
 * anciennes lignes de la pépinière pour les plantes du relevé supprimées, lignes ajoutées en bloc, registre. Un relevé illisible (GitHub, nombre de lignes) est sauté et réessayé à la prochaine exécution.
 */
function importerLot_(ids) {
  verifierTitres_(SpreadsheetApp.getActiveSpreadsheet().getSheetByName(ONGLET_OFFRES));
  var entetes = enTetes_(), base = 'https://api.github.com/repos/' + DEPOT + '/contents/';
  var url = function (chemin) { return base + encodeURI(chemin) + '?ref=' + encodeURIComponent(BRANCHE_PAR_DEFAUT); };
  var requete = function (chemin) { return {url: url(chemin), headers: entetes, muteHttpExceptions: true}; };

  // 1. Fiches .json puis .tsv, en parallèle
  var reps = UrlFetchApp.fetchAll(ids.map(function (id) { return requete('releves/' + id + '.json'); }));
  var releves = [];
  reps.forEach(function (r, k) {
    if (r.getResponseCode() !== 200) { console.error('GitHub ' + r.getResponseCode() + ' pour ' + ids[k]); return; }
    try { releves.push({id: ids[k], fiche: JSON.parse(r.getContentText('UTF-8'))}); }
    catch (e) { console.error('Fiche illisible : ' + ids[k]); }
  });
  var tsv = UrlFetchApp.fetchAll(releves.map(function (x) { return requete(x.fiche.fichier); }));
  var prets = [];
  tsv.forEach(function (r, k) {
    var x = releves[k];
    if (r.getResponseCode() !== 200) { console.error('GitHub ' + r.getResponseCode() + ' pour ' + x.fiche.fichier); return; }
    try { x.lignes = lireTsv_(r.getContentText('UTF-8')); }
    catch (e) { console.error(x.id + ' : TSV illisible (' + e.message + ')'); return; }   // sauté, pas de blocage du lot
    if (x.lignes.length !== x.fiche.nb_lignes) {
      console.error(x.id + ' : ' + x.lignes.length + ' lignes lues, ' + x.fiche.nb_lignes + ' annoncées'); return;
    }
    prets.push(x);
  });
  if (!prets.length) return;

  // 2. Anciennes lignes : une seule lecture d'Offres pour tout le lot
  var classeur = SpreadsheetApp.getActiveSpreadsheet();
  var offres = classeur.getSheetByName(ONGLET_OFFRES), registre = classeur.getSheetByName(ONGLET_REGISTRE);
  var recents = plusRecents_(prets), parPlante = {}, dejaPlusRecent = {};
  prets.forEach(function (x) { x.anciennes = 0; x.ecartees = 0; });
  Object.keys(recents).forEach(function (k) {
    var p = k.split('\t')[1];
    (parPlante[p] = parPlante[p] || []).push({cle: k, x: recents[k]});
  });
  var nbOff = derniereLigne_(offres), trouvees = [], aSupprimer = [];
  if (nbOff > 1) {
    var colA = offres.getRange(2, 1, nbOff - 1, 1).getValues();
    var colD = offres.getRange(2, 4, nbOff - 1, 1).getValues();
    var colN = offres.getRange(2, COL_NOTES + 1, nbOff - 1, 1).getValues();
    var colK = offres.getRange(2, COL_DATE + 1, nbOff - 1, 1).getValues();
    for (var i = 0; i < colA.length; i++) {
      var candidats = parPlante[origine_(colA[i][0], colN[i][0])];
      if (!candidats) continue;
      var pep = String(colD[i][0]).trim();
      for (var c = 0; c < candidats.length; c++) {
        if (!memePepiniere_(pep, candidats[c].x.fiche.pepiniere)) continue;
        trouvees.push({ligne: i + 2, cle: candidats[c].cle, x: candidats[c].x});
        // Relevé en retard (sauté puis réessayé) : la plante a déjà des lignes plus récentes dans Offres, on les garde
        if (jour_(colK[i][0]) > jour_(candidats[c].x.fiche.date)) dejaPlusRecent[candidats[c].cle] = true;
        break;
      }
    }
  }
  trouvees.forEach(function (t) {
    if (!dejaPlusRecent[t.cle]) { aSupprimer.push(t.ligne); t.x.anciennes++; }
  });
  prets.forEach(function (x) {
    var avant = x.lignes.length;
    x.lignes = x.lignes.filter(function (l) {
      var k = x.fiche.pepiniere + '\t' + origine_(l[0], l[COL_NOTES]);
      return !recents[k] || (recents[k] === x && !dejaPlusRecent[k]);
    });
    x.ecartees = avant - x.lignes.length;
  });
  // Place dans la grille de l'onglet Relevés AVANT de toucher à Offres : sinon des offres resteraient sans registre
  var manqueReg = registre.getLastRow() + prets.length - registre.getMaxRows();
  if (manqueReg > 0) registre.insertRowsAfter(registre.getMaxRows(), manqueReg);
  plages_(aSupprimer).forEach(function (p) { offres.deleteRows(p[0], p[1]); });

  // 3. Ajout en un seul bloc, relevé après relevé dans l'ordre de la liste
  var toutes = [];
  var debut = derniereLigne_(offres) + 1, ligne = debut;
  prets.forEach(function (x) {
    x.debut = ligne; x.fin = ligne + x.lignes.length - 1;
    ligne += x.lignes.length;
    x.lignes.forEach(function (l) { toutes.push(l); });
  });
  if (toutes.length) {
    if (ligne - 1 > offres.getMaxRows()) offres.insertRowsAfter(offres.getMaxRows(), ligne - 1 - offres.getMaxRows());
    offres.getRange(debut, 1, toutes.length, COLONNES.length).setValues(toutes);
    offres.getRange(debut, COL_DATE + 1, toutes.length, 1).setNumberFormat('dd/MM/yyyy');
  }

  // 4. Registre, en un seul bloc
  var lignesReg = prets.map(function (x) {
    var f = x.fiche, d = f.date.split('/');
    var remarques = f.remarques || '';
    if (x.anciennes) {
      remarques = (remarques ? remarques + ' ' : '') + 'Mise à jour : ' + x.anciennes + ' ancienne(s) ligne(s) ' + f.pepiniere + ' supprimée(s).';
    }
    if (x.ecartees) {
      remarques = (remarques ? remarques + ' ' : '') + x.ecartees + ' ligne(s) non importée(s) : relevé plus récent pour ces plantes.';
    }
    var resultat = f.resultat || (/Non relevées \(erreur/.test(f.remarques || '') ? 'Partiel' : '');
    return [x.id, f.pepiniere, new Date(Number(d[2]), Number(d[1]) - 1, Number(d[0]), 12), f.par, f.plantes.join(', '),
      x.lignes.length ? x.debut + '-' + x.fin : '—', x.lignes.length, f.fichier + ' (branche ' + BRANCHE_PAR_DEFAUT + ')',
      remarques, resultat, f.erreurs || ''];
  });
  var premiere = registre.getLastRow() + 1;
  registre.getRange(premiere, 1, lignesReg.length, 11).setValues(lignesReg);
  registre.getRange(premiere, 3, lignesReg.length, 1).setNumberFormat('dd/MM/yyyy');
}
