// The Savant prototypes' data (design only; reads the engine, changes nothing in js/core/).
// Usage: node docs/design/savant-proto/make-data.js [seed=7] [days=30]
// Plays the first `days` of a season with the game's own engine and writes proto-data.js: 40 pitchers (their player objects,
// for the Spin Lab's live pitch card) and, for each, an even sample of up to 100 of their real pitches (the location chart's
// dots: type, x and z in feet from the catcher's view, result, speed), plus every pitch's 5 x 5 count by type for the heat map.
// Every choice here is Claude's default (Dec 13, 2026).
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../../../tools/lib/load');

const seed = Number(process.argv[2] || 7), days = Number(process.argv[3] || 30), KEEP = 100;
const B3 = loadCore();
const L = B3.league.create(seed);
const S = B3.season.create(L, {});
const players = {}, team = {};
for (const t of L.teams) for (const k of ['starters', 'relievers']) for (const p of t.org[k]) { players[p.id] = p; team[p.id] = t; }

// Each pitcher's pitches, kept as a reservoir (every pitch has the same chance to be in the 100: Algorithm R, seeded).
const rng = B3.rng.create('proto:' + seed), seen = {}, keep = {};
const orig = B3.staff.afterGame;
B3.staff.afterGame = function (L0, S0, g, day) {
  for (const e of g.log) {
    if (e.e !== 'pitch' || !players[e.p]) continue;
    const id = e.p, n = seen[id] = (seen[id] || 0) + 1, row = [e.t, +e.x.toFixed(2), +e.z.toFixed(2), e.r, e.v];
    const k = keep[id] = keep[id] || [];
    if (k.length < KEEP) k.push(row);
    else { const j = Math.floor(rng.next() * n); if (j < KEEP) k[j] = row; }
  }
  return orig.call(this, L0, S0, g, day);
};
const t0 = Date.now();
for (let d = 0; d < days; d++) B3.season.playDay(L, S);

// 40 pitchers: the 28 with the most pitches among starters and 12 among relievers, both hands.
const ids = Object.keys(seen).filter((id) => seen[id] >= 50);
const by = (role) => ids.filter((id) => players[id].role === role).sort((a, b) => seen[b] - seen[a]);
const pick = by('SP').slice(0, 28).concat(ids.filter((id) => players[id].role !== 'SP').sort((a, b) => seen[b] - seen[a]).slice(0, 12));
const out = pick.map((id) => {
  const p = players[id], t = team[id], c = B3.pitchCard.of(p);
  return {
    player: p, team: t.city + ' ' + t.name, abbr: t.id, n: seen[id], loc: (S.loc && S.loc[id]) || null, sample: keep[id],
    card: { pitches: c.pitches.map((q) => ({ code: q.code, name: q.name, speed: q.speed, rpm: q.rpm, ride: q.ride, brk: q.brk, gyro: q.gyro, use: q.use })) }
  };
});
const file = path.join(__dirname, 'proto-data.js');
fs.writeFileSync(file, '// Made by make-data.js (seed ' + seed + ', ' + days + ' days). Do not edit.\nwindow.PROTO = ' + JSON.stringify({ seed: seed, days: days, zone: B3.data.ZONE, pitchers: out }) + ';\n');
console.log('pitchers', out.length, 'days', days, 'seconds', ((Date.now() - t0) / 1000).toFixed(1), 'bytes', fs.statSync(file).size);
