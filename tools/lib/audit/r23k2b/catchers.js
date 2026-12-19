'use strict';
// R2.3k2b (state.md 330): the catchers' overall with Game Calling priced (js/ as it stands) against the same players with Game
// Calling at 50 (what the head prices: Game Calling at 0), on league seed S's catchers. Usage: node catchers.js [--seed=1] [--json=F]
const fs = require('fs');
const { loadCore } = require('../../load');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const B3 = loadCore(), L = B3.league.create(arg('seed', '1')), rows = [];
for (const t of L.teams) for (const k of Object.keys(t.org)) for (const p of t.org[k]) if (p.pos === 'C') {
  const now = B3.overall.of(p), gc = p.ratings.gameCalling, q = JSON.parse(JSON.stringify(p)); q.ratings.gameCalling = 50;
  rows.push({ team: t.id, slot: k, gc, now, at50: B3.overall.of(q), d: now - B3.overall.of(q) });
}
const ds = rows.map((r) => r.d), hist = {}; for (const d of ds) hist[d] = (hist[d] || 0) + 1;
const res = { catchers: rows.length, changed: ds.filter((d) => d !== 0).length, min: Math.min(...ds), max: Math.max(...ds), hist, gcRange: [Math.min(...rows.map((r) => r.gc)), Math.max(...rows.map((r) => r.gc))], extremes: rows.sort((a, b) => a.d - b.d).filter((r, i, a) => i < 3 || i >= a.length - 3) };
console.log(JSON.stringify(res));
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
