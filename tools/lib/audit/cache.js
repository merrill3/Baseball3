// Reading the audit cache (ratings overhaul packet A3). The cache is CACHE/pitches-YYYY-MM.tsv.gz plus
// CACHE/manifest.json, written by tools/lib/audit/reduce.js (MLB) and, from A5, by the engine export.
// manifest(dir), manifestHash(dir) ('sha256:...', for an output's inputs.manifest), files(dir, opts),
// each(dir, onRow, opts): streams every pitch in order as an object with typed values (numbers as numbers, text as
// strings, blanks as null). opts: years [2025], months ['2025-07'], cols (keep only these keys, faster), verify (check
// each file's SHA-256 against the manifest first). Resolves with the number of rows.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const csv = require('../csv');

function manifest(dir) {
  const f = path.join(dir, 'manifest.json');
  if (!fs.existsSync(f)) throw new Error('no manifest.json in ' + dir + ' (run node tools/audit.js reduce RAW CACHE)');
  return JSON.parse(fs.readFileSync(f, 'utf8'));
}
const manifestHash = (dir) => 'sha256:' + crypto.createHash('sha256').update(fs.readFileSync(path.join(dir, 'manifest.json'))).digest('hex');

function files(dir, opts) {
  opts = opts || {};
  const man = manifest(dir);
  return Object.keys(man.months).sort()
    .filter((m) => (!opts.years || opts.years.includes(Number(m.slice(0, 4)))) && (!opts.months || opts.months.includes(m)))
    .map((m) => Object.assign({ month: m, path: path.join(dir, man.months[m].file) }, man.months[m]));
}

async function each(dir, onRow, opts) {
  opts = opts || {};
  const man = manifest(dir);
  const type = Object.fromEntries(man.columns.map((c) => [c.name, c.type]));
  let n = 0;
  for (const f of files(dir, opts)) {
    if (opts.verify && crypto.createHash('sha256').update(fs.readFileSync(f.path)).digest('hex') !== f.sha256) {
      throw new Error(f.file + ': SHA-256 differs from the manifest');
    }
    let keep = null;
    await csv.each(f.path, (v, h) => {
      if (!keep) keep = h.map((k, i) => [k, i, type[k] === 'text']).filter(([k]) => !opts.cols || opts.cols.includes(k));
      const r = {};
      for (const [k, i, text] of keep) { const s = v[i]; r[k] = s === '' || s === undefined ? null : text ? s : Number(s); }
      onRow(r, n++);
    });
  }
  return n;
}

module.exports = { manifest, manifestHash, files, each };
