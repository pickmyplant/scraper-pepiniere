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
  'Hauteur ou forme', 'Lot', 'Expédié de', 'Quantité', 'Type de produit', 'Circonférence du tronc', 'Âge'];   // Lot (Q, 19/11/2026) : « N ; prix du lot » si vendu seulement par lot ;
  // Expédié de (R, 20/11/2026) : lieu d'expédition (Plantes Avenue, un port par lieu)
  // Quantité (S) et Type de produit (T) (20/12/2026) : « 100 graines » ou « 10 g » ; Plants, Graines ou
  // « Bulbes, racines et lots ». Ajouter ces deux titres en S1 et T1 de l'onglet Offres avant d'importer.
  // Circonférence du tronc (U) et Âge (V) (22/12/2026) : « 12-14 cm », « 2 ans », vides si la page ne le dit pas.
  // Ajouter ces deux titres en U1 et V1 de l'onglet Offres avant d'importer.
var COL_PRIX = 5;   // index 0 dans COLONNES
var COL_LIEN = 4;
var COL_NOTES = 13;
var COL_DATE = 10;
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
/* PROPOSITION DU 22/12/2026, DÉSACTIVÉE (false = import inchangé) : « Même produit rangé dans deux fiches ».
 * Aujourd'hui un relevé efface TOUTES les lignes de la pépinière pour les plantes de sa fiche, y compris les fiches
 * d'arrivée des offres « Déplacé depuis Pxxx ». Un lot efface donc les offres déplacées par un autre lot (Ma Pépinière :
 * cerisiers rangés en P1041 par le lot L7, effacés par le lot L15 qui relève P1041), et une offre dont la fiche
 * d'arrivée n'est plus relevée reste pour toujours.
 * Avec true : une ligne déplacée suit la plante du relevé d'où elle vient, et non sa fiche d'arrivée ; une ligne est
 * aussi remplacée quand le relevé apporte le même produit (lien) dans la même fiche. Un relevé qui ferait perdre plus
 * de la moitié des offres de ses plantes est retenu (rien d'effacé, ligne « (retenu) » dans Relevés) au lieu d'être importé seul.
 * Avant d'activer : menu Relevés > Essai à blanc d'un import… (liste des lignes, rien d'effacé). */
var SUPPRESSION_PAR_ORIGINE = false;
var SEUIL_RETENUE_LIGNES = 20;   // pas de retenue si les plantes du relevé avaient moins de 20 offres
var RETENU = ' (retenu)';        // suffixe dans l'onglet Relevés : pas réessayé seul, importable à la main
var ONGLET_ESSAI = 'Essai import';

/** Plante du relevé d'où vient une ligne : « Déplacé depuis P614 » -> P614 (le premier déplacement), sinon son ID. */
function origine_(id, notes) {
  var m = String(notes || '').match(/Déplacé depuis (P\d+)/);
  return m ? m[1] : String(id).trim();
}

/** Plantes vraiment relevées : sans les fiches d'arrivée ajoutées à la fin de fiche.plantes par corriger_offres.py
 *  (toutes leurs lignes sont « Déplacé depuis » ; une plante relevée sans offre a sa ligne « Non trouvé »). */
function plantesRelevees_(plantes, lignes) {
  var toutesDeplacees = {};
  lignes.forEach(function (l) {
    var id = String(l[0]).trim(), venue = origine_(id, l[COL_NOTES]) !== id;
    toutesDeplacees[id] = venue && toutesDeplacees[id] !== false;
  });
  var fin = plantes.length;
  while (fin > 0 && toutesDeplacees[plantes[fin - 1]]) fin--;
  return plantes.slice(0, fin);
}

/**
 * Lignes d'Offres à effacer avant d'ajouter des relevés. Ne touche pas à la Sheet (essai à blanc et tests).
 * existantes : [{ligne, id, pep, lien, notes}] ; releves : [{id, fiche, lignes}] ; parOrigine : nouvelle règle.
 * dejaRetenus : [{pep, plantes}] de l'onglet Relevés ; une baisse revue par un second relevé est acceptée (sauf 0 offre).
 * sansRetenue : l'utilisatrice a confirmé un relevé qui fait perdre plus de la moitié des offres.
 * Renvoie {effacer: [{ligne, id, pep, lien, releve}], retenus: [{id, avant, apres}]} ; un relevé retenu n'efface rien.
 */
function choisirSuppressions_(existantes, releves, parOrigine, sansRetenue, dejaRetenus) {
  var retenus = [], actifs = releves;
  function choisir() {
    var parPlante = {}, parProduit = {}, effacer = [];
    actifs.forEach(function (x) {
      (parOrigine ? plantesRelevees_(x.fiche.plantes, x.lignes) : x.fiche.plantes).forEach(function (p) {
        (parPlante[p] = parPlante[p] || []).push(x);
      });
      if (parOrigine) {
        x.lignes.forEach(function (l) {
          if (!l[COL_LIEN]) return;
          var k = l[0] + '\t' + l[COL_LIEN];
          parProduit[k] = parProduit[k] || [];
          if (parProduit[k].indexOf(x) < 0) parProduit[k].push(x);
        });
      }
    });
    existantes.forEach(function (e) {
      var candidats = parPlante[parOrigine ? origine_(e.id, e.notes) : e.id] || [];
      if (parOrigine && e.lien) candidats = candidats.concat(parProduit[e.id + '\t' + e.lien] || []);
      for (var c = 0; c < candidats.length; c++) {
        if (memePepiniere_(e.pep, candidats[c].fiche.pepiniere)) {
          effacer.push({ligne: e.ligne, id: e.id, pep: e.pep, lien: e.lien, releve: candidats[c].id});
          return;
        }
      }
    });
    return effacer;
  }
  var effacer = choisir();
  if (parOrigine && !sansRetenue) {
    var avant = {};
    effacer.forEach(function (e) { if (e.lien) avant[e.releve] = (avant[e.releve] || 0) + 1; });
    actifs = releves.filter(function (x) {
      var a = avant[x.id] || 0, n = x.lignes.filter(function (l) { return l[COL_LIEN]; }).length;
      if (a < SEUIL_RETENUE_LIGNES || n * 2 >= a) return true;
      if (n > 0 && (dejaRetenus || []).some(function (r) {
        return r.pep === x.fiche.pepiniere &&
          x.fiche.plantes.filter(function (p) { return r.plantes.indexOf(p) >= 0; }).length * 2 >= x.fiche.plantes.length;
      })) return true;
      retenus.push({id: x.id, avant: a, apres: n});
      return false;
    });
    if (retenus.length) effacer = choisir();
  }
  return {effacer: effacer, retenus: retenus};
}

/** Relevés déjà retenus, d'après l'onglet Relevés (A = identifiant, B = pépinière, E = plantes). */
function lireRetenus_(registre) {
  var n = registre.getLastRow() - 1;
  if (n < 1) return [];
  return registre.getRange(2, 1, n, 5).getValues().filter(function (l) { return String(l[0]).indexOf(RETENU) > 0; })
    .map(function (l) { return {pep: String(l[1]), plantes: String(l[4]).split(', ')}; });
}

/** Même produit (lien) dans la même fiche apporté par deux relevés importés ensemble (l'un l'a déplacé, l'autre l'a trouvé
 *  directement) : gardé dans le dernier seulement, comme s'ils étaient importés l'un après l'autre. */
function sansDoublons_(releves) {
  var vus = {};
  for (var k = releves.length - 1; k >= 0; k--) {
    var ici = {};
    releves[k].lignes = releves[k].lignes.filter(function (l) {
      if (!l[COL_LIEN]) return true;
      var cle = [releves[k].fiche.pepiniere, l[0], l[COL_LIEN]].join('\t');
      if (vus[cle]) return false;
      ici[cle] = true;
      return true;
    });
    Object.keys(ici).forEach(function (c) { vus[c] = true; });
  }
}

/**
 * Essai à blanc : compare, pour un ou plusieurs relevés, les lignes d'Offres effacées par la règle actuelle et par la
 * nouvelle (SUPPRESSION_PAR_ORIGINE), et les écrit dans l'onglet « Essai import ». Ne touche ni à Offres ni à Relevés.
 */
function essaiABlanc() {
  var ui = SpreadsheetApp.getUi();
  var r = ui.prompt('Essai à blanc', 'Identifiant(s) du ou des relevés, séparés par des virgules. Rien n\'est effacé ni importé.',
    ui.ButtonSet.OK_CANCEL);
  if (r.getSelectedButton() !== ui.Button.OK) return;
  try {
    var releves = r.getResponseText().split(/[,\s]+/).filter(String).map(function (id) {
      var t = trouverReleve_(id);
      return {id: id, fiche: t.fiche, lignes: lireTsv_(lireGithub_(t.fiche.fichier, t.branche))};
    });
    var classeur = SpreadsheetApp.getActiveSpreadsheet();
    var res = comparerRegles_(lireExistantes_(classeur.getSheetByName(ONGLET_OFFRES), true), releves);
    var onglet = classeur.getSheetByName(ONGLET_ESSAI) || classeur.insertSheet(ONGLET_ESSAI);
    onglet.clearContents();
    onglet.getRange(1, 1, res.lignes.length, res.lignes[0].length).setValues(res.lignes);
    ui.alert('Essai à blanc (rien n\'a été effacé) : ' + res.resume + ' Détail dans l\'onglet « ' + ONGLET_ESSAI + ' ».');
  } catch (e) {
    ui.alert('Essai à blanc interrompu : ' + e.message);
  }
}

/** Tableau de l'essai à blanc : une ligne par ligne d'Offres concernée, d'abord celles où les deux règles diffèrent. */
function comparerRegles_(existantes, releves) {
  var actuelle = choisirSuppressions_(existantes, releves, false), nouvelle = choisirSuppressions_(existantes, releves, true);
  var parLigne = {};
  actuelle.effacer.forEach(function (e) { parLigne[e.ligne] = {e: e, a: true}; });
  nouvelle.effacer.forEach(function (e) { (parLigne[e.ligne] = parLigne[e.ligne] || {e: e}).n = true; });
  var groupes = {seule: [], gardee: [], deux: []};
  Object.keys(parLigne).map(Number).sort(function (a, b) { return a - b; }).forEach(function (k) {
    var x = parLigne[k], g = x.a && x.n ? 'deux' : x.n ? 'seule' : 'gardee';
    groupes[g].push([{seule: 'Effacée par la nouvelle règle seulement', gardee: 'Gardée par la nouvelle règle',
      deux: 'Effacée par les deux règles'}[g], k, x.e.id, x.e.pep, x.e.lien, x.e.releve]);
  });
  var lignes = [['Décision', 'Ligne d\'Offres', 'ID', 'Pépinière', 'Lien du produit', 'Relevé']];
  nouvelle.retenus.forEach(function (r) {
    lignes.push(['RELEVÉ RETENU (partiel ?) : ' + r.avant + ' offres avant, ' + r.apres + ' après', '', '', '', '', r.id]);
  });
  // Même produit rangé ailleurs par ce relevé : seulement signalé. L'ancienne ligne est souvent la bonne (Le Jardin du
  // Pic Vert, 22/12/2026 : 7 fois sur 10), et sa fiche sera relevée par un autre lot.
  var ailleurs = {}, surveiller = [], page = function (u) { return String(u).replace(/[?#].*/, ''); };
  releves.forEach(function (x) {
    x.lignes.forEach(function (l) {
      if (l[COL_LIEN]) (ailleurs[page(l[COL_LIEN])] = ailleurs[page(l[COL_LIEN])] || []).push({id: l[0], x: x});
    });
  });
  existantes.forEach(function (e) {
    if (!e.lien || (parLigne[e.ligne] && parLigne[e.ligne].n)) return;
    var a = (ailleurs[page(e.lien)] || []).filter(function (y) { return y.id !== e.id && memePepiniere_(e.pep, y.x.fiche.pepiniere); })[0];
    if (a) surveiller.push(['À VÉRIFIER, non effacée : ce relevé range aussi ce produit en ' + a.id, e.ligne, e.id, e.pep, e.lien, a.x.id]);
  });
  return {lignes: lignes.concat(surveiller, groupes.seule, groupes.gardee, groupes.deux),
          resume: groupes.deux.length + ' ligne(s) effacée(s) par les deux règles, ' + groupes.seule.length +
            ' par la nouvelle seulement, ' + groupes.gardee.length + ' gardée(s) par la nouvelle ; ' +
            nouvelle.retenus.length + ' relevé(s) retenu(s), ' + surveiller.length + ' produit(s) aussi dans une autre fiche.'};
}

/** Lignes d'Offres utiles au choix : colonnes ID, Pépinière, Lien, Notes (les deux dernières seulement si besoin). */
function lireExistantes_(offres, avecNotes) {
  var n = derniereLigne_(offres) - 1;
  if (n < 1) return [];
  var col = function (c) { return offres.getRange(2, c + 1, n, 1).getValues(); };
  var ids = col(0), peps = col(3), liens = avecNotes ? col(COL_LIEN) : null, notes = avecNotes ? col(COL_NOTES) : null;
  return ids.map(function (x, i) {
    return {ligne: i + 2, id: String(x[0]).trim(), pep: String(peps[i][0]).trim(),
            lien: liens ? String(liens[i][0]).trim() : '', notes: notes ? String(notes[i][0]) : ''};
  });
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
    .addItem('Essai à blanc d\'un import…', 'essaiABlanc')
    .addItem('Appliquer des corrections d\'offres…', 'appliquerCorrections')
    .addItem('Ajouter des variétés aux fiches…', 'ajouterVarietes')
    .addItem('Activer l\'import automatique', 'activerImportAuto')
    .addItem('Arrêter l\'import automatique', 'arreterImportAuto')
    .addItem('Configurer le jeton GitHub…', 'configurerJeton')
    .addToUi();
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

/** Assez de colonnes dans la grille AVANT de supprimer les anciennes lignes (22/12/2026) : sinon l'écriture échouerait après. */
function assurerColonnes_(onglet) {
  var manque = COLONNES.length - onglet.getMaxColumns();
  if (manque > 0) onglet.insertColumnsAfter(onglet.getMaxColumns(), manque);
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
  // les relevés d'avant les colonnes Lot et Expédié de (16 à 20 colonnes) restent importables : colonnes vides
  if ([0, 1, 2, 3, 4, 5, 6].every(function (k) { return entete.join('|') !== COLONNES.slice(0, COLONNES.length - k).join('|'); })) {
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
    var existantes = lireExistantes_(offres, SUPPRESSION_PAR_ORIGINE);
    var choix = choisirSuppressions_(existantes, [{id: id, fiche: fiche, lignes: lignes}], SUPPRESSION_PAR_ORIGINE);
    var alerte = '';
    if (choix.retenus.length) {   // à la main : l'utilisatrice décide, après l'avertissement
      alerte = '\n\nATTENTION : ' + choix.retenus[0].avant + ' offre(s) avant, ' + choix.retenus[0].apres +
        ' dans ce relevé (relevé partiel ?). Faire d\'abord un essai à blanc.';
      if (!ui) return 'retenu';
      choix = choisirSuppressions_(existantes, [{id: id, fiche: fiche, lignes: lignes}], SUPPRESSION_PAR_ORIGINE, true);
    }
    var anciennes = choix.effacer.map(function (e) { return e.ligne; });
    var message = lignes.length + ' ligne(s) ' + fiche.pepiniere + ' à ajouter (relevé ' + id + ').';
    if (anciennes.length) {
      message += '\n\nMISE À JOUR : ' + anciennes.length + ' ancienne(s) ligne(s) ' + fiche.pepiniere +
        ' pour ces plantes seront supprimées et remplacées.';
    }
    message += alerte;
    if (ui && ui.alert('Confirmer l\'import', message + '\n\nContinuer ?', ui.ButtonSet.YES_NO) !== ui.Button.YES) return 'annulé';

    assurerColonnes_(offres);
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
    var n = derniereLigne_(offres) - 1;
    var plage = offres.getRange(2, 1, n, COLONNES.length);
    var vues = plage.getDisplayValues();
    var gauche = offres.getRange(2, 1, n, 3), droite = offres.getRange(2, 13, n, 4);
    var g = gauche.getValues(), d = droite.getValues();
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
      c[10].split(' ; ').forEach(function (x) { if (x && notes.indexOf(x) < 0) notes.push(x); });
      d[i] = [c[9] || d[i][0], notes.join(' ; '), c[11], c[12]];
      modifs++;
    }
    var rep = ui.alert('Corrections ' + id, modifs + ' lignes à modifier et ' + aSupprimer.length +
      ' à supprimer dans Offres (sur ' + corr.length + ' corrections prévues). Continuer ?', ui.ButtonSet.OK_CANCEL);
    if (rep !== ui.Button.OK) return;
    offres.getRange(2, 16, n, 1).setNumberFormat('@');
    gauche.setValues(g);
    droite.setValues(d);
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
    try { liste = lireGithub_('releves/a_importer.txt', BRANCHE_PAR_DEFAUT); } catch (e) { return; }
    var registre = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(ONGLET_REGISTRE);
    var n = registre.getLastRow();
    var faits = {};
    if (n > 1) registre.getRange(2, 1, n - 1, 1).getValues().forEach(function (x) { faits[String(x[0]).replace(RETENU, '')] = true; });
    var ids = liste.split('\n').map(function (x) { return x.trim(); }).filter(function (x) { return x && !faits[x]; });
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
  var choix = choisirSuppressions_(lireExistantes_(offres, SUPPRESSION_PAR_ORIGINE), prets, SUPPRESSION_PAR_ORIGINE,
    false, SUPPRESSION_PAR_ORIGINE ? lireRetenus_(registre) : []);
  var parId = {}, retenus = {};
  choix.retenus.forEach(function (r) { retenus[r.id] = r; });
  prets.forEach(function (x) {
    x.anciennes = 0; parId[x.id] = x;
    if (retenus[x.id]) { x.retenu = retenus[x.id]; x.lignes = []; }   // rien d'effacé, rien d'ajouté : à importer à la main
  });
  if (SUPPRESSION_PAR_ORIGINE) sansDoublons_(prets);
  var aSupprimer = choix.effacer.map(function (e) { parId[e.releve].anciennes++; return e.ligne; });
  assurerColonnes_(offres);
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
    var resultat = f.resultat || (/Non relevées \(erreur/.test(f.remarques || '') ? 'Partiel' : ''), erreurs = f.erreurs || '';
    if (x.retenu) {
      resultat = 'Partiel';
      erreurs = (erreurs ? erreurs + ' ; ' : '') + 'Non importé : ' + x.retenu.apres + ' offre(s) au lieu de ' + x.retenu.avant +
        ', anciennes offres gardées. À vérifier, puis importer à la main (Relevés > Importer un relevé).';
    }
    return [x.retenu ? x.id + RETENU : x.id, f.pepiniere, new Date(Number(d[2]), Number(d[1]) - 1, Number(d[0]), 12), f.par, f.plantes.join(', '),
      x.lignes.length ? x.debut + '-' + x.fin : '—', x.lignes.length, f.fichier + ' (branche ' + BRANCHE_PAR_DEFAUT + ')',
      remarques, resultat, erreurs];
  });
  var premiere = registre.getLastRow() + 1;
  registre.getRange(premiere, 1, lignesReg.length, 11).setValues(lignesReg);
  registre.getRange(premiere, 3, lignesReg.length, 1).setNumberFormat('dd/MM/yyyy');
}
