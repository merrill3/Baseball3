// R2.3j3d (d): what a uniform launch-angle shift is worth on a cache's own value surface. node shift.js CACHE [--d=3.5] [--json=FILE]
// Builds the cache's value a ball in play by exit speed (3 mph bins) and launch angle (2 degree bins, read with linear interpolation),
// wOBA a ball in play with lift.js's weights (1B .88, 2B 1.25, 3B 1.59, HR 2.03, the rest 0), then moves every ball's launch angle by
// +d and -d with its exit speed held, as Swing Path does in the engine, and reads the change: the whole, by the ball's ledger group, by
// exit-speed band and by contact depth fifth (MLB's balls-in-play edges). Runs a 600 PA = wOBA a ball / 1.2 x 0.68 balls a PA x 600.
// On MLB it asks whether MLB's own surface pays a hitter for a uniform lift; on the engine's, whether the engine's does. Measuring only.
'use strict';
const fs = require('fs');
const cache = require('../cache');
const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const dd = +arg('d', '3.5');
const D = 'intercept_ball_minus_batter_pos_y_inches';
const E = [-5, 23.51, 27.98, 31.92, 36.58, 71.59];
const fi = (x) => (x < E[1] ? 0 : x < E[2] ? 1 : x < E[3] ? 2 : x < E[4] ? 3 : 4);
const W = { single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const fin = Number.isFinite;
const grp = (ev, la) => (la >= 50 ? 'PU' : la >= 25 ? (ev >= 95 ? 'hardFB' : 'softFB') : la >= 10 ? 'LD' : ev >= 90 ? 'hardGB' : 'softGB');
const EVB = [0, 80, 90, 95, 100, 105, 999], evb = (ev) => EVB.findIndex((x, k) => ev >= x && ev < EVB[k + 1]);
const EV0 = 40, EVW = 3, NE = 30, LA0 = -90, LAW = 2, NL = 90;
(async () => {
  const sdir = arg('surface', dir); // --surface=CACHE: read the value from another cache's surface (splits a gap into surface and balls)
  const S = Array.from({ length: NE }, () => Array.from({ length: NL }, () => [0, 0]));
  const read = async (d, keep) => { const out = []; await cache.each(d, (r) => {
    if (!r.inplay || r.bunt || !fin(r.launch_angle) || !fin(r.launch_speed)) return;
    const ev = r.launch_speed, la = r.launch_angle, w = W[r.events] || 0;
    if (d === sdir) { const i = Math.max(0, Math.min(NE - 1, Math.floor((ev - EV0) / EVW))), j = Math.max(0, Math.min(NL - 1, Math.floor((la - LA0) / LAW))); S[i][j][0]++; S[i][j][1] += w; }
    if (keep) out.push([ev, la, fin(r[D]) ? r[D] : null, w]);
  }, { cols: ['inplay', 'bunt', 'launch_angle', 'launch_speed', 'events', D] }); return out; };
  if (sdir !== dir) await read(sdir, false);
  const balls = await read(dir, true);
  // value at (ev, la): the bin's mean, pooled with its LA neighbours until 40 balls; linear in LA between bin centres
  const cell = (i, j) => { let n = 0, s = 0; for (let k = 0; k <= 6 && n < 40; k++) for (const jj of k ? [j - k, j + k] : [j]) if (jj >= 0 && jj < NL) { n += S[i][jj][0]; s += S[i][jj][1]; } return n ? s / n : 0; };
  const C = S.map((row, i) => row.map((_, j) => cell(i, j)));
  const val = (ev, la) => { const i = Math.max(0, Math.min(NE - 1, Math.floor((ev - EV0) / EVW))); const x = (la - LA0) / LAW - 0.5; const j = Math.max(0, Math.min(NL - 2, Math.floor(x))), t = Math.max(0, Math.min(1, x - j)); return C[i][j] * (1 - t) + C[i][j + 1] * t; };
  const R = (woba) => woba / 1.2 * 0.68 * 600;
  const acc = () => ({ n: 0, up: 0, dn: 0 });
  const all = acc(), byG = {}, byE = {}, byF = [0, 1, 2, 3, 4].map(acc), deep = acc(), front = acc();
  for (const [ev, la, dep, w] of balls) {
    const v0 = val(ev, la), up = val(ev, la + dd) - v0, dn = val(ev, la - dd) - v0;
    const g = grp(ev, la), e = evb(ev);
    for (const a of [all, byG[g] = byG[g] || acc(), byE[e] = byE[e] || acc()].concat(dep !== null ? [byF[fi(dep)]] : [])) { a.n++; a.up += up; a.dn += dn; }
  }
  const N = all.n, row = (a) => ({ share: a.n / N, up: R(a.up / N), dn: R(a.dn / N), worthPerDeg: R((a.up - a.dn) / N) / (2 * dd) });
  const O = { cache: dir, surface: sdir, d: dd, n: N, all: row(all), group: {}, ev: {}, fifth: byF.map(row) };
  for (const g of ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU']) O.group[g] = row(byG[g] || acc());
  EVB.slice(0, -1).forEach((x, k) => { O.ev[x + (EVB[k + 1] > 200 ? '+' : '-' + EVB[k + 1])] = row(byE[k] || acc()); });
  const f = (x) => (x >= 0 ? '+' : '') + x.toFixed(2);
  console.log(dir + ': every ball in play moved +' + dd + ' / -' + dd + ' degrees, exit speed held, on ' + (sdir === dir ? 'this cache\'s own value surface' : sdir + '\'s value surface') + ' (' + N + ' balls)');
  console.log('  whole: +' + dd + ' ' + f(O.all.up) + ' runs a 600 PA, -' + dd + ' ' + f(O.all.dn) + '; per degree ' + f(O.all.worthPerDeg));
  console.log('  by the ball\'s group (share; +d / -d runs, the parts sum to the whole):');
  for (const g in O.group) console.log('    ' + g.padEnd(8) + (100 * O.group[g].share).toFixed(1).padStart(6) + ' %  ' + f(O.group[g].up).padStart(7) + ' / ' + f(O.group[g].dn));
  console.log('  by exit speed:');
  for (const k in O.ev) console.log('    ' + k.padEnd(8) + (100 * O.ev[k].share).toFixed(1).padStart(6) + ' %  ' + f(O.ev[k].up).padStart(7) + ' / ' + f(O.ev[k].dn));
  console.log('  by contact depth fifth (deep -> out front; balls with depth):');
  O.fifth.forEach((a, i) => console.log('    fifth ' + (i + 1) + (100 * a.share).toFixed(1).padStart(8) + ' %  ' + f(a.up).padStart(7) + ' / ' + f(a.dn)));
  const B = {}; for (const [ev, la] of balls) { const g = grp(ev, la); const b = B[g] = B[g] || [0, 0, 0, 0]; b[0]++; b[1] += ev; b[2] += la; if (ev >= 100) b[3]++; }
  O.balls = {}; for (const g in O.group) { const b = B[g] || [1, 0, 0, 0]; O.balls[g] = { ev: b[1] / b[0], la: b[2] / b[0], ev100: b[3] / b[0] }; }
  O.hard95 = balls.filter((b) => b[0] >= 95).length / N; O.hard100 = balls.filter((b) => b[0] >= 100).length / N;
  console.log('  the balls: 95+ mph ' + (100 * O.hard95).toFixed(1) + ' %, 100+ ' + (100 * O.hard100).toFixed(1) + ' %; by group mean EV / mean LA / 100+ share:');
  for (const g in O.balls) console.log('    ' + g.padEnd(8) + O.balls[g].ev.toFixed(1).padStart(7) + ' / ' + O.balls[g].la.toFixed(1).padStart(5) + ' / ' + (100 * O.balls[g].ev100).toFixed(1) + ' %');
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(O, null, 1));
})();
