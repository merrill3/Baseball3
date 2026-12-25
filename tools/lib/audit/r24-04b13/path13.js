// What a hitter's Swing Path is worth: everyone in both lineups at 50, then all 12.2 points up (Lift, one SD) and all 12.2 down (Ground-ball), on the same games.
//   node path13.js COPY LEVERS.json|none GAMES START      prints a team-game's runs, homers, BABIP and the like at each, and balls by launch band
'use strict'; const fs = require('fs'), path = require('path'), [copy, lev, N, st] = process.argv.slice(2), { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { averagePair } = require(path.resolve(copy, 'tools/lib/testteams.js')), B3 = loadCore(), L = lev === 'none' ? {} : JSON.parse(fs.readFileSync(lev, 'utf8'));
for (const k in L) { const p = k.split('.'), last = p.pop(); let o = k.startsWith('FIELD.') ? B3.data : B3.tune; for (const x of p) o = o[x]; o[last] = L[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
const LW = { BB: .31, HBP: .33, '1B': .47, '2B': .77, '3B': 1.04, HR: 1.40, E: .5, K: -.29, GO: -.27, FO: -.27, LO: -.27, PO: -.29, SF: -.05, FC: -.33, DP: -.75 }, out = {};
for (const d of [0, 12.2, -12.2]) { const o = { runs: 0, lw: 0, lw2: 0, res: {}, band: [0, 0, 0, 0, 0, 0], n: 0 };
  for (let n = +st; n < +st + +N; n++) { const pair = averagePair(B3); for (const t of [pair.home, pair.away]) for (const p of Object.values(t.players || t.roster || {})) if (p.tendencies && 'swingPath' in p.tendencies) { p.tendencies = Object.assign({}, p.tendencies, { swingPath: 50 + d }); o.set = (o.set || 0) + 1; }
    const g = B3.game.sim(Object.assign(pair, { type: 'regular', rng: B3.rng.create('path13:' + n) })); let q = 0; o.runs += g.score[0] + g.score[1];
    for (const e of g.log) { if (e.e === 'pa') { const r = e.r || e.res || e.result; o.res[r] = (o.res[r] || 0) + 1; q += LW[r] || 0; } const la = e.ball && e.ball.la !== undefined ? e.ball.la : e.la; if (e.e === 'pitch' && la !== undefined && la !== null) { o.band[la < -20 ? 0 : la < 10 ? 1 : la < 25 ? 2 : la < 35 ? 3 : la < 50 ? 4 : 5]++; } }
    o.lw += q; o.lw2 += q * q; }
  out[d] = o; }
console.log(JSON.stringify(out));
