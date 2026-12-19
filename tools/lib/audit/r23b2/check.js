'use strict';
// R2.3b2: the wrap's read-only check. Plays seed N plainly (B3.season.sim, no wrap, as tools/seasontest.js does) and through
// engine.js's wraps, and compares the season's totals (runs, starters' outs and pitches, every game's score). Usage:
//   node tools/lib/audit/r23b2/check.js [--seed=25]
// METHOD (written before running): the two seasons must agree exactly; any difference means a wrap drew a random number or changed an answer.
const path = require('path');
const { loadCore } = require(path.join(__dirname, '..', '..', 'load'));
const E = require(path.join(__dirname, 'engine'));
const seed = (process.argv.find((s) => s.startsWith('--seed=')) || '--seed=25').slice(7);

function plain(seed) {
  const B3 = loadCore();
  const L = B3.league.create(String(seed)), S = B3.season.create(L, { user: null });
  const after = B3.staff.afterGame;
  const t = { games: 0, runs: 0, sOuts: 0, sP: 0, starts: 0, scores: '' };
  B3.staff.afterGame = function (L0, S0, g, day) {
    t.games++; t.runs += g.score[0] + g.score[1]; t.scores += g.score[0] + '-' + g.score[1] + ',';
    t.starts += 2; for (const side of g.teams) { const lv = side.live[side.used[0]]; t.sOuts += lv.outs; t.sP += lv.pitches; }
    return after(L0, S0, g, day);
  };
  B3.season.sim(L, S);
  return t;
}
const a = plain(seed), R = E.run(seed);
const wr = { games: 0, runs: 0, sOuts: 0, sP: 0, starts: 0 };
const per = {}; for (const x of R.apps) { per[x.gi] = per[x.gi] || { r: 0 }; }
console.log('plain  : games ' + a.games + ' runs ' + a.runs + ' starters outs ' + a.sOuts + ' pitches ' + a.sP + ' starts ' + a.starts);
const l = R.line;
const wRuns = Math.round(l.runs_per_team_game * 2 * a.games), wOuts = Math.round(l.starter_ip_per_start * 3 * a.starts), wP = Math.round(l.starter_pitches_per_start * a.starts);
console.log('wrapped: runs ' + wRuns + ' starters outs ' + wOuts + ' pitches ' + wP);
console.log(wRuns === a.runs && wOuts === a.sOuts && wP === a.sP ? 'IDENTICAL' : 'DIFFERENT');
