'use strict';
// R2.3j3d (state.md 270 ruling 1; phase2-r23.md 6.3): where a lifter loses runs at a point. Paired replays as tools/swingpath.js /
// r23j1/liftworth.js (tools/lib/value.js: the same plate appearances, the same random numbers): every hitter's Swing Path at 0, +1 SD
// (Lift) and -1 SD (Ground-ball). Run under B3_TWEAK (r23j3d/tweak.js or r23j3c/tweak.js) to set the point.
// The worth is (runs at +1 - runs at -1) / (their mean-LA gap) x 4.7 deg, per 600 PA (state.md 219 / 230's unit). It is split three ways:
//   1. by the plate appearance's own end, on each side (d4's split): K, BB/HBP, balls in play by the run ledger's six groups
//      (tools/runledger.js: grounders < 10 deg soft < 90 mph / hard; liners 10-25; fly balls 25-50 soft < 95 / 95+; pop-ups 50+),
//      by exit-speed band and by mapped-depth fifth (MLB's balls-in-play fifths, j3c's edges);
//   2. paired, by the 0 side's ball (its group, EV band and depth fifth): each PA's (+1 - -1) run change summed where the 0 side's
//      ball fell, scaled to the worth, so the parts add up to the worth exactly; the timing draw (so the depth) is the same on the
//      three sides when each makes contact, so this says where in the swing Lift's degrees cost or pay;
//   3. transitions: the 0 side's group -> the +1 side's group, count and runs per 600 PA (the largest), and the mean LA, EV and
//      depth change of balls in play on both sides by the 0 side's depth fifth.
// Reads only. node split.js [--games=2000] [--seed=1] [--json=FILE]
const fs = require('fs');
const { loadCore } = require('../../load');
const V = require('../../value');

const args = process.argv.slice(2);
const arg = (k, d) => { const a = args.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1');
const B3 = loadCore();

const GR = ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU'];
const grp = (ev, la) => (la < 10 ? (ev < 90 ? 0 : 1) : la < 25 ? 2 : la < 50 ? (ev < 95 ? 3 : 4) : 5);
const EVB = [0, 70, 80, 90, 95, 100, 105, 999];
const evb = (ev) => { let i = 0; while (i + 2 < EVB.length && ev >= EVB[i + 1]) i++; return i; };
const DE = (arg('edges', '-5,23.51,27.98,31.92,36.58,71.59')).split(',').map(Number); // MLB's balls-in-play fifths (j3c), deep -> out front
const dfi = (d) => (d === null || d === undefined ? -1 : d < DE[1] ? 0 : d < DE[2] ? 1 : d < DE[3] ? 2 : d < DE[4] ? 3 : 4);

// the PA's last ball in play, from the swing itself (its depth and exit speed as resolve made them)
let last = null;
const res = B3.pitch.resolve;
B3.pitch.resolve = function () { const o = res.apply(this, arguments); if (o.r === 'X' && o.contact) last = o.contact; return o; };

const at = (p) => (pl, kind) => { if (kind === 'hitter') pl.sim = { bat: { swingPath: p, aggressiveness: 0 } }; };
const t0 = Date.now();
const s = V.sample(B3, games, 'swingpath:' + seed, at(0));
function run(p) {
  const N = s.snaps.length, cat = new Int8Array(N).fill(-1), v = new Float64Array(N), ev = new Float32Array(N).fill(NaN), la = new Float32Array(N).fill(NaN), dep = new Float32Array(N).fill(NaN);
  const m = V.measure(B3, s, at(p), { onPA: (n, pa, x, val) => {
    v[n] = val;
    let c = 8; // other (no PA end, or an end with no ball: a steal's out, an interference)
    if (pa && pa.res === 'K') c = 6; else if (pa && (pa.res === 'BB' || pa.res === 'HBP' || pa.res === 'IBB')) c = 7;
    else if (pa && pa.bb && last && x) { c = grp(last.ev, last.la); ev[n] = last.ev; la[n] = last.la; dep[n] = last.depth === undefined ? NaN : last.depth; }
    cat[n] = c; last = null;
  } });
  return { m, cat, v, ev, la, dep, mla: m.counts.la / m.counts.laN };
}
const B = run(0), U = run(1), D = run(-1);
const N = B.m.n, r2 = (x) => Math.round(x * 100) / 100;
const CN = GR.concat(['K', 'BB/HBP', 'other']);
const per = 600 / N, scale = 4.7 / (U.mla - D.mla);
const worth = (U.m.value - D.m.value) * 600 * scale, liftSide = (U.m.value - B.m.value) * 600 * 4.7 / (U.mla - B.mla);
const out = { games, seed, n: N, tweak: process.env.B3_J3D || process.env.B3_J3C || '', baseLA: B.mla, dLAup: U.mla - B.mla, dLAdn: D.mla - B.mla, worth, liftSide,
  up: (U.m.value - B.m.value) * 600, dn: (D.m.value - B.m.value) * 600, own: {}, paired: {}, trans: [], shift: [] };

// 1. by each side's own end
const keyOwn = (S, n) => { const c = S.cat[n]; if (c >= 6) return [CN[c], null, null]; return [CN[c], 'ev ' + EVB[evb(S.ev[n])] + '+', 'depth ' + (dfi(S.dep[n]) + 1)]; };
for (const [nm, S] of [['base', B], ['up', U], ['dn', D]]) {
  for (let n = 0; n < N; n++) {
    for (const k of keyOwn(S, n)) { if (!k) continue; const o = out.own[k] || (out.own[k] = { base: [0, 0], up: [0, 0], dn: [0, 0] }); o[nm][0]++; o[nm][1] += S.v[n]; }
  }
}
// 2. paired, by the 0 side's ball
const keyB = (n) => { const c = B.cat[n]; if (c >= 6) return ['base ' + CN[c]]; return ['base ' + CN[c], 'base ev ' + EVB[evb(B.ev[n])] + '+', 'base depth ' + (dfi(B.dep[n]) + 1), 'base depth ' + (dfi(B.dep[n]) + 1) + ' ' + CN[c]]; };
for (let n = 0; n < N; n++) {
  for (const k of keyB(n)) {
    const o = out.paired[k] || (out.paired[k] = { n: 0, worth: 0, upRuns: 0, dnRuns: 0 });
    o.n += per; o.worth += (U.v[n] - D.v[n]) * per * scale; o.upRuns += (U.v[n] - B.v[n]) * per; o.dnRuns += (D.v[n] - B.v[n]) * per;
  }
}
// 3. transitions (0 -> +1) and the paired shift by the 0 side's depth fifth
const T = {};
for (let n = 0; n < N; n++) {
  if (B.cat[n] === U.cat[n]) continue;
  const k = CN[B.cat[n]] + ' -> ' + CN[U.cat[n]]; const o = T[k] || (T[k] = { n: 0, runs: 0 }); o.n += per; o.runs += (U.v[n] - B.v[n]) * per;
}
out.trans = Object.entries(T).map(([k, o]) => Object.assign({ k }, o)).sort((a, b) => Math.abs(b.runs) - Math.abs(a.runs));
for (let f = -1; f < 5; f++) {
  const a = { n: 0, dla: 0, dev: 0, ddep: 0, nd: 0, upPU: 0, basePU: 0, dnPU: 0, nPU: 0, dlaDn: 0, nDn: 0 };
  for (let n = 0; n < N; n++) {
    if (B.cat[n] > 5 || dfi(B.dep[n]) !== f) continue;
    if (U.cat[n] <= 5) { a.n++; a.dla += U.la[n] - B.la[n]; a.dev += U.ev[n] - B.ev[n]; if (Number.isFinite(U.dep[n] - B.dep[n])) { a.ddep += U.dep[n] - B.dep[n]; a.nd++; } }
    if (D.cat[n] <= 5) { a.nDn++; a.dlaDn += D.la[n] - B.la[n]; }
  }
  if (!a.n) continue;
  out.shift.push({ fifth: f + 1, pairs: a.n, dLAup: a.dla / a.n, dEVup: a.dev / a.n, dDepthUp: a.nd ? a.ddep / a.nd : null, dLAdn: a.dlaDn / Math.max(1, a.nDn) });
}

const f2 = (x, w) => (x >= 0 ? '+' : '') + x.toFixed(2);
console.log((out.tweak || 'today\'s settings') + '; seed ' + seed + ', ' + games + ' games, ' + N + ' PA; base mean LA ' + r2(B.mla));
console.log('  Lift +1 SD ' + f2(out.up) + ' runs/600 PA (dLA ' + f2(out.dLAup) + '); Ground-ball -1 SD ' + f2(out.dn) + ' (dLA ' + f2(out.dLAdn) + '); worth ' + f2(worth) + ' per 4.7 deg; Lift side ' + f2(liftSide));
console.log('  1. by each side\'s own end: per 600 PA, count and runs; change Lift (+1 - 0) | Ground-ball (-1 - 0)');
for (const k of Object.keys(out.own).sort()) {
  const o = out.own[k];
  console.log('    ' + k.padEnd(14) + (o.base[0] * per).toFixed(2).padStart(8) + (o.base[1] * per).toFixed(2).padStart(8) + ' | ' + f2((o.up[0] - o.base[0]) * per).padStart(7) + f2((o.up[1] - o.base[1]) * per).padStart(7) + ' | ' + f2((o.dn[0] - o.base[0]) * per).padStart(7) + f2((o.dn[1] - o.base[1]) * per).padStart(7));
}
console.log('  2. paired, by the 0 side\'s ball: PA per 600, part of the worth, Lift side runs, Ground-ball side runs');
for (const k of Object.keys(out.paired).sort()) { const o = out.paired[k]; console.log('    ' + k.padEnd(26) + o.n.toFixed(2).padStart(8) + f2(o.worth).padStart(8) + f2(o.upRuns).padStart(8) + f2(o.dnRuns).padStart(8)); }
console.log('  3. transitions 0 -> +1 (largest by runs): per 600 PA');
for (const o of out.trans.slice(0, 16)) console.log('    ' + o.k.padEnd(22) + o.n.toFixed(2).padStart(8) + f2(o.runs).padStart(8));
console.log('  paired shift by the 0 side\'s depth fifth: pairs, dLA (+1), dEV (+1), dDepth (+1), dLA (-1)');
for (const o of out.shift) console.log('    fifth ' + o.fifth + String(o.pairs).padStart(8) + f2(o.dLAup).padStart(8) + f2(o.dEVup).padStart(8) + (o.dDepthUp === null ? '      -' : f2(o.dDepthUp).padStart(8)) + f2(o.dLAdn).padStart(8));
console.log('  ' + Math.round((Date.now() - t0) / 1000) + ' s');
const j = arg('json'); if (j) fs.writeFileSync(j, JSON.stringify(out, null, 1));
