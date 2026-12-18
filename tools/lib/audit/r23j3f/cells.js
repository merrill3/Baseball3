'use strict';
// R2.3j3f (a): the low-power tercile's batted balls, MLB's against the engine's. node cells.js --mlb=CACHE --engine=NAME=CACHE
//   [--json=FILE]. Terciles as r23-ideas/lift.js cuts them (EV p90, within each cache). For the low and middle terciles:
//   1. the share of balls in play and the value a ball (lift.js's weights) by group (lib.js GROUPS), MLB / engine, and the
//      bloop window (60-80 mph, 15-35 deg) beside them;
//   2. "lifters against the rest": hitters above / below their tercile's median mean LA, each group's share a ball in play, the
//      difference (where a tercile's lifters put the ball);
//   3. the slope (lift.js's unit, runs a 600 PA per SD of the tercile's mean LA) split exactly into each group's part (the group's
//      wOBA points a PA, regressed on mean LA) and the rest (strikeouts, walks); each group's part split into its mix (the group's
//      league value x the hitter's share) and its value (the hitter's own balls against that league value);
//   4. the crossing: the slope with each ball valued at a cell's mean (exit speed 5 mph x launch angle 5 deg x direction) on its own
//      side's surface and on the other side's, so "where the balls go" and "what they're worth" are split (as j3d's shift.js did);
//   5. the shares of the low tercile's balls in play by exit speed x launch angle, MLB / engine / difference, by direction for air balls.
// Measuring only.
const fs = require('fs');
const L = require('./lib');
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };

const EVC = [60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110], LAC = [-30, -20, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70];
const binOf = (edges, x) => { let i = 0; while (i < edges.length && x >= edges[i]) i++; return i; };
const fine = (b) => binOf(EVC, b.ev) + ':' + binOf(LAC, b.la);
const fineDir = (b) => fine(b) + ':' + b.dir;
function surface(hs) { // cell -> mean value, with direction, then without
  const A = new Map(), B = new Map();
  const add = (M, k, w) => { const c = M.get(k) || M.set(k, { n: 0, w: 0 }).get(k); c.n++; c.w += w; };
  for (const h of hs) for (const b of h.balls) { add(A, fineDir(b), b.w); add(B, fine(b), b.w); }
  return (b) => { const a = A.get(fineDir(b)); if (a && a.n >= 20) return a.w / a.n; const c = B.get(fine(b)); return c && c.n ? c.w / c.n : b.w; };
}

function groupTable(hs) {
  const G = L.GROUPS.map(() => ({ n: 0, w: 0, hit: 0 })), bl = { n: 0, w: 0, hit: 0 }; let n = 0;
  for (const h of hs) for (const b of h.balls) {
    n++; const g = G[L.groupOf(b.ev, b.la)]; g.n++; g.w += b.w; g.hit += b.b > 0 ? 1 : 0;
    if (L.isBloop(b.ev, b.la)) { bl.n++; bl.w += b.w; bl.hit += b.b > 0 ? 1 : 0; }
  }
  return { n, groups: G.map((g) => ({ share: g.n / n, val: g.w / g.n, hit: g.hit / g.n })), bloop: { share: bl.n / n, val: bl.w / bl.n, hit: bl.hit / bl.n } };
}
function liftersVsRest(hs) {
  const med = hs.map((h) => h.la).sort((a, b) => a - b)[Math.floor(hs.length / 2)];
  const sh = (g) => { const c = L.GROUPS.map(() => 0); let n = 0; for (const h of g) for (const b of h.balls) { c[L.groupOf(b.ev, b.la)]++; n++; } return c.map((x) => x / n); };
  const hi = hs.filter((h) => h.la >= med), lo = hs.filter((h) => h.la < med);
  return { med, laHi: L.mean(hi, (h) => h.la), laLo: L.mean(lo, (h) => h.la), hi: sh(hi), lo: sh(lo), wHi: L.mean(hi, (h) => h.w), wLo: L.mean(lo, (h) => h.w) };
}
function decompose(hs, all) { // exact split of the slope; league values from the whole cache (all hitter-seasons)
  const V = L.GROUPS.map(() => ({ n: 0, w: 0 }));
  for (const h of all) for (const b of h.balls) { const v = V[L.groupOf(b.ev, b.la)]; v.n++; v.w += b.w; }
  const val = V.map((v) => v.w / v.n);
  const parts = L.GROUPS.map((g, i) => ({
    name: g[0],
    total: L.slopeRuns(hs, (h) => h.balls.reduce((a, b) => a + (L.groupOf(b.ev, b.la) === i ? b.w : 0), 0) / h.pa),
    mix: L.slopeRuns(hs, (h) => h.balls.reduce((a, b) => a + (L.groupOf(b.ev, b.la) === i ? val[i] : 0), 0) / h.pa)
  }));
  parts.forEach((p) => { p.value = p.total - p.mix; });
  const rest = L.slopeRuns(hs, (h) => h.rest / h.pa);
  const slope = L.slopeRuns(hs, (h) => h.w);
  return { slope, rest, parts, val };
}
function shareGrid(hs) {
  const EV = [0, 60, 70, 80, 90, 95, 100, 105, 200], LA = [-90, 0, 10, 15, 20, 25, 30, 35, 40, 50, 90];
  const M = EV.slice(1).map(() => LA.slice(1).map(() => [0, 0, 0])); let n = 0;
  for (const h of hs) for (const b of h.balls) {
    let i = 0; while (i < EV.length - 2 && b.ev >= EV[i + 1]) i++;
    let j = 0; while (j < LA.length - 2 && b.la >= LA[j + 1]) j++;
    M[i][j][b.dir]++; n++;
  }
  return { EV, LA, M: M.map((r) => r.map((c) => c.map((x) => x / n))) };
}

(async () => {
  const sides = [['MLB', arg('mlb')]].concat(process.argv.filter((s) => s.startsWith('--engine=')).map((s) => s.slice(9).split('=')));
  const D = {};
  for (const [name, dir] of sides) D[name] = await L.load(dir);
  const out = {}; const p1 = (x) => (100 * x).toFixed(1), f3 = (x) => x.toFixed(3), f2 = (x) => (x >= 0 ? '+' : '') + x.toFixed(2);
  const surf = {}; for (const k of Object.keys(D)) surf[k] = surface(D[k].hs);
  for (const t of [0, 1]) {
    const tn = ['low', 'middle'][t];
    console.log('\n==== ' + tn + ' power tercile ====');
    for (const k of Object.keys(D)) {
      const hs = D[k].hs.filter((h) => h.tercile === t);
      console.log(k + ': ' + hs.length + ' hitter-seasons (EV p90 cuts ' + D[k].cuts.map((x) => x.toFixed(1)).join(' / ') + '), mean LA ' + L.mean(hs, (h) => h.la).toFixed(2) +
        ', wOBA ' + f3(L.mean(hs, (h) => h.w)) + ', balls in play a PA ' + f3(L.mean(hs, (h) => h.balls.length / h.pa)));
    }
    const rows = {}; for (const k of Object.keys(D)) rows[k] = { gt: groupTable(D[k].hs.filter((h) => h.tercile === t)), lv: liftersVsRest(D[k].hs.filter((h) => h.tercile === t)),
      dc: decompose(D[k].hs.filter((h) => h.tercile === t), D[k].hs) };
    out[tn] = rows;
    const ks = Object.keys(D);
    console.log('\n1. Share of balls in play % / value a ball / hit rate %, ' + ks.join(' | '));
    L.GROUPS.forEach((g, i) => console.log('  ' + g[0].padEnd(24) + ks.map((k) => { const x = rows[k].gt.groups[i]; return p1(x.share).padStart(5) + ' ' + f3(x.val) + ' ' + p1(x.hit).padStart(5); }).join(' | ')));
    console.log('  ' + 'bloops (60-80, 15-35)'.padEnd(24) + ks.map((k) => { const x = rows[k].gt.bloop; return p1(x.share).padStart(5) + ' ' + f3(x.val) + ' ' + p1(x.hit).padStart(5); }).join(' | '));
    console.log('\n2. Lifters (mean LA at or above the tercile median) against the rest: share a ball in play %, lifters - rest (points)');
    for (const k of ks) { const v = rows[k].lv; console.log('  ' + k + ': median ' + v.med.toFixed(1) + ' (LA ' + v.laHi.toFixed(1) + ' / ' + v.laLo.toFixed(1) + '), wOBA ' + f3(v.wHi) + ' / ' + f3(v.wLo)); }
    L.GROUPS.forEach((g, i) => console.log('  ' + g[0].padEnd(24) + ks.map((k) => { const v = rows[k].lv; return p1(v.hi[i]).padStart(5) + '/' + p1(v.lo[i]).padStart(5) + ' ' + f2(100 * (v.hi[i] - v.lo[i])); }).join(' | ')));
    console.log('\n3. The slope split (runs a 600 PA per SD of mean LA): group total = mix + value');
    console.log('  ' + 'slope'.padEnd(24) + ks.map((k) => f2(rows[k].dc.slope).padStart(20)).join(' | '));
    L.GROUPS.forEach((g, i) => console.log('  ' + g[0].padEnd(24) + ks.map((k) => { const p = rows[k].dc.parts[i]; return (f2(p.total) + ' = ' + f2(p.mix) + ' ' + f2(p.value)).padStart(20); }).join(' | ')));
    console.log('  ' + 'K, BB, HBP (the rest)'.padEnd(24) + ks.map((k) => f2(rows[k].dc.rest).padStart(20)).join(' | '));
    console.log('\n4. The crossing: the slope with each ball at a cell mean (EV 5 mph x LA 5 deg x direction), balls of ROW on the surface of COLUMN');
    console.log('  ' + 'balls \\ surface'.padEnd(24) + ks.map((k) => k.padStart(9)).join(' ') + '   (own results)');
    for (const a of ks) {
      const hs = D[a].hs.filter((h) => h.tercile === t);
      const r = ks.map((b) => L.slopeRuns(hs, (h) => L.wobaWith(h, surf[b])));
      out[tn][a].cross = Object.fromEntries(ks.map((b, i) => [b, r[i]]));
      console.log('  ' + a.padEnd(24) + r.map((x) => f2(x).padStart(9)).join(' ') + '   ' + f2(L.slopeRuns(hs, (h) => h.w)));
    }
    if (t === 0) {
      console.log('\n5. Low tercile: share of balls in play % by exit speed x launch angle (all directions), MLB / each engine; then air balls 15-50 deg by direction');
      const grids = {}; for (const k of ks) grids[k] = shareGrid(D[k].hs.filter((h) => h.tercile === 0));
      const G0 = grids.MLB;
      console.log('  EV \\ LA from ' + G0.LA.slice(0, -1).join(', '));
      G0.M.forEach((row, i) => console.log('  ' + String(G0.EV[i]).padStart(4) + ' ' + row.map((c, j) => ks.map((k) => p1(grids[k].M[i][j].reduce((a, x) => a + x, 0))).join('/')).join(' | ')));
      console.log('  air balls 15-50 deg, pull / center / oppo % of balls in play, by exit speed band:');
      G0.M.forEach((row, i) => {
        const s = (k) => [0, 1, 2].map((d) => grids[k].M[i].slice(3, 9).reduce((a, c) => a + c[d], 0));
        console.log('  ' + String(G0.EV[i]).padStart(4) + ' ' + ks.map((k) => s(k).map(p1).join('/')).join(' | '));
      });
      out.grid = grids;
    }
  }
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(out));
})();
