// Charge outils/import_releve.gs avec une fausse Sheet. Lancé par tests/test_import_releve.py (node).
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const FICHIERS = ['import_releve.gs', 'import_releve_22_colonnes.gs']
  .filter((f) => fs.existsSync(path.join(__dirname, '..', 'outils', f)));   // la 2e : avec les colonnes tronc et âge

class Feuille {
  constructor(lignes) { this.l = lignes; }
  getMaxRows() { return Math.max(this.l.length, 1); }
  getLastRow() { return this.l.length; }
  appendRow(l) { this.l.push(l); }
  getMaxColumns() { return 22; }
  insertRowsAfter(n, k) { for (let i = 0; i < k; i++) this.l.push(Array(22).fill('')); }
  deleteRows(n, k) { this.l.splice(n - 1, k); }
  clearContents() { this.l = []; }
  getRange(r, c, nr, nc) {
    return {
      getValues: () => Array.from({length: nr}, (_, i) => Array.from({length: nc}, (_, j) => (this.l[r - 1 + i] || [])[c - 1 + j] ?? '')),
      setValues: (v) => { assert.equal(v.length, nr); v.forEach((x, i) => { this.l[r - 1 + i] = this.l[r - 1 + i] || Array(22).fill(''); x.forEach((y, j) => { this.l[r - 1 + i][c - 1 + j] = y; }); }); },
      setNumberFormat: () => {},
    };
  }
}

function ligne(id, lien, notes = '', pep = 'Pép', prix = '5') {
  const l = Array(22).fill(''); l[0] = id; l[3] = pep; l[4] = lien; l[5] = lien ? prix : ''; l[10] = '22/12/2026';
  l[13] = lien ? notes : 'Non trouvé'; return l;
}
const releve = (id, plantes, lignes, pep = 'Pép') => ({id, fiche: {pepiniere: pep, plantes, date: '22/12/2026', fichier: id, nb_lignes: lignes.length, resultat: 'Complet'}, lignes});

function charger(fichier) {
  const code = fs.readFileSync(path.join(__dirname, '..', 'outils', fichier), 'utf8');
  const f = {Offres: new Feuille([Array(22).fill('ID')]), 'Relevés': new Feuille([Array(11).fill('Relevé')])}, depot = {};
  const ctx = {console: {error: () => {}}, SpreadsheetApp: {getActiveSpreadsheet: () => ({getSheetByName: (n) => f[n], insertSheet: (n) => (f[n] = new Feuille([]))})},
    PropertiesService: {getScriptProperties: () => ({getProperty: () => 'x'})},
    LockService: {getDocumentLock: () => ({waitLock() {}, releaseLock() {}})},
    UrlFetchApp: {fetch: (u) => ctx.UrlFetchApp.fetchAll([{url: u}])[0], fetchAll: (rs) => rs.map((r) => {
      const c = decodeURI(r.url).replace(/.*contents\//, '').replace(/\?.*/, '');
      return {getResponseCode: () => (depot[c] === undefined ? 404 : 200), getContentText: () => depot[c]};
    })}};
  vm.createContext(ctx); vm.runInContext(code, ctx);
  const n = ctx.COLONNES.length, entete = ctx.COLONNES.join('\t');
  const poser = (x) => { depot['releves/' + x.id + '.json'] = JSON.stringify(x.fiche); depot[x.id] = [entete, ...x.lignes.map((l) => l.slice(0, n).join('\t'))].join('\n') + '\n'; };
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
};

if (require.main === module) {
  let rates = 0;
  for (const fichier of FICHIERS) for (const [nom, f] of Object.entries(essais)) {
    try { f(() => charger(fichier)); console.log('ok   ' + nom); } catch (e) { rates++; console.log('RATÉ ' + fichier + ' ' + nom + ' : ' + e.message); }
  }
  process.exit(rates ? 1 : 0);
}
