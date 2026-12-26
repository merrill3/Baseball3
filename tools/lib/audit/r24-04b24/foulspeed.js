// A glanced foul's launch speed, by launch: the game's own record, or the collision's (4b24's trial).   node foulspeed.js COPY CAP.bin
const [C, f] = process.argv.slice(2), v8 = require('v8'), fs = require('fs'), B3 = require(C + '/tools/lib/load').loadCore(), R = v8.deserialize(fs.readFileSync(f)), E = [-50, -20, 0, 10, 30, 50, 70, 91], Q = {}; let N = 0;
R.forEach((s, n) => {
  const g = { half: 0, strikes: s.k, balls: s.bl, airZ: 0, teams: [{ lineup: ['b'], spot: 0, inp: { b: s.b[1] } }, { pitcher: 'p', live: { p: { pitches: s.live.pitches, day: s.live.day, seen: { b: s.live.seen } } }, inp: { p: s.p, c: s.c }, byPos: { C: 'c' } }] };
  g.rng = B3.rng.create('s' + n); const o = B3.pitch.resolve(g, s.pitch, { swing: true, timing: s.tm }); if (o.r !== 'F' || o.la === undefined) return; N++; const k = E.findIndex((x) => o.la <= x); (Q[k] = Q[k] || []).push(o.ev);
});
for (const k in Q) { const a = Q[k].sort((x, y) => x - y); console.log('to ' + E[k], (100 * a.length / N).toFixed(1) + ' %', [.1, .25, .5, .75, .9].map((p) => a[Math.floor(p * a.length)]).join(' ')); }
