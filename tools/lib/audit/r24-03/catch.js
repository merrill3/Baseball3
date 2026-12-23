// What the bands still catch.   node catch.js RULE.json SEEDS M...   (two-stage draws from the rule's stored fitting seasons)
// 1. For each guard: how far a build must sit from the HEAD, each way, for a judge of M seasons to fail that line 85 % of the time.
// 2. A build with every guard moved half the way from the head to its band's edge, the wrong way (away from MLB where MLB is known, else the
//    way this build moved): the chance that every guard passes; the gates sit where this build has them.
'use strict';
const L = require('../rule/lib.js'), fs = require('fs'), path = require('path'), [f, sd, ...ms] = process.argv.slice(2), rule = JSON.parse(fs.readFileSync(f, "utf8")), S = L.seeds(sd), F = rule.seasons.fit, d = path.resolve(rule.seasons.dir);
const H = L.loadSeasons(d, F.head, S), B = L.loadSeasons(d, F.build, S), C = L.columns(rule, H, B), G = L.seasonLines(rule), card = JSON.parse(fs.readFileSync(path.join(__dirname, '../rule/mlb-card.json'))).seasons, T = 4000;
const V = Object.fromEntries(L.verdict(rule, H, B).map((v) => [v.id, v])), hm = (l) => L.mean(C[l.id].h), bm = (l) => L.mean(C[l.id].b);
const mlb = (l) => { if (l.band.mlb !== undefined) return Array.isArray(l.band.mlb) ? L.mean(l.band.mlb) : l.band.mlb; const m = /^types\/(\w\w)\/whiff$/.exec(l.read); return m ? L.mean(['2024', '2025', '2026'].map((y) => card[y][m[1]].whiff)) : null; };
for (const m of ms.map(Number)) {
  const W = L.draw(S.length, m, T, true, L.rng(7)), one = (l, s) => L.chance({ lines: [l] }, C, W, m, null, { [l.id]: hm(l) - bm(l) + s }).alone[l.id];
  console.log('\nA judge of ' + m + ' seasons. guard | head | band | caught 85 % of the time from the head: down, up');
  for (const l of G.filter((x) => x.kind === 'guard')) {
    const v = V[l.id], span = Math.max(v.hi - hm(l), hm(l) - v.lo), at = (k) => { let a = 0, b = 6 * span; if (one(l, k * b) > 15) return '-'; for (let i = 0; i < 14; i++) { const x = (a + b) / 2; if (one(l, k * x) > 15) a = x; else b = x; } return (k * b).toFixed(v.digits); };
    console.log(l.id.padEnd(16), hm(l).toFixed(v.digits).padStart(8), ('[' + v.lo.toFixed(v.digits) + ', ' + v.hi.toFixed(v.digits) + ']').padEnd(20), at(-1).padStart(8), ('+' + at(1)).padStart(8));
  }
  const shift = {}, say = []; for (const l of G.filter((x) => x.kind === 'guard')) { const M = mlb(l), h = hm(l), v = V[l.id], up = M !== null ? h >= M : bm(l) >= h, to = h + 0.5 * ((up ? v.hi : v.lo) - h); shift[l.id] = to - bm(l); say.push(l.id.slice(2) + ' ' + to.toFixed(v.digits)); }
  const r = L.chance(rule, C, W, m, null, shift), un = L.chance(rule, C, W, m, null, Object.fromEntries(G.filter((x) => x.kind === 'guard' && !/^g use/.test(x.id)).map((l) => [l.id, hm(l) - bm(l)])));
  console.log('every guard half its band the wrong way: every line passes ' + r.all.toFixed(1) + ' % (' + say.join(', ') + '); a build exactly at the head (use where the build has it): ' + un.all.toFixed(1) + ' %');
}
