// R2.3j3t part (c), step 2 of c-table.js's pre-set rule: which combinations of the alone-swept levers are predicted to bring triples to
// MLB's with doubles, bloops, runs and HR held. Measuring only; the prediction is then verified by running the combination (point.sh).
//   node tools/lib/audit/r23j3t/c-combine.js
//
// METHOD (written before any combination was looked at; the single levers' sweep numbers had been read):
//   Families (one grid value of each at most per combination): D the outfield depth (the pair of corner and CF depths, the nine grid
//   points of L1), W the wall bounce (wb*), R the roll on the track (ro*; rog6 is whole-ball and kept apart as family G),
//   S the send rule (one of db*, db3_*, turn*, judge*: they all act on the same decision, so only one of them per combination).
//   The prediction, per seed s, of a combination = the base's value on s + the sum over its levers of (the lever's alone value on s
//   minus the base's on s). Triples need 0.11-0.17 on every seed (the centre is 0.137), HELD parts inside c-table.js's bands on every seed
//   (bloops: pooled .639-.699 and no seed under .608; the pooled bloops are the mean of the seeds' by the same sum).
//   A combination is a candidate if its prediction passes everything. Candidates are ordered by: fewest levers; then fewest new
//   keys (existing keys cost 0: wallBack, turn, RUN.judge, rollDecel; a scratch key costs 1: ofDeepCorner + ofDeepCF costs 2 together,
//   rollDecelOF, dareBat, dareBat3), then the smaller total move (each lever's move as a share of its own swept range), then the
//   triples' distance from 0.137. The first few are printed; the first is the named set to verify.
//   Also printed: every single lever's alone line (its triples gain and its HELD shifts), so the sum can be read.
'use strict';
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'out', 'sweep');
const J = (n) => JSON.parse(fs.readFileSync(path.join(dir, n + '.json'), 'utf8'));
const vec = (n) => { const j = J(n), ss = ['s1', 's2', 's3'].map((k) => j.seasons[k]); const b = j.hitters.bloops;
  return { t: ss.map((s) => s.triples), d: ss.map((s) => s.doubles), r: ss.map((s) => s.runs), h: ss.map((s) => s.hr), b: [b.s1, b.s2, b.s3] }; };
const base = vec('base');
const files = fs.readdirSync(dir).filter((x) => x.endsWith('.json')).map((x) => x.slice(0, -5)).filter((n) => /^(of|wb|ro|db|turn|judge)/.test(n) && !/_456$/.test(n)); // the alone-sweep grid only (not verify*, info*, base456)
const FAM = (n) => (n.startsWith('of') ? 'D' : n.startsWith('wb') ? 'W' : n.startsWith('ro') && n !== 'rog6' ? 'R' : n === 'rog6' ? 'G' : 'S');
const NEWKEYS = (n) => (n.startsWith('of') ? 2 : n.startsWith('ro') && n !== 'rog6' ? 1 : n.startsWith('db') ? 1 : 0);
// the move as a share of the lever's own swept range, from the base value
const RANGE = (n) => {
  const num = (s) => parseFloat(s);
  if (n.startsWith('of')) { const [c, f] = n.slice(2).split('_').map(num); return ((15 - c) + (15 - f)) / 30; }
  if (n.startsWith('wb')) return Math.abs(num(n.slice(2)) - 0.2) / 0.4;
  if (n.startsWith('rog')) return Math.abs(num(n.slice(3)) - 9) / 6;
  if (n.startsWith('ro')) return Math.abs(num(n.slice(2)) - 9) / 6;
  if (n.startsWith('db3_')) return Math.abs(num(n.slice(4)) - 0.08) / 0.88;
  if (n.startsWith('db')) return Math.abs(num(n.slice(2)) - 0.08) / 0.88;
  if (n.startsWith('turn')) return Math.abs(num(n.slice(4)) - 0.12) / 0.12;
  if (n.startsWith('judge')) return Math.abs(num(n.slice(5)) - 0.14) / 0.46;
  return 1;
};
const P = Object.fromEntries(files.map((n) => [n, vec(n)]));
const del = (n, k) => P[n][k].map((v, i) => v - base[k][i]);
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
function predict(names) {
  const o = {};
  for (const k of ['t', 'd', 'r', 'h', 'b']) o[k] = base[k].map((v, i) => v + names.reduce((s, n) => s + del(n, k)[i], 0));
  return o;
}
const inb = (xs, lo, hi) => xs.every((x) => x >= lo && x <= hi);
function verdict(o) {
  const ok = { t: inb(o.t, 0.11, 0.17), d: inb(o.d, 1.54, 1.69), r: inb(o.r, 4.3, 4.6), h: inb(o.h, 1.07, 1.21), b: mean(o.b) >= 0.639 && mean(o.b) <= 0.699 && o.b.every((x) => x >= 0.608) };
  return Object.assign(ok, { all: Object.values(ok).every(Boolean) });
}
const f3 = (x) => x.toFixed(3);
console.log('Alone lines (the shift from the base, mean of seeds 1-3): triples, doubles, runs, HR, bloops (pooled)');
for (const n of files) {
  console.log('  ' + n.padEnd(11) + ['t', 'd', 'r', 'h', 'b'].map((k) => (mean(del(n, k)) >= 0 ? '+' : '') + f3(mean(del(n, k)))).join('  '));
}
const fam = { D: [], W: [], R: [], S: [], G: [] };
for (const n of files) fam[FAM(n)].push(n);
const combos = [];
const pick = (list) => [null].concat(list);
for (const d of pick(fam.D)) for (const w of pick(fam.W)) for (const r of pick(fam.R)) for (const s of pick(fam.S)) for (const g of pick(fam.G)) {
  const ns = [d, w, r, s, g].filter(Boolean);
  if (!ns.length || ns.length > 3) continue;
  const o = predict(ns), v = verdict(o);
  if (!v.all) continue;
  combos.push({ ns, keys: ns.reduce((a, n) => a + NEWKEYS(n), 0), move: ns.reduce((a, n) => a + RANGE(n), 0), t: mean(o.t), o });
}
combos.sort((a, b) => a.ns.length - b.ns.length || a.keys - b.keys || a.move - b.move || Math.abs(a.t - 0.137) - Math.abs(b.t - 0.137));
console.log('\nCandidates (predicted to pass every part on every seed; at most 3 levers): ' + combos.length);
for (const c of combos.slice(0, 12)) {
  console.log('  ' + c.ns.join(' + ').padEnd(34) + 'levers ' + c.ns.length + ', new keys ' + c.keys + ', move ' + c.move.toFixed(2) + '; predicted triples ' + c.o.t.map(f3).join('/') +
    ' doubles ' + c.o.d.map((x) => x.toFixed(2)).join('/') + ' runs ' + c.o.r.map((x) => x.toFixed(2)).join('/') + ' HR ' + c.o.h.map((x) => x.toFixed(2)).join('/') + ' bloops ' + f3(mean(c.o.b)));
}
if (!combos.length) {
  // the closest: the combination (up to 3 levers) with the most triples among those whose HELD parts are all inside their bands
  const best = [];
  for (const d of pick(fam.D)) for (const w of pick(fam.W)) for (const r of pick(fam.R)) for (const s of pick(fam.S)) for (const g of pick(fam.G)) {
    const ns = [d, w, r, s, g].filter(Boolean);
    if (!ns.length || ns.length > 3) continue;
    const o = predict(ns), v = verdict(o);
    if (v.d && v.r && v.h && v.b) best.push({ ns, t: mean(o.t), o });
  }
  best.sort((a, b) => b.t - a.t);
  console.log('\nNo combination is predicted to pass. The most triples with every HELD part inside its band (predicted):');
  for (const c of best.slice(0, 6)) console.log('  ' + c.ns.join(' + ').padEnd(34) + 'triples ' + c.o.t.map(f3).join('/') + ' (mean ' + f3(c.t) + ')');
}
