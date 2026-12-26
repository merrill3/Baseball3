// Keeps every Kth swing of a season on the copy, with all a swing's outcome needs, to replay under other numbers.   node capture.js COPY SEED K OUT.bin
'use strict'; const [C, seed, K, out] = process.argv.slice(2), v8 = require('v8'), fs = require('fs'), B3 = require(C + '/tools/lib/load').loadCore();
const R = [], r0 = B3.pitch.resolve, X = new Map(); let n = 0, G = 0; const c0 = B3.game.create; B3.game.create = function () { G++; return c0.apply(this, arguments); };
const lvl = (p) => { let o = X.get(p); if (!o || o.G !== G) { const f = (d) => { const q = JSON.parse(JSON.stringify(p)); q.ratings.contact = Math.max(1, Math.min(100, q.ratings.contact + d)); return B3.ratings.inputs(q); }; o = { G, up: f(10), dn: f(-10) }; X.set(p, o); } return o; };
B3.pitch.resolve = function (g, pitch, sw) {
  if (sw.swing && n++ % K === 0) {
    const t = g.teams[g.half], f = g.teams[1 - g.half], id = t.lineup[t.spot], l = f.live[f.pitcher], P = t.players[id], v = lvl(P);
    R.push({ id: seed + id, b: [v.dn, t.inp[id], v.up], p: f.inp[f.pitcher], c: f.inp[f.byPos.C], live: { pitches: l.pitches, day: l.day, seen: l.seen && l.seen[id] || 0 }, k: g.strikes, bl: g.balls, air: g.airZ || 0, tm: sw.timing, pitch: Object.assign({}, pitch), park: g.park || null });
  }
  return r0.apply(this, arguments);
};
const L = B3.league.create(seed), S = B3.season.create(L, { user: null }); B3.season.sim(L, S);
fs.writeFileSync(out, v8.serialize(JSON.parse(JSON.stringify(R.slice(0, 1))) && R)); console.log(seed, n, R.length);
