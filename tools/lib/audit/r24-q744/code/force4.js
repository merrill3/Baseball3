// The walk-off on the run from third during a steal throw error: find them in short games and check the log, the text, the score and the box.
'use strict';
const R = '/home/user/Baseball3/';
process.env.B3_TWEAK = R + 'tools/lib/audit/r24arch/tweak.js';
process.env.LEVERS = require('fs').readFileSync(R + 'tools/lib/audit/r24-07b2pt1/arms/joined3.json', 'utf8');
process.chdir(R);
const { loadCore } = require(R + 'tools/lib/load');
const { ratedPair } = require(R + 'tools/lib/testteams');
const { check } = require(R + 'tools/lib/gamecheck');
const B3 = loadCore(); B3.tune.ERR.steal = { p: 1, alone: [0, 1], third: [0, 0, 1], who: { C: 0.5, P: 0.25, SS: 0.25 } };
const games = Number(process.argv[2] || 3000); let found = 0, probs = 0, sbe = 0; const shown = [];
for (let i = 0; i < games; i++) {
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('f4-teams:' + i)), { type: 'quick', innings: i % 2 ? 1 : 3, rng: B3.rng.create('f4:' + i) }));
  const pr = check(g, B3).problems; probs += pr.length; if (pr.length && shown.length < 5) shown.push(pr[0]);
  for (const e of g.log) if (e.e === 'sbe') { sbe++; if (e.n === 0) {
    found++;
    const li = g.log.indexOf(e), rest = g.log.slice(li + 1).map((x) => x.e).join(), text = B3.box.plays(g), line = text.filter((l) => /throwing error/.test(l)).pop(), box = B3.box.build(g);
    if (found <= 4) console.log('n0 walkoff:', g.result.reason, 'rest', rest, '| to', e.to.map((x) => (x ? 1 : 0)).join(''), 'sc', e.sc.length, 'score', g.score.join('-'), '|', line, '| lob', g.log.filter((x) => x.e === 'half').pop().lob, 'box R', box.teams.map((t) => t.R).join('-'));
    if (g.result.reason !== 'walkoff') console.log('!! n0 without a walk-off');
  } }
}
console.log('games', games, 'sbe', sbe, 'n0 walk-offs', found, 'checker problems', probs, shown);
