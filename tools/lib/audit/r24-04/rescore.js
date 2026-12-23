// Seasons stored before a read was settled, read again from their dumps (seasons.sh's DUMP): only choice.Os, Es, the side shares and put.last
// (the best pitch by the OTHER arm's whiffs, another season of the same league: "last season") change.
//   node rescore.js DUMP DIR ARM OTHER_ARM SEEDS COPY      (COPY: a copy of the engine, for each pitcher's hand)
'use strict';
const fs = require('fs'), path = require('path'), [D, dir, arm, other, sd, copy] = process.argv.slice(2), L = require('../rule/lib.js'), Ch = require('../rule/choice.js');
// A pitcher signed during the season isn't in the new league: read as a right-hander, and counted at the end of the line.
for (const s of L.seeds(sd)) {
  const B3 = require(path.resolve(copy, 'tools/lib/load.js')).loadCore(), hand = {}; for (const t of B3.league.create(s).teams) for (const k of ['starters', 'relievers', 'reserves']) for (const p of t.org[k]) if (p.pitches) hand[p.id] = p.throws;
  const b = fs.readFileSync(`${D}/${arm}-${s}.bin`), U = JSON.parse(fs.readFileSync(`${D}/${arm}-${s}.units.json`)), W = { all: [], best: {}, pull: {}, relief: {} }, rows = [], gone = {}; for (const u of U) { W.best[u.id] = u.best; if (!hand[u.id]) gone[u.id] = 1; } let miss = 0;
  for (let i = 0; i < b.length; i += 6) { const id = U[b[i] + 256 * b[i + 1]].id, c = b[i + 3]; if (gone[id]) miss++; W.all.push((b[i + 4] & 3) + 4 * (b[i + 4] >> 2) + 16 * (c >= 12 ? 1 : 0)); rows.push({ pid: id, throws: hand[id] || 'R', type: Ch.T[b[i + 2]], c: Math.floor((c % 12) / 3) + '-' + (c % 3), swing: b[i + 5] & 1, whiff: b[i + 5] >> 1, pa: 0 }); }
  const f = `${dir}/${arm}-${s}.json`, j = JSON.parse(fs.readFileSync(f)), n = Ch.read(rows, W, {}, JSON.parse(fs.readFileSync(`${D}/${other}-${s}.best.json`))).out, o = j.choice;
  if (Math.abs(n.tto2 - o.tto2) > 1e-9 || JSON.stringify(n.O) !== JSON.stringify(o.O)) throw new Error('not the same season: ' + f);
  for (const k of ['Os', 'Es', 'opp', 'oppR', 'oppL', 'left']) o[k] = n[k]; o.put.last = n.put.last; fs.writeFileSync(f, JSON.stringify(j)); console.log(f, 'last', n.put.last.two.toFixed(3), n.put.last.before.toFixed(3), 'other side R', n.oppR.toFixed(1), 'L', n.oppL.toFixed(1), 'left', n.left.toFixed(1), 'hand not known, % of pitches', (100 * miss / rows.length).toFixed(1));
}
