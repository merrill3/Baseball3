// How many pitchers throw only four-seamers, sinkers and cutters (at 3 % or more of the computer's mix), leagues 101-130, no games.
// node fastonly.js COPY [FACTOR...]   GEN.arsenal.fastOnly tried at each factor (none: as built). MLB 2024-26: 0.4 % of relievers, no starters.
'use strict';
const path = require('path'), [d, ...f] = process.argv.slice(2), B3 = require(path.resolve(d, 'tools/lib/load.js')).loadCore();
for (const x of f.length ? f.map(Number) : [null]) { if (x !== null) B3.players.GEN.arsenal.fastOnly = x; const c = { SP: [0, 0, 0], RP: [0, 0, 0] }, F = (t) => t === 'FF' || t === 'SI' || t === 'FC';
  for (let s = 101; s <= 130; s++) { B3.SALT = s + '-'; for (const t of B3.league.create(s).teams) for (const p of [...t.org.starters, ...t.org.relievers, ...t.org.reserves]) if (p.pitches) { const w = B3.overall.weights(p), r = c[p.role === 'SP' ? 'SP' : 'RP']; r[0]++; if (p.pitches.every(F)) r[1]++; if (p.pitches.every((t) => F(t) || w[t] < 0.03)) r[2]++; } }
  console.log('fastOnly', x === null ? B3.players.GEN.arsenal.fastOnly : x, Object.keys(c).map((k) => k + ' n ' + c[k][0] + ' owns only fastballs ' + (100 * c[k][1] / c[k][0]).toFixed(2) + ' %, throws only fastballs at 3 % ' + (100 * c[k][2] / c[k][0]).toFixed(2) + ' %').join(' | ')); }
