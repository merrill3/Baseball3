// 7b2p2 (555): every hidden draw hung on an id, over many new leagues, with the lever on and off: is it still a z (mean 0, spread 1), does it change from league to league, and does it lean on another draw of the same player?   node draws55.js [LEAGUES=60]
'use strict';
const { loadCore } = require('../../load.js'), B3 = loadCore(), R = B3.ratings, N = +process.argv[2] || 60, T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const LV = require('./arms/d1.json'); for (const k in LV) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[z] = LV[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const FNV = (s) => { let h = 0x811c9dc5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h; };
function traits(p) { // name -> z, those the player uses
  const o = {}, h = R.hooks(p);
  if (p.pitches) {
    const M = B3.tune; o['rubber spot'] = (h.pit.relX - M.releaseOf(p.ratings.extension, p.tendencies.armSlot, 0).relX) / (M.releaseOf(50, 50, 1).relX - M.releaseOf(50, 50, 0).relX);
    for (const t of p.pitches) { const z = h.pit.resid[t]; for (const [k, n] of [['v', 'rise'], ['h', 'side break'], ['s', 'rpm'], ['spd', 'speed'], ['e', 'spin efficiency'], ['u', 'liking']]) o[n + ' ' + t] = z[k]; }
    const w = h.pit.own; o['aim, all, side'] = w.all[0]; o['aim, all, height'] = w.all[1]; o['aim, same side batter'] = w.bat[0][0]; o['aim, other side batter'] = w.bat[1][0]; o['miss, long'] = w.miss[0]; o['miss, wide'] = w.miss[1];
    for (const t of p.pitches) { const q = w.type[t]; o['aim by pitch ' + t] = q.place[0]; o['aim by pitch, height ' + t] = q.place[1]; o['aim by pitch and batter ' + t] = q.side[0][0]; o['aim by count ' + t] = q.count[0][0]; o['aim ahead ' + t] = q.ahead[0]; o['miss by pitch ' + t] = q.miss[0]; }
  } else {
    const z = R.timingOf(p); o['timing, early or late'] = z.l; o['timing, steady'] = z.c; o['swing varies'] = h.bat.steady; o['lofts'] = h.bat.loft; o['high or low ball'] = h.bat.highLow; if (p.pos === 'C') o['Game Calling'] = R.idZ(p, 'gameCalling');
    o['rest habit'] = ((FNV(String(R.drawId(p))) % 1000) / 999 - 0.5) * Math.sqrt(12);
  }
  return o;
}
const st = (x) => { const m = x.reduce((a, b) => a + b, 0) / x.length; return [m, Math.sqrt(x.reduce((a, b) => a + (b - m) ** 2, 0) / x.length)]; };
for (const on of [false, true]) {
  B3.tune.RATE.deal = on; const by = {}, first = [], pair = {};
  for (let s = 1; s <= N; s++) {
    const L = B3.league.create('draws ' + s, { schedule: false }), me = {};
    for (const t of L.teams) for (const k of ['regulars', 'bench', 'starters', 'relievers', 'reserves']) for (const p of t.org[k]) {
      const o = traits(p), ks = Object.keys(o); for (const n of ks) { (me[n] = me[n] || {})[p.id] = o[n]; }
      for (let i = 0; i < ks.length; i++) for (let j = i + 1; j < ks.length; j++) { const q = pair[ks[i] + ' ~ ' + ks[j]] || (pair[ks[i] + ' ~ ' + ks[j]] = [0, 0, {}]); if (!on && q[2][p.id]) continue; if (!on) q[2][p.id] = 1; q[0]++; q[1] += o[ks[i]] * o[ks[j]]; }
    }
    for (const n in me) { const v = Object.values(me[n]), r = st(v); (by[n] = by[n] || []).push([r[0], r[1], v.length, me[n]]); } }
  const g = {}; // by trait, the kinds of pitch together
  for (const n in by) { const m = n.replace(/ (FF|SI|FC|SL|ST|CU|CH|FS)$/, ''), a = by[n]; let k = 0, r = 0; for (let i = 1; i < a.length; i++) for (const id in a[i][3]) if (id in a[0][3]) { r += a[i][3][id] * a[0][3][id]; k++; }
    const all = a.reduce((q, x) => q + x[2], 0), mean = a.reduce((q, x) => q + x[0] * x[2], 0) / all, sd = Math.sqrt(a.reduce((q, x) => q + (x[1] ** 2 + x[0] ** 2) * x[2], 0) / all - mean * mean), z2 = a.reduce((q, x) => q + x[0] ** 2 * x[2], 0) / a.length; (g[m] = g[m] || []).push({ mean, sd, z2, r: r / k, w: all }); }
  console.log('\n' + (on ? 'LEVER ON' : 'LEVER OFF') + ', ' + N + ' new leagues | mean | spread | leagues\' own means against luck (1 = luck) | the same id in another league, r');
  for (const m in g) { const W = g[m].reduce((a, x) => a + x.w, 0), f = (k) => g[m].reduce((a, x) => a + x[k] * x.w, 0) / W; console.log('  ' + m.padEnd(26), f('mean').toFixed(3).padStart(7), f('sd').toFixed(3), Math.sqrt(f('z2')).toFixed(2), f('r').toFixed(3).padStart(7)); }
  const E = Object.entries(pair).filter(([, q]) => q[0] >= 300).map(([n, q]) => [n, q[1] / q[0] * Math.sqrt(q[0]), q[1] / q[0], q[0]]).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1]));
  console.log('  two draws of one player: ' + E.length + ' pairs, spread of r in errors ' + st(E.map((e) => e[1]))[1].toFixed(2) + ' (1 = none lean); the farthest: ' + E.slice(0, 4).map((e) => e[0] + ' r ' + e[2].toFixed(3) + ' (' + e[1].toFixed(1) + ' errors, n ' + e[3] + ')').join('; '));
}
