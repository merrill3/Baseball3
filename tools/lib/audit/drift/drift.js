// The drift guard's logic (R2.3x; docs/overhaul/phase2-r23.md section 2, "The drift guard"), for tools/driftcheck.js and its
// tests. Pure functions on the JSON the tools already write: tools/batladder.js --json, tools/pitchladder.js --json and
// tools/seasontest.js --json (tools/lib/leagueline.js). Reads files only in the CLI.
//
// A run   { tool: 'driftrun', bat: <batladder json>, pitch: <pitchladder json>, seasons: { seed: <seasontest json line> } }
// A base  { tool: 'driftbase', ref_seed, rule, values: { key: { base, band, seeds, row, src, field[, machine] } },
//           verdicts: { 'bat|id': verdict }, text: { 'bat|id': engine text of a row with no numbers } }
// Keys: 'bat|<row id>|<field>', 'pitch|<row id>|<field>', 'season<seed>|<measure id>'. A ladder row's fields come from its
// engine text's shape (p5 / p25 / p50 / p75 / p95 / width for a percentile row, est / lo / hi for an interval, value for a
// single number; v1, v2 ... otherwise) plus n.
//
// The noise band (Claude's defaults, R2.3x): twice the value's spread across the base seeds, the spread being the range
// (highest less lowest). With three seeds, an engine change that only re-rolls the dice still flags about one value in eleven
// (a simulation of normal noise: 9%; 3x the range would give 4%, five seeds at 2x 1.4%). A value that is the same on every seed gets the floor instead: 1% of the base value or 0.001,
// whichever is larger. Ladder values are compared on the base's reference seed (the ladders' gate seed, 1); the league line
// seed by seed, each against the mean of that seed's base runs. A season's time is the machine's: compare it on the same machine.
'use strict';

const NUM = /-?\d+(?:\.\d+)?(?:e[-+]?\d+)?/gi;
const SHAPES = {
  '# / # / # / # / #  (width #x)': ['p5', 'p25', 'p50', 'p75', 'p95', 'width'],
  '# / # / # / # / #  (max #)': ['p5', 'p25', 'p50', 'p75', 'p95', 'max'],
  '# / # / # / #  (width #x)': ['t10', 't30', 't70', 't90', 'width'],
  '# [#, #]': ['est', 'lo', 'hi'],
  '#': ['value'],
  '# (#)': ['value', 'paren']
};
const FLOOR_REL = 0.01, FLOOR_ABS = 0.001, BAND_X = 2;
const MACHINE = { 'league.seconds': 1 };

// A ladder row's numbers by name, or null when its engine text has none ("not built").
function fields(row) {
  const s = String(row.engine === undefined || row.engine === null ? '' : row.engine);
  const nums = (s.match(NUM) || []).map(Number);
  const out = {};
  if (nums.length) {
    const names = SHAPES[s.replace(NUM, '#')] || nums.map((_, i) => 'v' + (i + 1));
    nums.forEach((x, i) => { out[names[i]] = x; });
  }
  if (Number.isFinite(row.n)) out.n = row.n;
  return Object.keys(out).length ? out : null;
}

// A run's values: { key: number }, its verdicts { 'src|id': verdict }, and text rows { 'src|id': text }.
function flatten(run) {
  const values = {}, verdicts = {}, text = {}, shape = {};
  for (const src of ['bat', 'pitch']) {
    const lad = run[src];
    if (!lad) continue;
    for (const r of lad.rows || []) {
      if (!r.id) continue;
      const k = src + '|' + r.id;
      if (r.verdict !== undefined) verdicts[k] = r.verdict;
      const f = fields(r);
      const nums = String(r.engine === undefined || r.engine === null ? '' : r.engine).match(NUM);
      if (!nums) text[k] = String(r.engine);
      shape[k] = String(r.engine === undefined || r.engine === null ? '' : r.engine).replace(NUM, '#');
      if (f) for (const name in f) values[k + '|' + name] = f[name];
    }
  }
  for (const seed in run.seasons || {}) {
    const line = run.seasons[seed];
    for (const id in line) if (line[id] !== null && Number.isFinite(line[id])) values['season' + seed + '|' + id] = line[id];
  }
  return { values, verdicts, text, shape };
}

const seedOf = (lad) => String(lad.meta ? lad.meta.seed : lad.seed);

// Builds a run from the tools' JSON: bat and pitch ladders (one each) and any number of seasontest files.
function makeRun(bat, pitch, seasons) {
  const run = { tool: 'driftrun', bat: bat || null, pitch: pitch || null, seasons: {} };
  for (const s of seasons || []) run.seasons[String(s.seed)] = s.line;
  return run;
}

function band(xs, base) {
  const range = xs.length > 1 ? Math.max.apply(null, xs) - Math.min.apply(null, xs) : 0;
  return range > 0 ? BAND_X * range : Math.max(FLOOR_REL * Math.abs(base), FLOOR_ABS);
}

// The base from several runs of today's engine. bats / pitches: ladder JSONs, one per seed; seasons: seasontest JSONs, any
// number per seed (repeats where a run isn't deterministic). refSeed: the seed the ladders' gate runs on.
function makeBase(bats, pitches, seasons, refSeed, note) {
  refSeed = String(refSeed || '1');
  const values = {}, out = { tool: 'driftbase', version: 1, ref_seed: refSeed, note: note || '',
    rule: 'band = ' + BAND_X + ' x the range across the base seeds; a value the same on every seed: max(' + FLOOR_REL * 100 + '% of the base, ' + FLOOR_ABS + '); ladders on seed ' + refSeed + ', the league line seed by seed',
    seeds: {}, values: values, verdicts: {}, text: {}, shape: {}, counts: {} };
  for (const [src, list] of [['bat', bats], ['pitch', pitches]]) {
    if (!list || !list.length) continue;
    const bySeed = {};
    for (const lad of list) bySeed[seedOf(lad)] = flatten({ [src]: lad });
    out.seeds[src] = Object.keys(bySeed).sort();
    const ref = bySeed[refSeed];
    if (!ref) throw new Error(src + ' ladder: no run on the reference seed ' + refSeed);
    Object.assign(out.verdicts, ref.verdicts); Object.assign(out.text, ref.text); Object.assign(out.shape, ref.shape);
    out.counts[src] = counts(ref.verdicts, src);
    for (const key in ref.values) {
      const seeds = {};
      for (const s in bySeed) if (bySeed[s].values[key] !== undefined && bySeed[s].shape[key.split('|').slice(0, 2).join('|')] === ref.shape[key.split('|').slice(0, 2).join('|')]) seeds[s] = bySeed[s].values[key];
      const parts = key.split('|');
      values[key] = { src: src, row: parts[1], field: parts[2], base: ref.values[key], band: band(Object.values(seeds), ref.values[key]), seeds: seeds };
    }
  }
  if (seasons && seasons.length) {
    const per = {}; // id -> seed -> [values]
    for (const s of seasons) for (const id in s.line) {
      if (s.line[id] === null || !Number.isFinite(s.line[id])) continue;
      ((per[id] = per[id] || {})[String(s.seed)] = per[id][String(s.seed)] || []).push(s.line[id]);
    }
    out.seeds.season = Array.from(new Set(seasons.map((s) => String(s.seed)))).sort();
    for (const id in per) {
      const all = [].concat.apply([], Object.values(per[id]));
      for (const seed in per[id]) {
        const xs = per[id][seed], m = xs.reduce((a, b) => a + b, 0) / xs.length;
        const v = { src: 'season', row: id, field: 'seed ' + seed, base: m, band: band(all, m), seeds: per[id] };
        if (MACHINE[id]) v.machine = true;
        values['season' + seed + '|' + id] = v;
      }
    }
  }
  return out;
}

function counts(verdicts, src) {
  const c = { pass: 0, miss: 0, nb: 0 };
  for (const k in verdicts) {
    if (k.split('|')[0] !== src) continue;
    const v = verdicts[k];
    if (v === 'pass') c.pass++; else if (v === 'miss') c.miss++; else if (/not built|nb/.test(v)) c.nb++;
  }
  return c;
}

// Is a key named? A name is a row id (a ladder row's id, or a league-line id such as league.runs) or a whole key.
function namedBy(names, key) {
  const parts = key.split('|');
  return names.has(key) || names.has(parts[1]) || names.has(parts.slice(0, 2).join('|'));
}

// Compares a run with the base. names: the row ids the packet's report gives under "Moved".
// -> { moves: [{ key, src, row, field, base, after, move, band, x, named, machine }] largest first (by x),
//      missing: [{ key, named }], shape: [{ row, before, after, named }], fresh: [keys], flips: [{ row, before, after }],
//      skipped: [what wasn't compared], counts: { src: { before, after } }, unnamed: count, ok }
function compare(base, run, names, opts) {
  names = new Set(names || []);
  opts = opts || {};
  const a = flatten(run), res = { moves: [], missing: [], shape: [], fresh: [], flips: [], skipped: [], counts: {} };
  const srcs = { bat: !!run.bat, pitch: !!run.pitch };
  for (const src of ['bat', 'pitch']) {
    if (!base.seeds[src]) continue;
    if (!srcs[src]) { res.skipped.push(src + ' ladder not in the run'); continue; }
    const s = seedOf(run[src]);
    if (s !== String(base.ref_seed)) { res.skipped.push(src + ' ladder ran on seed ' + s + ', the base compares seed ' + base.ref_seed); srcs[src] = false; continue; }
    res.counts[src] = { before: base.counts[src], after: counts(a.verdicts, src) };
  }
  const seasonSeeds = new Set(Object.keys(run.seasons || {}));
  for (const s of base.seeds.season || []) if (!seasonSeeds.has(s)) res.skipped.push('season seed ' + s + ' not in the run');
  // Shapes and verdicts, row by row.
  for (const rk in base.shape) {
    const src = rk.split('|')[0];
    if (!srcs[src]) continue;
    if (a.shape[rk] === undefined) { res.missing.push({ key: rk, named: namedBy(names, rk) }); continue; }
    if (a.shape[rk] !== base.shape[rk]) res.shape.push({ row: rk, before: base.shape[rk], after: a.shape[rk], named: namedBy(names, rk) });
    if (base.verdicts[rk] !== undefined && a.verdicts[rk] !== base.verdicts[rk]) res.flips.push({ row: rk, before: base.verdicts[rk], after: a.verdicts[rk], named: namedBy(names, rk) });
  }
  for (const rk in a.shape) if (base.shape[rk] === undefined && srcs[rk.split('|')[0]]) res.fresh.push(rk);
  for (const key in base.values) {
    const v = base.values[key];
    if (v.src === 'season') { if (!seasonSeeds.has(key.slice(6, key.indexOf('|')))) continue; } else if (!srcs[v.src]) continue;
    const rk = key.split('|').slice(0, 2).join('|');
    if (v.src !== 'season' && (a.shape[rk] === undefined || a.shape[rk] !== base.shape[rk])) continue; // reported above
    if (a.values[key] === undefined) { res.missing.push({ key: key, named: namedBy(names, key) }); continue; }
    const after = a.values[key], move = after - v.base;
    if (Math.abs(move) > v.band) {
      const m = { key: key, src: v.src, row: v.row, field: v.field, base: v.base, after: after, move: move, band: v.band, x: Math.abs(move) / v.band, named: namedBy(names, key) };
      if (v.machine) m.machine = true;
      res.moves.push(m);
    }
  }
  for (const key in a.values) {
    if (base.values[key] !== undefined) continue;
    const rk = key.split('|').slice(0, 2).join('|');
    if (key.startsWith('season') ? seasonSeeds.has(key.slice(6, key.indexOf('|'))) : base.shape[rk] !== undefined && a.shape[rk] === base.shape[rk]) res.fresh.push(key);
  }
  res.moves.sort((p, q) => q.x - p.x);
  res.unnamed = res.moves.filter((m) => !m.named && !(opts.skipTime && m.machine)).length + res.missing.filter((m) => !m.named).length + res.shape.filter((m) => !m.named).length;
  res.ok = res.unnamed === 0 && (opts.partial || res.skipped.length === 0);
  return res;
}

const fmt = (x) => (Number.isFinite(x) ? (Math.abs(x) >= 100 ? x.toFixed(1) : Math.abs(x) >= 1 ? x.toFixed(3) : x.toPrecision(3)) : String(x));

function text(res, base, opts) {
  opts = opts || {};
  const L = [];
  L.push('Drift check against the base (' + (base.note || base.rule) + ')');
  for (const src in res.counts) {
    const c = res.counts[src];
    L.push('  ' + src + ' ladder: before ' + c.before.pass + ' / ' + c.before.miss + ' / ' + c.before.nb + ', after ' + c.after.pass + ' / ' + c.after.miss + ' / ' + c.after.nb + ' (pass / miss / not built)');
  }
  for (const s of res.skipped) L.push('  NOT COMPARED: ' + s);
  L.push('');
  L.push(res.moves.length + ' value(s) moved past their noise band' + (res.moves.length ? ', largest first (x = the move over its band):' : '.'));
  for (const m of res.moves) {
    L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + (m.x.toFixed(1) + 'x').padStart(7) + '  ' + m.src + ' ' + m.row + ' ' + m.field + ': ' + fmt(m.base) + ' -> ' + fmt(m.after) +
      ' (' + (m.move >= 0 ? '+' : '') + fmt(m.move) + ', band ' + fmt(m.band) + ')' + (m.machine ? '  [the machine\'s time: compare on the same machine' + (opts.skipTime ? '; not counted (--skip-time)' : '') + ']' : ''));
  }
  if (res.missing.length) { L.push(''); L.push('Missing in the run (' + res.missing.length + '):'); for (const m of res.missing) L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + m.key); }
  if (res.shape.length) { L.push(''); L.push('Rows whose shape changed (' + res.shape.length + '):'); for (const m of res.shape) L.push('  ' + (m.named ? 'named   ' : 'UNNAMED ') + m.row + ': "' + m.before + '" -> "' + m.after + '"'); }
  if (res.flips.length) { L.push(''); L.push('Verdicts that changed (' + res.flips.length + '; each pass -> miss needs a line in the report):'); for (const f of res.flips) L.push('  ' + f.row + ': ' + f.before + ' -> ' + f.after + (f.named ? ' (named)' : '')); }
  if (res.fresh.length) { L.push(''); L.push('New in the run, not in the base (' + res.fresh.length + '; not checked): ' + res.fresh.slice(0, 20).join(', ') + (res.fresh.length > 20 ? ' ...' : '')); }
  L.push('');
  L.push(res.ok ? 'no unnamed drift' : res.unnamed ? res.unnamed + ' unnamed move(s): explain each in the report or report it as a miss' : 'incomplete: run every source the base holds (or pass --partial)');
  return L.join('\n');
}

module.exports = { fields, flatten, makeRun, makeBase, compare, text, band, BAND_X, FLOOR_REL, FLOOR_ABS };
