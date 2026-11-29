// Pitching decisions and fielding credits (M2 step 2.2, Session 38): B3.box.decisions on hand-built game logs, one per
// scoring rule, and the fielding lines over seeded games (putouts equal outs; credits follow the play's throws).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');

// A tiny game: the away team (side 0) uses pitchers a1, a2, ...; the home team h1, h2, ... Steps are
//   ['out', side batting, n outs, pitcher]            outs with the bases empty
//   ['run', side batting, n runs, charged pitcher, bases after (count)]
//   ['sub', fielding side, out id, in id, runners on]  a pitching change with that many runners on
//   ['half', side batting]
function game(steps, opts) {
  opts = opts || {};
  const log = [];
  const score = [0, 0];
  let on = 0;
  for (const s of steps) {
    if (s[0] === 'out') log.push({ e: 'pa', h: s[1], i: 1, b: 'x', p: s[3], res: 'GO', out: s[2], rbi: 0, sc: [], bs: basesOf(on) });
    else if (s[0] === 'run') {
      const sc = [];
      for (let k = 0; k < s[2]; k++) sc.push({ r: 'r' + k, p: s[3], er: 1 });
      score[s[1]] += s[2];
      on = s[4] || 0;
      log.push({ e: 'pa', h: s[1], i: 1, b: 'x', p: s[3], res: 'HR', out: 0, rbi: s[2], sc: sc, bs: basesOf(on) });
    } else if (s[0] === 'sub') { on = s[4] || 0; log.push({ e: 'pa', h: 1 - s[1], i: 1, b: 'x', p: s[2], res: '1B', out: 0, rbi: 0, sc: [], bs: basesOf(on) }); log.push({ e: 'sub', i: 1, h: 1 - s[1], side: s[1], out: s[2], in: s[3] }); }
    else if (s[0] === 'half') { on = 0; log.push({ e: 'half', i: 1, h: s[1], runs: 0, outs: 3, lob: 0 }); }
  }
  const used = [[], []];
  for (const e of log) {
    if (e.e === 'pa') { const side = 1 - e.h; if (used[side].indexOf(e.p) < 0) used[side].push(e.p); }
    if (e.e === 'sub' && used[e.side].indexOf(e.in) < 0) used[e.side].push(e.in);
  }
  return { log: log, score: score, rules: { innings: opts.innings || 9 }, result: { reason: opts.reason || 'final' },
    teams: [{ used: used[0] }, { used: used[1] }] };
}
function basesOf(n) { return [n >= 1 ? 'b1' : null, n >= 2 ? 'b2' : null, n >= 3 ? 'b3' : null]; }

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const D = (g) => B3.box.decisions(g);

  t('decisions: the starter wins with 5+ innings, the closer saves a lead of 3 or less over an inning', () => {
    const g = game([['run', 1, 2, 'a1'], ['out', 0, 18, 'h1'], ['sub', 1, 'h1', 'h2', 0], ['out', 0, 6, 'h2'], ['sub', 1, 'h2', 'h3', 0], ['out', 0, 3, 'h3']]);
    const d = D(g);
    assert.strictEqual(d.W, 'h1');
    assert.strictEqual(d.L, 'a1');
    assert.strictEqual(d.SV, 'h3');
    assert.strictEqual(JSON.stringify(d.HLD), JSON.stringify(['h2']));
    assert.strictEqual(JSON.stringify(d.BS), JSON.stringify([]));
  });

  t('decisions: a starter short of 5 innings gives the win to the reliever with the most outs', () => {
    const g = game([['run', 1, 6, 'a1'], ['out', 0, 12, 'h1'], ['sub', 1, 'h1', 'h2', 0], ['out', 0, 4, 'h2'], ['sub', 1, 'h2', 'h3', 0], ['out', 0, 11, 'h3']]);
    const d = D(g);
    assert.strictEqual(d.W, 'h3');
    assert.strictEqual(d.SV, null, 'the winner never also saves; a 6-run lead is no save situation');
  });

  t('decisions: a blown save, then the pitcher of record when his team retakes the lead wins', () => {
    const g = game([['run', 1, 1, 'a1'], ['out', 0, 21, 'h1'], ['sub', 1, 'h1', 'h2', 0], ['run', 0, 1, 'h2'], ['out', 0, 3, 'h2'],
      ['run', 1, 1, 'a1'], ['sub', 1, 'h2', 'h3', 0], ['out', 0, 3, 'h3']]);
    const d = D(g);
    assert.strictEqual(JSON.stringify(d.BS), JSON.stringify(['h2']));
    assert.strictEqual(d.W, 'h2', 'he was the pitcher of record when the home team took the lead for good');
    assert.strictEqual(d.L, 'a1');
    assert.strictEqual(d.SV, 'h3');
    assert.strictEqual(JSON.stringify(d.HLD), JSON.stringify([]));
  });

  t('decisions: the loss goes to the pitcher charged with the go-ahead run; the tying run on deck makes a save', () => {
    // Away leads 1-0, home scores 3 off a2 in relief: a2 loses (charged with the go-ahead run), not the starter.
    const g = game([['run', 0, 1, 'h1'], ['out', 1, 15, 'a1'], ['sub', 0, 'a1', 'a2', 0], ['run', 1, 3, 'a2'], ['out', 1, 3, 'a2'],
      ['out', 0, 21, 'h1'], ['sub', 1, 'h1', 'h2', 0], ['out', 0, 2, 'h2'], ['sub', 1, 'h2', 'h3', 3], ['out', 0, 1, 'h3']]);
    const d = D(g);
    assert.strictEqual(d.L, 'a2');
    assert.strictEqual(JSON.stringify(d.BS), JSON.stringify(['a2']), 'a2 entered with a 1-run lead and the tying run scored on him');
    assert.strictEqual(d.W, 'h1');
    assert.strictEqual(d.SV, 'h3', 'a 2-run lead with the bases loaded: the tying run is on base');
    assert.strictEqual(JSON.stringify(d.HLD), JSON.stringify(['h2']));
  });

  t('decisions: three innings to finish a big lead is a save; a tie has no decisions', () => {
    const g = game([['run', 1, 8, 'a1'], ['out', 0, 18, 'h1'], ['sub', 1, 'h1', 'h2', 0], ['out', 0, 9, 'h2']]);
    assert.strictEqual(D(g).SV, 'h2');
    const tie = game([['run', 1, 1, 'a1'], ['run', 0, 1, 'h1'], ['out', 0, 27, 'h1']], { reason: 'tie' });
    const d = D(tie);
    assert.strictEqual(d.W, null);
    assert.strictEqual(d.L, null);
  });

  t('fielding: putouts equal outs, credits only on the field, generated games', () => {
    let assists = 0, dp = 0, games = 0;
    for (let n = 0; n < 60; n++) {
      const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('fld:' + n)), { type: 'regular', rng: B3.rng.create('fld-g:' + n) }));
      const b = B3.box.build(g);
      games++;
      b.teams.forEach((tm, side) => {
        let outs = 0, po = 0;
        for (const p of tm.pitching) outs += p.outs;
        for (const f of tm.fielding) { po += f.PO; assists += f.A; assert.ok(f.pos !== 'DH'); }
        assert.strictEqual(po, outs, 'team ' + side + ' game ' + n);
        assert.strictEqual(tm.fielding.reduce((s, f) => s + f.E, 0), tm.E, 'errors by fielder add up to the team\'s');
      });
      for (const e of g.log) if (e.e === 'pa' && e.res === 'DP') { dp++; assert.ok(e.po.length === 2, 'a double play has two putouts'); }
    }
    assert.ok(assists / games / 2 > 5 && assists / games / 2 < 12, 'assists a team-game ' + (assists / games / 2));
    assert.ok(dp > 20);
  });
};
