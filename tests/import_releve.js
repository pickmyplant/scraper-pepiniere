// Charge outils/import_releve.gs avec une fausse Sheet. Lancé par tests/test_import_releve.py (node).
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const FICHIERS = ['import_releve.gs', 'import_releve_22_colonnes.gs']
  .filter((f) => fs.existsSync(path.join(__dirname, '..', 'outils', f)));   // la 2e : avec les colonnes tronc et âge

class Feuille {
  constructor(lignes) { this.l = lignes; }
  getMaxRows() { return Math.max(this.l.length, 1); }
  getLastRow() { let i = this.l.length; while (i > 0 && this.l[i - 1].every((x) => x === '')) i--; return i; }
  appendRow(l) { this.l.push(l); }
  getMaxColumns() { return 22; }
  insertRowsAfter(n, k) { for (let i = 0; i < k; i++) this.l.push(Array(22).fill('')); }
  deleteRows(n, k) { this.l.splice(n - 1, k); }
  clearContents() { this.l = []; }
  getRange(r, c, nr, nc) {
    if (r + (nr || 1) - 1 > this.getMaxRows()) throw new Error('hors de la grille');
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
const releve = (id, plantes, lignes, pep = 'Pép', date = '22/12/2026') => ({id, fiche: {pepiniere: pep, plantes, date, fichier: id, nb_lignes: lignes.length, resultat: 'Complet'}, lignes});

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
