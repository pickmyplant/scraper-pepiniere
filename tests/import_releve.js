// Charge outils/import_releve.gs avec une fausse Sheet. Lancé par tests/test_import_releve.py (node).
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const FICHIERS = ['import_releve.gs'], NB = 23;

class Feuille {
  constructor(lignes) { this.l = lignes; }
  getMaxRows() { return Math.max(this.l.length, 1); }
  getLastRow() { let i = this.l.length; while (i > 0 && this.l[i - 1].every((x) => x === '')) i--; return i; }
  appendRow(l) { this.l.push(l); }
  getMaxColumns() { return this.l[0] ? this.l[0].length : 0; }
  insertRowsAfter(n, k) { for (let i = 0; i < k; i++) this.l.push(Array(NB).fill('')); }
  deleteRows(n, k) { this.l.splice(n - 1, k); }
  clearContents() { this.l = []; }
  getRange(r, c, nr, nc) {
    if (r + (nr || 1) - 1 > this.getMaxRows() || c + (nc || 1) - 1 > this.getMaxColumns()) throw new Error('hors de la grille');
    return {
      getDisplayValues() { return this.getValues(); },
      getValues: () => Array.from({length: nr}, (_, i) => Array.from({length: nc}, (_, j) => (this.l[r - 1 + i] || [])[c - 1 + j] ?? '')),
      setValues: (v) => { assert.equal(v.length, nr); v.forEach((x, i) => { this.l[r - 1 + i] = this.l[r - 1 + i] || Array(NB).fill(''); x.forEach((y, j) => { this.l[r - 1 + i][c - 1 + j] = y; }); }); },
      setNumberFormat: () => {},
    };
  }
}

function ligne(id, lien, notes = '', pep = 'Pép', prix = '5') {
  const l = Array(NB).fill(''); l[0] = id; l[3] = pep; l[4] = lien; l[5] = lien ? prix : ''; l[10] = '22/12/2026';
  l[13] = lien ? notes : 'Non trouvé'; return l;
}
const releve = (id, plantes, lignes, pep = 'Pép', date = '22/12/2026') => ({id, fiche: {pepiniere: pep, plantes, date, fichier: id, nb_lignes: lignes.length, resultat: 'Complet'}, lignes});

function charger(fichier) {
  const code = fs.readFileSync(path.join(__dirname, '..', 'outils', fichier), 'utf8');
  const f = {Offres: new Feuille([Array(NB).fill('ID')]), 'Relevés': new Feuille([Array(11).fill('Relevé')])}, depot = {};
  const ctx = {console: {error: () => {}}, SpreadsheetApp: {getActiveSpreadsheet: () => ({getSheetByName: (n) => f[n], insertSheet: (n) => (f[n] = new Feuille([]))})},
    PropertiesService: {getScriptProperties: () => ({getProperty: () => 'x'})},
    LockService: {getDocumentLock: () => ({waitLock() {}, releaseLock() {}})},
    UrlFetchApp: {fetch: (u) => ctx.UrlFetchApp.fetchAll([{url: u}])[0], fetchAll: (rs) => rs.map((r) => {
      const c = decodeURI(r.url).replace(/.*contents\//, '').replace(/\?.*/, '');
      return {getResponseCode: () => (depot[c] === undefined ? 404 : 200), getContentText: () => depot[c]};
    })}};
  vm.createContext(ctx); vm.runInContext(code, ctx);
  f.Offres.l[0] = [...ctx.COLONNES];
  const n = ctx.COLONNES.length, entete = ctx.COLONNES.join('\t');
  const poser = (x) => { depot['releves/' + x.id + '.json'] = JSON.stringify(x.fiche); depot[x.id] = [entete.split('\t').slice(0, x.colonnes || n).join('\t'), ...x.lignes.map((l) => l.slice(0, x.colonnes || n).join('\t'))].join('\n') + '\n'; };
  ctx.importer = (...rs) => { rs.forEach(poser); ctx.importerLot_(rs.map((x) => x.id)); };
  ctx.aLaMain = (x) => { poser(x); assert.equal(ctx.importerUn_(x.id, 'b', null), 'importé'); };
  ctx.offres = () => f.Offres.l.slice(1).filter((l) => l[0] && l[4]).map((l) => l[0] + ' ' + l[4]).sort();
  ctx.feuilles = f;
  return ctx;
}
module.exports = {charger, ligne, releve, Feuille};

const essais = {
  'fiche d\'arrivée ajoutée à la fin de la fiche : pas une plante relevée'(charger) {
    const c = charger(), l = [ligne('P614', ''), ligne('P1041', 'u1', 'Déplacé depuis P614')];
    assert.deepEqual([...c.plantesRelevees_(['P614', 'P1041'], l)], ['P614']);
    assert.deepEqual([...c.plantesRelevees_(['P614', 'P1041'], [...l, ligne('P1041', 'u2')])], ['P614', 'P1041']);
  },
  'offres déplacées et offres propres de la fiche d\'arrivée : tout reste, dans tous les ordres, ensemble ou non'(charger) {
    const l7 = () => releve('L7', ['P614', 'P1041'], [ligne('P614', ''), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]);
    const l15 = () => releve('L15', ['P1041'], [ligne('P1041', 'okame')]);
    for (const envoi of [[[l7()], [l15()]], [[l15()], [l7()]], [[l7(), l15()]], [[l15(), l7()]]]) {
      const c = charger(); envoi.forEach((x) => c.importer(...x));
      assert.deepEqual(c.offres(), ['P1041 kanzan', 'P1041 okame']);
    }
  },
  'même chose avec l\'import à la main'(charger) {
    const c = charger();
    c.aLaMain(releve('L15', ['P1041'], [ligne('P1041', 'okame')]));
    c.aLaMain(releve('L7', ['P614', 'P1041'], [ligne('P614', ''), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]));
    c.aLaMain(releve('M15', ['P1041'], [ligne('P1041', 'okame')]));
    assert.deepEqual(c.offres(), ['P1041 kanzan', 'P1041 okame']);
  },
  'offre déplacée d\'une campagne passée : partie avec le nouveau relevé de sa plante d\'origine'(charger) {
    const c = charger();
    c.importer(releve('A', ['P695', 'P934'], [ligne('P695', ''), ligne('P934', 'rose', 'Déplacé depuis P695')]));
    c.importer(releve('B', ['P695'], [ligne('P695', 'rose')]));
    assert.deepEqual(c.offres(), ['P695 rose']);
  },
  'mise à jour ordinaire : anciennes offres de la plante remplacées, autre pépinière intacte'(charger) {
    const c = charger();
    c.importer(releve('A', ['P1'], [ligne('P1', 'u', '', 'Autre')], 'Autre'));
    c.importer(releve('B', ['P1'], [ligne('P1', 'v')])); c.importer(releve('C', ['P1'], [ligne('P1', 'w')]));
    assert.deepEqual(c.offres(), ['P1 u', 'P1 w']);
  },
  'plante en erreur, retirée de la fiche : ses offres, même déplacées, restent'(charger) {
    const c = charger();
    c.importer(releve('A', ['P614', 'P1041'], [ligne('P614', 'x'), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]));
    c.importer(releve('B', ['P615'], [ligne('P615', '')]));
    assert.deepEqual(c.offres(), ['P1041 kanzan', 'P614 x']);
  },
  'panne silencieuse (core/chutes.py) : plantes retirées du relevé, leurs offres restent ; sans la retenue elles seraient effacées'(charger) {
    const bon = () => releve('A', ['P1', 'P2', 'P3', 'P4'], ['P1', 'P2', 'P3', 'P4'].map((p) => ligne(p, 'bon')));
    let c = charger(); c.importer(bon());
    c.importer(releve('B', ['P4'], [ligne('P4', 'neuf')]));   // P1 à P3 retenues par run.py
    assert.deepEqual(c.offres(), ['P1 bon', 'P2 bon', 'P3 bon', 'P4 neuf']);
    c = charger(); c.importer(bon());
    c.importer(releve('B', ['P1', 'P2', 'P3', 'P4'], [ligne('P1', ''), ligne('P2', ''), ligne('P3', ''), ligne('P4', 'neuf')]));
    assert.deepEqual(c.offres(), ['P4 neuf']);
  },
  'deux campagnes d\'une pépinière : la plus récente gagne, ensemble ou non, dans les deux ordres'(charger) {
    const dater = (l, d) => { l[10] = d; return l; };
    const a = () => releve('MPE-2026-12-15-AUTO-L1', ['P1', 'P2'], [dater(ligne('P1', 'vieux'), '17/12/2026'), dater(ligne('P9', 'vieux2', 'Déplacé depuis P2'), '17/12/2026')], 'Pép', '17/12/2026');
    const b = () => releve('MPE-2026-12-20-AUTO-L1', ['P1', 'P2'], [dater(ligne('P1', 'neuf'), '21/12/2026'), dater(ligne('P2', ''), '21/12/2026')], 'Pép', '21/12/2026');
    for (const envoi of [[[a(), b()]], [[b(), a()]], [[a()], [b()]], [[b()], [a()]]]) {
      const c = charger(); envoi.forEach((x) => c.importer(...x));
      assert.deepEqual(c.offres(), ['P1 neuf']);
      assert.equal(c.feuilles['Relevés'].getLastRow(), 3);   // les deux relevés au registre
    }
  },
  'même jour : la campagne la plus récente gagne ; plante absente du nouveau relevé gardée'(charger) {
    const a = () => releve('MPE-2026-12-20-AUTO-L1', ['P1', 'P2'], [ligne('P1', 'vieux'), ligne('P2', 'reste')]);
    const b = () => releve('MPE-2026-12-22-AUTO-L1', ['P1'], [ligne('P1', 'neuf')]);
    for (const envoi of [[a(), b()], [b(), a()]]) {
      const c = charger(); c.importer(...envoi);
      assert.deepEqual(c.offres(), ['P1 neuf', 'P2 reste']);
    }
  },
  'onglet Relevés plein : agrandi avant de toucher à Offres'(charger) {
    const c = charger(), f = c.feuilles['Relevés'], insere = f.insertRowsAfter.bind(f);
    c.importer(releve('A', ['P1'], [ligne('P1', 'u')]));
    assert.equal(f.getMaxRows(), f.getLastRow());
    f.insertRowsAfter = () => { throw new Error('refus'); };
    assert.throws(() => c.importer(releve('B', ['P1'], [ligne('P1', 'v')])));
    assert.deepEqual(c.offres(), ['P1 u']);
    f.insertRowsAfter = insere; c.importer(releve('B', ['P1'], [ligne('P1', 'v')]), releve('C', ['P2'], [ligne('P2', 'w')]));
    assert.deepEqual(c.offres(), ['P1 v', 'P2 w']); assert.equal(f.getLastRow(), 4);
  },
  'anciens relevés de 16 à 22 colonnes : importés, colonnes manquantes vides'(charger) {
    for (let k = 16; k <= 23; k++) {
      const c = charger(), l = ligne('P1', 'u'); l[15] = '40 cm'; l[22] = 'Blanc';
      c.importer({...releve('A' + k, ['P1'], [l]), colonnes: k});
      const vu = c.feuilles.Offres.l[1]; assert.deepEqual([vu.length, vu[15], vu[22]], [23, '40 cm', k === 23 ? 'Blanc' : '']);
    }
  },
  'titres de la Sheet absents ou faux : rien d\'effacé ni d\'importé, puis import dès qu\'ils sont corrigés'(charger) {
    for (const abimer of [(t) => t.slice(0, 20), (t) => [...t.slice(0, 20), '', '', ''], (t) => { [t[20], t[21]] = [t[21], t[20]]; return t; }]) {
      const c = charger(), f = c.feuilles.Offres, bons = [...c.COLONNES];
      c.importer(releve('A', ['P1'], [ligne('P1', 'u')]));
      f.l[0] = abimer([...bons]); const avant = JSON.stringify(f.l);
      assert.throws(() => c.importer(releve('B', ['P1'], [ligne('P1', 'v')])), /U1 : écrire « Circonférence du tronc »/);
      assert.throws(() => c.aLaMain(releve('B', ['P1'], [ligne('P1', 'v')])), /rien n'a été importé/);
      assert.equal(JSON.stringify(f.l), avant); assert.equal(c.feuilles['Relevés'].getLastRow(), 2);
      f.l[0] = bons.map((x) => (x === 'Âge' ? ' âge\u00a0' : x)); c.importer(releve('B', ['P1'], [ligne('P1', 'v')]));
      assert.deepEqual(c.offres(), ['P1 v']);
    }
  },
  'import automatique, titres faux : attend sans rien lire, sans erreur'(charger) {
    const c = charger(); let lu = 0;
    c.LockService = {getDocumentLock: () => ({tryLock: () => true, releaseLock() {}})};
    c.lireGithub_ = () => { lu++; return ''; }; c.feuilles.Offres.l[0][22] = '';
    c.importerNouveauxReleves(); assert.equal(lu, 0);
    c.feuilles.Offres.l[0][22] = 'Couleur'; c.importerNouveauxReleves(); assert.equal(lu, 1);
  },
  'corrections d\'offres : la couleur va dans sa colonne, pas dans Notes'(charger) {
    const c = charger(), f = c.feuilles.Offres;
    const a = ligne('P1', 'u', 'x'); a[2] = 'Alba'; const b = ligne('P1', 'v', 'Couleur : jaune');
    c.importer(releve('A', ['P1'], [a, b]));
    const ui = {alert: () => 1, ButtonSet: {}, Button: {OK: 1}};
    c.SpreadsheetApp.getUi = () => ui; c.SpreadsheetApp.getActive = c.SpreadsheetApp.getActiveSpreadsheet;
    c.demanderCorrection_ = () => 'C1'; c.dejaFait_ = () => false; c.creerFiches_ = () => 0;
    c.PropertiesService = {getScriptProperties: () => ({setProperty() {}, getProperty: () => 'x'})};
    c.lireGithub_ = () => ['t', ['P1', 'Pép', 'u', 'Alba', '', 'MODIF', 'P1', 'x', 'Espèce type', '', 'Couleur : Blanc ; Vendu sous : Alba', '', '', '', ''].join('\t')].join('\n');
    c.appliquerCorrections();
    assert.deepEqual([f.l[1][2], f.l[1][13], f.l[1][22]], ['Espèce type', 'x ; Vendu sous : Alba', 'Blanc']);
    assert.deepEqual([f.l[2][13], f.l[2][22]], ['Couleur : jaune', '']);
  },
  'import automatique : les plus anciennes campagnes d\'abord'(charger) {
    const c = charger(), vus = [];
    c.lireGithub_ = () => 'JTR-2026-12-20-AUTO-L1\nMPE-2026-12-15-AUTO-L2\nMPE-2026-12-15-AUTO-L1\n';
    c.LockService = {getDocumentLock: () => ({tryLock: () => true, releaseLock() {}})};
    c.importerLot_ = (x) => vus.push(...x); c.importerNouveauxReleves();
    assert.deepEqual(vus, ['MPE-2026-12-15-AUTO-L2', 'MPE-2026-12-15-AUTO-L1', 'JTR-2026-12-20-AUTO-L1']);
  },
};

if (require.main === module) {
  let rates = 0;
  for (const fichier of FICHIERS) for (const [nom, f] of Object.entries(essais)) {
    try { f(() => charger(fichier)); console.log('ok   ' + nom); } catch (e) { rates++; console.log('RATÉ ' + fichier + ' ' + nom + ' : ' + e.message); }
  }
  process.exit(rates ? 1 : 0);
}
