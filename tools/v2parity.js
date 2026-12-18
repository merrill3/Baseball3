// v2's parity check (R2.3c1 step 1; docs/overhaul/phase2-r23.md section 2, R2.3c step 1): audit-cache-v2 against v1, before
// any fit reads v2. It checks nothing in the engine.
// Usage: node tools/v2parity.js V1CACHE V2CACHE [--json=FILE]
//   V1CACHE, V2CACHE: the two releases' folders (pitches-YYYY-MM.tsv.gz, manifest.json, manifest-sc20xx.json; runbook.md,
//   "Getting the cache").
// 1. Rows per day: v2's manifest-sc20xx.json against v1's committed manifests (tools/lib/audit/manifest-sc20xx.json).
// 2. Per month, the shared columns' cells: each pitch matched by game_pk, at_bat_number and pitch_number; the count of
//    differing cells by column (numbers compared as numbers, text as text; a blank against a value differs), and the pitches
//    found in one release only. A column whose differing share is 0.1% of its cells or more is a miss (the plan's bar).
// 3. hit_distance_sc's blanks by bb_type (balls in play) and on pitches that weren't in play.
// Exit 1 on a miss (a day's rows differ, a pitch in one release only, or a column at 0.1% or more), 0 otherwise.
'use strict';
const fs = require('fs');
const path = require('path');
const csv = require('./lib/csv');
const cache = require('./lib/audit/cache');

const BAR = 0.001; // the plan's: a differing share under 0.1% of a column's cells is noise
const KEY = (v, ix) => v[ix.game_pk] + '|' + v[ix.at_bat_number] + '|' + v[ix.pitch_number];

function rowsPerDay(v2dir) {
  const out = { days: 0, differ: [], v1Only: [], v2Only: [] };
  for (const y of [2024, 2025, 2026]) {
    const a = JSON.parse(fs.readFileSync(path.join(__dirname, 'lib', 'audit', 'manifest-sc' + y + '.json'), 'utf8')).days;
    const b = JSON.parse(fs.readFileSync(path.join(v2dir, 'manifest-sc' + y + '.json'), 'utf8')).days;
    for (const d of new Set(Object.keys(a).concat(Object.keys(b)))) {
      if (!a[d]) { out.v2Only.push(d); continue; }
      if (!b[d]) { out.v1Only.push(d); continue; }
      out.days++;
      if (a[d].rows !== b[d].rows) out.differ.push({ day: d, v1: a[d].rows, v2: b[d].rows });
    }
  }
  return out;
}

async function compareMonth(f1, f2, type) {
  let h1 = null, ix1 = null;
  const v1 = new Map();
  await csv.lines(f1, (l, i) => {
    if (i === 0) { h1 = l.split('\t'); ix1 = {}; h1.forEach((k, j) => { ix1[k] = j; }); return; }
    if (!l) return;
    const v = l.split('\t');
    v1.set(KEY(v, ix1), l);
  });
  let h2 = null, ix2 = null, shared = null;
  const res = { rows1: v1.size, rows2: 0, only1: 0, only2: 0, cells: {}, differ: {}, examples: {}, hd: {} };
  await csv.lines(f2, (l, i) => {
    if (i === 0) {
      h2 = l.split('\t'); ix2 = {}; h2.forEach((k, j) => { ix2[k] = j; });
      shared = h1.filter((k) => ix2[k] !== undefined);
      for (const k of shared) { res.cells[k] = 0; res.differ[k] = 0; }
      return;
    }
    if (!l) return;
    res.rows2++;
    const v = l.split('\t'), k = KEY(v, ix2);
    // hit_distance_sc's blanks: balls in play by bb_type, and pitches not in play.
    if (ix2.hit_distance_sc !== undefined) {
      const inPlay = v[ix2.description] === 'hit_into_play', bt = inPlay ? (v[ix2.bb_type] || '(none)') : '(not in play)';
      const c = res.hd[bt] = res.hd[bt] || { n: 0, blank: 0 };
      c.n++; if (v[ix2.hit_distance_sc] === '' || v[ix2.hit_distance_sc] === undefined) c.blank++;
    }
    const l1 = v1.get(k);
    if (l1 === undefined) { res.only2++; return; }
    v1.delete(k);
    const u = l1.split('\t');
    for (const c of shared) {
      res.cells[c]++;
      const a = u[ix1[c]] === undefined ? '' : u[ix1[c]], b = v[ix2[c]] === undefined ? '' : v[ix2[c]];
      if (a === b) continue;
      const same = type[c] === 'number' && a !== '' && b !== '' && Number(a) === Number(b);
      if (same) continue;
      res.differ[c]++;
      if (!res.examples[c]) res.examples[c] = { key: k, v1: a, v2: b };
    }
  });
  res.only1 = v1.size;
  return res;
}

async function main() {
  const argv = process.argv.slice(2);
  const pos = argv.filter((s) => !s.startsWith('--'));
  const jsonOut = (argv.find((s) => s.startsWith('--json=')) || '').slice(7) || null;
  if (pos.length < 2) { console.error('usage: node tools/v2parity.js V1CACHE V2CACHE [--json=FILE]'); process.exit(2); }
  const [d1, d2] = pos;
  const m1 = cache.manifest(d1), m2 = cache.manifest(d2);
  const type = Object.fromEntries(m2.columns.map((c) => [c.name, c.type]));
  const cols1 = m1.columns.map((c) => c.name), cols2 = m2.columns.map((c) => c.name);
  const out = { tool: 'v2parity', bar: BAR, columns: { v1: cols1.length, v2: cols2.length, onlyV1: cols1.filter((c) => !cols2.includes(c)), onlyV2: cols2.filter((c) => !cols1.includes(c)) } };
  out.days = rowsPerDay(d2);
  console.log('Rows per day (v2 manifest-sc20xx against v1\'s committed manifests): ' + out.days.days + ' days in both, ' + out.days.differ.length + ' differ' +
    (out.days.v1Only.length ? ', ' + out.days.v1Only.length + ' only in v1' : '') + (out.days.v2Only.length ? ', ' + out.days.v2Only.length + ' only in v2' : ''));
  for (const d of out.days.differ) console.log('  ' + d.day + ': v1 ' + d.v1 + ', v2 ' + d.v2);
  console.log('Columns: v1 ' + cols1.length + ', v2 ' + cols2.length + '; only in v2: ' + (out.columns.onlyV2.join(', ') || 'none') + '; only in v1: ' + (out.columns.onlyV1.join(', ') || 'none'));
  const months = Array.from(new Set(Object.keys(m1.months).concat(Object.keys(m2.months)))).sort();
  out.months = {};
  const tot = { cells: {}, differ: {}, examples: {}, hd: {}, only1: 0, only2: 0, rows1: 0, rows2: 0 };
  for (const mo of months) {
    if (!m1.months[mo] || !m2.months[mo]) { out.months[mo] = { missing: !m1.months[mo] ? 'v1' : 'v2' }; console.log('  ' + mo + ': only in ' + (m1.months[mo] ? 'v1' : 'v2')); continue; }
    const r = await compareMonth(path.join(d1, m1.months[mo].file), path.join(d2, m2.months[mo].file), type);
    const bad = Object.keys(r.differ).filter((c) => r.differ[c] > 0);
    out.months[mo] = { rows1: r.rows1, rows2: r.rows2, only1: r.only1, only2: r.only2, matched: r.cells.game_pk, differ: Object.fromEntries(bad.map((c) => [c, r.differ[c]])) };
    console.log('  ' + mo + ': rows v1 ' + r.rows1 + ', v2 ' + r.rows2 + (r.only1 || r.only2 ? ', only v1 ' + r.only1 + ', only v2 ' + r.only2 : '') +
      '; columns with differing cells: ' + (bad.length ? bad.map((c) => c + ' ' + r.differ[c]).join(', ') : 'none'));
    for (const k of ['only1', 'only2', 'rows1', 'rows2']) tot[k] += r[k];
    for (const c in r.cells) { tot.cells[c] = (tot.cells[c] || 0) + r.cells[c]; tot.differ[c] = (tot.differ[c] || 0) + r.differ[c]; if (r.examples[c] && !tot.examples[c]) tot.examples[c] = r.examples[c]; }
    for (const b in r.hd) { const t = tot.hd[b] = tot.hd[b] || { n: 0, blank: 0 }; t.n += r.hd[b].n; t.blank += r.hd[b].blank; }
  }
  out.total = { rows1: tot.rows1, rows2: tot.rows2, only1: tot.only1, only2: tot.only2, columns: {} };
  console.log('\nShared columns, all months (cells compared, differing, share):');
  const misses = [];
  for (const c of Object.keys(tot.cells)) {
    const sh = tot.cells[c] ? tot.differ[c] / tot.cells[c] : 0;
    out.total.columns[c] = { cells: tot.cells[c], differ: tot.differ[c], share: sh };
    if (tot.differ[c]) console.log('  ' + c + ': ' + tot.differ[c] + ' of ' + tot.cells[c] + ' (' + (100 * sh).toFixed(4) + '%)' + (sh >= BAR ? '  MISS' : '') +
      (tot.examples[c] ? '  e.g. ' + tot.examples[c].key + ' "' + tot.examples[c].v1 + '" -> "' + tot.examples[c].v2 + '"' : ''));
    // a month at the bar counts too (the plan reads the cells per month)
    for (const mo in out.months) { const d = out.months[mo].differ; if (d && d[c] && d[c] / out.months[mo].matched >= BAR) misses.push(c + ' in ' + mo + ' ' + (100 * d[c] / out.months[mo].matched).toFixed(3) + '%'); }
    if (sh >= BAR) misses.push(c + ' ' + (100 * sh).toFixed(3) + '%');
  }
  if (!Object.values(tot.differ).some((x) => x)) console.log('  none differ');
  out.hit_distance_sc = tot.hd;
  console.log('\nhit_distance_sc blanks (v2): ' + Object.keys(tot.hd).sort().map((b) => b + ' ' + tot.hd[b].blank + ' of ' + tot.hd[b].n + ' (' + (100 * tot.hd[b].blank / tot.hd[b].n).toFixed(2) + '%)').join('; '));
  if (out.days.differ.length || out.days.v1Only.length || out.days.v2Only.length) misses.push('rows per day');
  if (tot.only1 || tot.only2) misses.push('pitches in one release only (v1 ' + tot.only1 + ', v2 ' + tot.only2 + ')');
  for (const mo in out.months) if (out.months[mo].missing) misses.push(mo + ' only in ' + (out.months[mo].missing === 'v1' ? 'v1' : 'v2'));
  out.misses = Array.from(new Set(misses));
  console.log('\n' + (out.misses.length ? 'PARITY MISS: ' + out.misses.join('; ') : 'parity: v2 matches v1 (rows per day, every shared column under ' + (100 * BAR) + '% of cells)'));
  if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(out, null, 1) + '\n');
  process.exit(out.misses.length ? 1 : 0);
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(2); });
module.exports = { rowsPerDay, compareMonth };
