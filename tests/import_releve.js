// Charge outils/import_releve.gs avec une fausse Sheet. Lancé par tests/test_import_releve.py (node).
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const code = fs.readFileSync(path.join(__dirname, '..', 'outils', 'import_releve.gs'), 'utf8');

class Feuille {
  constructor(lignes) { this.l = lignes; }
  getMaxRows() { return Math.max(this.l.length, 1); }
  getLastRow() { return this.l.length; }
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

function charger(parOrigine) {
  const f = {Offres: new Feuille([Array(22).fill('ID')]), 'Relevés': new Feuille([Array(11).fill('Relevé')])}, depot = {};
  const ctx = {console: {error: () => {}}, SpreadsheetApp: {getActiveSpreadsheet: () => ({getSheetByName: (n) => f[n], insertSheet: (n) => (f[n] = new Feuille([]))})},
    PropertiesService: {getScriptProperties: () => ({getProperty: () => 'x'})},
    UrlFetchApp: {fetchAll: (rs) => rs.map((r) => {
      const c = decodeURI(r.url).replace(/.*contents\//, '').replace(/\?.*/, '');
      return {getResponseCode: () => (depot[c] === undefined ? 404 : 200), getContentText: () => depot[c]};
    })}};
  vm.createContext(ctx); vm.runInContext(code, ctx);
  if (parOrigine !== undefined) ctx.SUPPRESSION_PAR_ORIGINE = parOrigine;
  const entete = ctx.COLONNES.join('\t');
  ctx.importer = (...rs) => {
    rs.forEach((x) => { depot['releves/' + x.id + '.json'] = JSON.stringify(x.fiche); depot[x.id] = [entete, ...x.lignes.map((l) => l.join('\t'))].join('\n') + '\n'; });
    ctx.importerLot_(rs.map((x) => x.id));
  };
  ctx.offres = () => f.Offres.l.slice(1).filter((l) => l[0] && l[4]).map((l) => l[0] + ' ' + l[4]).sort();
  ctx.feuilles = f;
  return ctx;
}
module.exports = {charger, ligne, releve, Feuille};

const essais = {
  'désactivée par défaut'() { assert.strictEqual(charger().SUPPRESSION_PAR_ORIGINE, false); },
  'cible ajoutée à la fin de la fiche : pas une plante relevée'() {
    const c = charger();
    const l = [ligne('P614', ''), ligne('P1041', 'u1', 'Déplacé depuis P614')];
    assert.deepEqual([...c.plantesRelevees_(['P614', 'P1041'], l)], ['P614']);
    assert.deepEqual([...c.plantesRelevees_(['P614', 'P1041'], [...l, ligne('P1041', 'u2')])], ['P614', 'P1041']);
  },
  'offre déplacée par un lot, effacée par le lot de la fiche d\'arrivée : défaut actuel, corrigé'() {
    const l7 = () => releve('L7', ['P614', 'P1041'], [ligne('P614', ''), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]);
    const l15 = () => releve('L15', ['P1041'], [ligne('P1041', '')]);
    for (const [regle, attendu] of [[false, []], [true, ['P1041 kanzan']]]) {
      const c = charger(regle); c.importer(l7()); c.importer(l15());
      assert.deepEqual(c.offres(), attendu);
    }
  },
  'l\'inverse : le lot qui déplace n\'efface pas les offres propres de la fiche d\'arrivée'() {
    const c = charger(true);
    c.importer(releve('L15', ['P1041'], [ligne('P1041', 'okame')]));
    c.importer(releve('L7', ['P614', 'P1041'], [ligne('P614', ''), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]));
    assert.deepEqual(c.offres(), ['P1041 kanzan', 'P1041 okame']);
  },
  'ancienne ligne déplacée, fiche d\'arrivée plus relevée : partie avec la plante d\'origine'() {
    for (const [regle, attendu] of [[false, ['P695 rose', 'P934 rose']], [true, ['P695 rose']]]) {
      const c = charger(regle);
      c.importer(releve('A', ['P695', 'P934'], [ligne('P695', ''), ligne('P934', 'rose', 'Déplacé depuis P695')]));
      c.importer(releve('B', ['P695'], [ligne('P695', 'rose')]));
      assert.deepEqual(c.offres(), attendu);
    }
  },
  'même produit trouvé directement par la fiche d\'arrivée : pas de doublon, ni séparément ni ensemble'() {
    const a = () => releve('A', ['P614', 'P1041'], [ligne('P614', ''), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]);
    const b = () => releve('B', ['P1041'], [ligne('P1041', 'kanzan')]);
    let c = charger(true); c.importer(a()); c.importer(b()); assert.deepEqual(c.offres(), ['P1041 kanzan']);
    c = charger(true); c.importer(a(), b()); assert.deepEqual(c.offres(), ['P1041 kanzan']);
  },
  'une autre pépinière n\'est jamais touchée'() {
    const c = charger(true);
    c.importer(releve('A', ['P1'], [ligne('P1', 'u', '', 'Autre')], 'Autre'));
    c.importer(releve('B', ['P1'], [ligne('P1', '')]));
    assert.deepEqual(c.offres(), ['P1 u']);
  },
  'plante en erreur (relevé Partiel) : ses offres, même déplacées, restent'() {
    const c = charger(true);
    c.importer(releve('A', ['P614', 'P1041'], [ligne('P614', 'x'), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]));
    c.importer(releve('B', ['P615'], [ligne('P615', '')]));   // P614 retirée de fiche.plantes par run.py
    assert.deepEqual(c.offres(), ['P1041 kanzan', 'P614 x']);
  },
  'relevé qui perd plus de la moitié des offres : retenu, rien d\'effacé, visible dans Relevés'() {
    const c = charger(true), n = (k) => Array.from({length: k}, (_, i) => ligne('P1', 'u' + i));
    c.importer(releve('A', ['P1'], n(30)));
    c.importer(releve('B', ['P1'], n(10)));
    assert.equal(c.offres().length, 30);
    const reg = c.feuilles['Relevés'].l[2];
    assert.equal(reg[0], 'B (retenu)'); assert.equal(reg[9], 'Partiel'); assert.match(reg[10], /10 offre\(s\) au lieu de 30/);
    c.importer(releve('C', ['P1'], n(15)));   // la moitié : accepté
    assert.equal(c.offres().length, 15);
  },
  'baisse revue par un second relevé : acceptée ; relevé vide : toujours retenu'() {
    const c = charger(true), n = (k) => Array.from({length: k}, (_, i) => ligne('P1', 'u' + i));
    c.importer(releve('A', ['P1'], n(30))); c.importer(releve('B', ['P1'], n(10))); c.importer(releve('C', ['P1'], n(10)));
    assert.equal(c.offres().length, 10);
    const d = charger(true);
    d.importer(releve('A', ['P1'], n(30))); d.importer(releve('B', ['P1'], [ligne('P1', '')])); d.importer(releve('C', ['P1'], [ligne('P1', '')]));
    assert.equal(d.offres().length, 30);
  },
  'essai à blanc : liste les différences sans rien effacer'() {
    const c = charger(true);
    c.importer(releve('A', ['P614', 'P1041'], [ligne('P614', 'x'), ligne('P1041', 'kanzan', 'Déplacé depuis P614')]));
    const avant = c.offres(), ex = c.lireExistantes_(c.feuilles.Offres, true);
    const r = c.comparerRegles_(ex, [releve('L15', ['P1041'], [ligne('P1041', '')])]);
    assert.equal(r.lignes[1][0], 'Gardée par la nouvelle règle'); assert.equal(r.lignes[1][2], 'P1041');
    assert.equal(c.comparerRegles_(ex, [releve('L7', ['P614'], [ligne('P614', 'x')])]).lignes[1][0], 'Effacée par la nouvelle règle seulement');
    const v = c.comparerRegles_(ex, [releve('L9', ['P847'], [ligne('P847', 'kanzan?variant=2')])]).lignes[1];
    assert.match(v[0], /^À VÉRIFIER, non effacée.*P847/); assert.equal(v[2], 'P1041');
    assert.deepEqual(c.offres(), avant);
  },
};

if (require.main === module) {
  let rates = 0;
  for (const [nom, f] of Object.entries(essais)) {
    try { f(); console.log('ok   ' + nom); } catch (e) { rates++; console.log('RATÉ ' + nom + ' : ' + e.message); }
  }
  process.exit(rates ? 1 : 0);
}
