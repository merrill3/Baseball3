// R2.3j3d (b): the swing's plane against contact depth, launch angle and pop-ups, on either cache (MLB v2 or the engine's).
// node attack.js CACHE [--edges=MLB's balls-in-play fifths] [--json=FILE]
// Hitter-seasons with 150+ balls in play (no bunts) and an attack angle: each one's mean attack angle (MLB: its swings' attack_angle;
// the engine: its plane, SWING.attack + pathLA x Swing Path, one per hitter, batladder's column), split into terciles. Then, by tercile
// and by tercile x contact depth fifth (intercept_ball_minus_batter_pos_y_inches; the engine's mapped depth):
//   share of the tercile's balls in play in the fifth, mean LA, mean EV, the run ledger's six groups' shares, wOBA a ball in play
//   (lift.js's weights: 1B .88, 2B 1.25, 3B 1.59, HR 2.03, the rest 0);
// and the gap high - low tercile in each fifth, as degrees of LA per degree of attack angle (the engine adds pathLA x path to every
// contact, so its ratio is near 1 at every depth if nothing else moves). MLB also: a swing's own attack angle by depth fifth (the plane
// rises out front). Measuring only.
'use strict';
const fs = require('fs');
const cache = require('../cache');

const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const D = 'intercept_ball_minus_batter_pos_y_inches';
const E = arg('edges', '-5,23.51,27.98,31.92,36.58,71.59').split(',').map(Number);
const fi = (d) => (d < E[1] ? 0 : d < E[2] ? 1 : d < E[3] ? 2 : d < E[4] ? 3 : 4);
const fin = Number.isFinite;
const G = ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU'];
const grp = (ev, la) => (la < 10 ? (ev < 90 ? 0 : 1) : la < 25 ? 2 : la < 50 ? (ev < 95 ? 3 : 4) : 5);
const W = { single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };

(async () => {
  const H = new Map(), bip = [];
  const swAA = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]; // a swing's own attack angle by its contact's depth fifth (balls in play)
  await cache.each(dir, (r) => {
    const k = r.batter + '|' + String(r.game_date).slice(0, 4);
    let h = H.get(k); if (!h) H.set(k, h = { aa: 0, naa: 0, n: 0 });
    if (fin(r.attack_angle)) { h.aa += r.attack_angle; h.naa++; }
    if (!r.inplay || r.bunt || !fin(r.launch_angle) || !fin(r.launch_speed)) return;
    h.n++;
    const d = fin(r[D]) ? r[D] : null;
    if (d !== null && fin(r.attack_angle)) { swAA[fi(d)][0] += r.attack_angle; swAA[fi(d)][1]++; }
    bip.push({ k, ev: r.launch_speed, la: r.launch_angle, d, w: W[r.events] || 0 });
  }, { cols: ['batter', 'game_date', 'inplay', 'bunt', 'launch_angle', 'launch_speed', 'attack_angle', 'events', D] });
  const hs = [...H.entries()].filter(([, h]) => h.n >= 150 && h.naa > 0).map(([k, h]) => ({ k, aa: h.aa / h.naa }));
  const q = hs.map((h) => h.aa).sort((a, b) => a - b), t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  const terc = new Map(hs.map((h) => [h.k, h.aa < t1 ? 0 : h.aa < t2 ? 1 : 2]));
  const aaT = [0, 1, 2].map((t) => { const a = hs.filter((h) => terc.get(h.k) === t); return a.reduce((s, h) => s + h.aa, 0) / a.length; });
  const cell = () => ({ n: 0, la: 0, ev: 0, w: 0, d: 0, nd: 0, g: G.map(() => 0) });
  const C = [0, 1, 2].map(() => ({ all: cell(), f: [0, 1, 2, 3, 4].map(cell), nd: 0 }));
  for (const b of bip) {
    const t = terc.get(b.k); if (t === undefined) continue;
    const add = (c) => { c.n++; c.la += b.la; c.ev += b.ev; c.w += b.w; c.g[grp(b.ev, b.la)]++; if (b.d !== null) { c.d += b.d; c.nd++; } };
    add(C[t].all); if (b.d !== null) { add(C[t].f[fi(b.d)]); C[t].nd++; }
  }
  const fmt = (c, of) => ({ of: of ? c.n / of : 1, n: c.n, la: c.la / c.n, ev: c.ev / c.n, woba: c.w / c.n, depth: c.nd ? c.d / c.nd : null, g: Object.fromEntries(G.map((k, i) => [k, c.g[i] / c.n])) });
  const O = { hitters: hs.length, cut: [t1, t2], aa: aaT, terc: C.map((c) => ({ all: fmt(c.all), f: c.f.map((x) => fmt(x, c.nd)) })),
    swingAA: swAA.map(([s, n]) => (n ? s / n : null)), edges: E };
  O.gap = [0, 1, 2, 3, 4].map((i) => { const lo = O.terc[0].f[i], hi = O.terc[2].f[i]; return { dLA: hi.la - lo.la, perAA: (hi.la - lo.la) / (aaT[2] - aaT[0]), dPU: hi.g.PU - lo.g.PU, dShare: hi.of - lo.of, dWoba: hi.woba - lo.woba }; });
  const p = (x) => (100 * x).toFixed(1);
  console.log(dir + ': ' + hs.length + ' hitter-seasons (150+ balls in play); attack-angle terciles cut at ' + t1.toFixed(2) + ' / ' + t2.toFixed(2) + ', means ' + aaT.map((x) => x.toFixed(2)).join(' / '));
  if (O.swingAA.some((x) => x !== null)) console.log('  a swing\'s own attack angle by depth fifth (deep -> out front): ' + O.swingAA.map((x) => (x === null ? '-' : x.toFixed(2))).join(' / '));
  for (let t = 0; t < 3; t++) {
    const a = O.terc[t].all;
    console.log('  tercile ' + (t + 1) + ' (AA ' + aaT[t].toFixed(2) + '): LA ' + a.la.toFixed(2) + ', mean depth ' + (a.depth === null ? '-' : a.depth.toFixed(2)) + ' in, EV ' + a.ev.toFixed(1) + ', wOBA/bip ' + a.woba.toFixed(3) + ', ' + G.map((k) => k + ' ' + p(a.g[k])).join(' '));
    O.terc[t].f.forEach((c, i) => console.log('     fifth ' + (i + 1) + ': ' + p(c.of).padStart(5) + ' % of its bip, LA ' + c.la.toFixed(2).padStart(6) + ', EV ' + c.ev.toFixed(1) + ', wOBA ' + c.woba.toFixed(3) + ', ' + G.map((k) => k + ' ' + p(c.g[k]).padStart(4)).join(' ')));
  }
  console.log('  high - low tercile by fifth: dLA (per degree of AA), d pop-up pts, d share pts, d wOBA/bip');
  O.gap.forEach((g, i) => console.log('     fifth ' + (i + 1) + ': ' + g.dLA.toFixed(2).padStart(6) + ' (' + g.perAA.toFixed(2) + ')  ' + p(g.dPU).padStart(5) + '  ' + p(g.dShare).padStart(5) + '  ' + g.dWoba.toFixed(3)));
  const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(O, null, 1) + '\n');
})();
