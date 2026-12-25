// The air alone: MLB's own fly balls (2024 to 2026, Denver out) through our flight, with its draws of backspin and of the day's air. Distance, how far apart like balls land, homers; by exit speed and by side. (state.md 496q)
// node tools/lib/audit/r24arch/airtest.js [CACHE]
'use strict';
const { loadCore } = require('../../load'), F = require('../../../flightfit'); const B3 = loadCore(), P = B3.tune.BALL, dir = process.argv[2] || '/root/b3-audit/cache';
let s = 7; const u = () => { s = (s * 16807) % 2147483647; return s / 2147483647; }, z = () => Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u());
(async () => {
  const all = (await F.readBalls(dir, B3, {})).balls.filter((b) => b.la >= 25 && b.la < 50), day = {}, cell = {};
  for (const b of all) {
    const a = day[b.pk] || (day[b.pk] = 1 + P.airSd * z()), f = F.airFlight(b, P, a, Math.max(0, 1 + P.spinSd * z())); b.o = f.r; b.ohr = f.hr; b.mhr = b.res === 'home_run';
    b.side = b.pull > 15 ? 'pulled' : b.pull < -15 ? 'opposite' : 'center'; b.band = b.ev < 75 ? '70-75' : b.ev < 85 ? '75-85' : b.ev < 95 ? '85-95' : b.ev < 100 ? '95-100' : b.ev < 105 ? '100-105' : '105+';
    const k = Math.floor(b.ev / 1.5) + '|' + Math.floor(b.la / 2.5) + '|' + Math.floor((b.pull + 90) / 10); (cell[k] || (cell[k] = [])).push(b);
  }
  for (const k in cell) { const c = cell[k]; if (c.length < 8) continue; const m = c.reduce((t, b) => t + b.dist, 0) / c.length, o = c.reduce((t, b) => t + b.o, 0) / c.length, w = c.length / (c.length - 1); for (const b of c) { b.md = w * (b.dist - m) ** 2; b.od = w * (b.o - o) ** 2; } }
  const row = (n, L) => { const q = L.filter((b) => b.md !== undefined), av = (A, f) => A.reduce((t, b) => t + f(b), 0) / A.length; console.log(n.padEnd(20), String(L.length).padStart(6), ' distance', av(L, (b) => b.dist).toFixed(0), av(L, (b) => b.o).toFixed(0), ' like balls apart, ft', Math.sqrt(av(q, (b) => b.md)).toFixed(1), Math.sqrt(av(q, (b) => b.od)).toFixed(1), ' homers %', (100 * av(L, (b) => b.mhr)).toFixed(1), (100 * av(L, (b) => b.ohr)).toFixed(1)); };
  console.log('MLB first, ours second'); row('all', all);
  for (const e of ['70-75', '75-85', '85-95', '95-100', '100-105', '105+']) row(e, all.filter((b) => b.band === e));
  for (const e of ['85-95', '95-100', '100-105', '105+']) for (const d of ['pulled', 'center', 'opposite']) row(e + ' ' + d, all.filter((b) => b.band === e && b.side === d));
})();
