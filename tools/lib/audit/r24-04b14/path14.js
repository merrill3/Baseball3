// What one SD of Swing Path does, on the same games: everyone in both lineups at 50, 12.2 points up (Lift), 12.2 down.   node path14.js COPY LEVERS.json|none GAMES START      totals as JSON, read by path14.py
'use strict'; const fs = require('fs'), path = require('path'), [copy, lev, N, st] = process.argv.slice(2), { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { averagePair } = require(path.resolve(copy, 'tools/lib/testteams.js')), B3 = loadCore(), L = lev === 'none' ? {} : JSON.parse(fs.readFileSync(lev, 'utf8'));
for (const k in L) { const p = k.split('.'), last = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[last] = L[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const out = {}, ZB = 1.6 + 1.45 / 12, ZT = 3.5 - 1.45 / 12, FA = { FF: 1, SI: 1, FC: 1 };
for (const d of [0, 12.2, -12.2]) { const o = { g: 0, runs: 0, res: {}, sw: [0, 0, 0, 0, 0, 0], mi: [0, 0, 0, 0, 0, 0], ev: 0, evn: 0, hard: 0, fly: 0, flyh: 0 };
  for (let n = +st; n < +st + +N; n++) { const pair = averagePair(B3); for (const t of [pair.home, pair.away]) for (const p of Object.values(t.players)) if (p.tendencies && 'swingPath' in p.tendencies) p.tendencies = Object.assign({}, p.tendencies, { swingPath: 50 + d });
    const g = B3.game.sim(Object.assign(pair, { type: 'regular', rng: B3.rng.create('path13:' + n) })); o.g += 2; o.runs += g.score[0] + g.score[1];
    for (const e of g.log) { if (e.e === 'pa') { const r = e.res || e.r; o.res[r] = (o.res[r] || 0) + 1; }
      if (e.e === 'pitch' && 'SFX'.includes(e.r)) { const h = (e.z - ZB) / (ZT - ZB), i = (h > .66 ? 0 : h >= .33 ? 1 : 2) + (FA[e.t || e.type] ? 0 : 3); o.sw[i]++; if (e.r === 'S') o.mi[i]++; if (e.r === 'X') { o.ev += e.ev; o.evn++; if (e.ev >= 95) o.hard++; } } } }
  out[d] = o; }
console.log(JSON.stringify(out));
