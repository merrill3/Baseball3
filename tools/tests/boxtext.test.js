// R2.3t: the box score's text (state.md 239 finding 10). An error names the fielder by role, a double play is worded by its
// batted ball, and the box score's name column never runs into the position or the numbers. Text only: play is unchanged.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

const ROLES = {
  P: 'pitcher', C: 'catcher', '1B': 'first baseman', '2B': 'second baseman', '3B': 'third baseman',
  SS: 'shortstop', LF: 'left fielder', CF: 'center fielder', RF: 'right fielder'
};
const VERB = { ground: 'grounds', line: 'lines', fly: 'flies', popup: 'pops' };
const PRONOUN = /\b(he|him|his)\b|\ba man\b/i;

// The play-by-play line of one plate appearance (the batter's name opens it; the line follows the half-inning header).
function lineOf(B3, g, pa) {
  const plays = B3.box.plays(g);
  const pas = g.log.filter((e) => e.e === 'pa');
  const k = pas.indexOf(pa);
  const lines = plays.filter((l) => /^ {2}/.test(l) && !/^ {2}(Pitching change|\d+ runs?,)/.test(l) &&
    !/ (starts the inning on second base|steals \w+|is caught stealing \w+|takes \w+ on the throw)\.$/.test(l) &&
    !/^ {2}(Wild pitch|Passed ball|Balk|Pickoff throw gets away); /.test(l) && // R2.3r3: the runners' moves between pitches
    !/ on the throwing error/.test(l)); // R2.3r6: a steal whose throw got away
  return lines[k];
}

function games(B3, n, tag) {
  const out = [];
  for (let i = 0; i < n; i++) out.push(B3.game.sim(Object.assign(pair(), { rng: B3.rng.create(tag + i) })));
  return out;
}

module.exports = function (t) {
  t.test('an error names the fielder by role, for every position', () => {
    const B3 = loadCore();
    const gs = games(B3, 80, 'boxtext e ');
    const g = gs.find((x) => x.log.some((e) => e.e === 'pa' && e.res === 'E'));
    assert.ok(g, 'no error in 80 games');
    const pa = g.log.find((e) => e.e === 'pa' && e.res === 'E');
    for (const pos of Object.keys(ROLES)) {
      pa.fl = pos;
      const l = lineOf(B3, g, pa);
      assert.ok(l.indexOf(' reaches on an error by the ' + ROLES[pos] + '.') >= 0, pos + ': ' + l);
    }
    // In played games, every error line names a role, never a position ("the second base").
    let n = 0;
    for (const x of gs) for (const l of B3.box.plays(x)) {
      if (l.indexOf('reaches on an error by the ') < 0) continue;
      n++;
      assert.match(l, /reaches on an error by the (pitcher|catcher|first baseman|second baseman|third baseman|shortstop|left fielder|center fielder|right fielder)\./, l);
    }
    assert.ok(n >= 5, 'only ' + n + ' error lines');
  });

  t.test('a double play is worded by its batted ball', () => {
    const B3 = loadCore();
    const gs = games(B3, 120, 'boxtext dp ');
    // A double play from the ground-ball fielding (code DP): the verb follows the ball's type.
    const g = gs.find((x) => x.log.some((e) => e.e === 'pa' && e.res === 'DP'));
    const dp = g.log.find((e) => e.e === 'pa' && e.res === 'DP');
    for (const bb of Object.keys(VERB)) {
      dp.bb = bb;
      const l = lineOf(B3, g, dp);
      assert.ok(l.indexOf(' ' + VERB[bb] + ' into a double play, ') >= 0, bb + ': ' + l);
      if (bb !== 'ground') assert.ok(l.indexOf('grounds') < 0, bb + ': ' + l);
    }
    dp.out = 3;
    assert.ok(lineOf(B3, g, dp).indexOf(' into a triple play, ') >= 0, 'a triple play');
    // A ball caught in the air with a runner doubled off (code LO, FO or PO and 2 outs) is a double play too.
    const g2 = gs.find((x) => x.log.some((e) => e.e === 'pa' && e.res === 'FO' && e.out === 1));
    const fo = g2.log.find((e) => e.e === 'pa' && e.res === 'FO' && e.out === 1);
    for (const [res, verb] of [['LO', 'lines'], ['FO', 'flies'], ['PO', 'pops']]) {
      fo.res = res;
      fo.out = 1;
      assert.ok(lineOf(B3, g2, fo).indexOf(' ' + verb + ' out to ') >= 0, res + ' single out: ' + lineOf(B3, g2, fo));
      fo.out = 2;
      assert.ok(lineOf(B3, g2, fo).indexOf(' ' + verb + ' into a double play, ') >= 0, res + ' doubled off: ' + lineOf(B3, g2, fo));
    }
    // In played games: every double play's line matches its ball, and a line drive never "grounds into" one.
    const fresh = games(B3, 120, 'boxtext dp ');
    let n = 0;
    for (const x of fresh) for (const e of x.log) {
      if (e.e !== 'pa') continue;
      const l = lineOf(B3, x, e);
      if (e.res === 'DP') {
        n++;
        assert.ok(l.indexOf(' ' + VERB[e.bb] + ' into a ') >= 0, e.bb + ': ' + l);
      } else if (['LO', 'FO', 'PO'].indexOf(e.res) >= 0) {
        assert.strictEqual(l.indexOf(' into a ') >= 0, e.out >= 2, l);
      }
    }
    assert.ok(n >= 20, 'only ' + n + ' double plays');
  });

  t.test('the name column never runs into the position or the numbers', () => {
    const B3 = loadCore();
    const g = B3.game.sim(Object.assign(pair(), { rng: B3.rng.create('boxtext names') }));
    const T = g.teams;
    const named = {
      [T[0].lineup[0]]: 'Hudson Kawaguchi',                 // 16: fits whole now (it ran into its position before)
      [T[0].lineup[1]]: 'Cristobal Jimenez-Altamirano',     // 28: first name to an initial, then cut
      [T[0].lineup[2]]: 'Bartholomewjonathanson',           // 22, no space: cut
      [T[1].lineup[0]]: 'Landon De la Cruz',                // 17: fits whole
      [T[1].used[0]]: 'Maximiliano Villanueva-Castellanos' // a pitcher's name, 34
    };
    for (const t of T) for (const id of Object.keys(t.players)) if (named[id]) t.players[id].name = named[id];
    const text = B3.box.text(g).split('\n');
    for (const side of [0, 1]) {
      const head = text.findIndex((l) => l.startsWith(T[side].name) && / {3}PA {2}AB/.test(l));
      assert.ok(head >= 0, 'batting header ' + side);
      T[side].lineup.forEach((id, k) => {
        const row = text[head + 1 + k];
        const cell = row.slice(0, 20), pos = row.slice(20, 24);
        assert.ok(/\S/.test(cell) && cell.endsWith(' '), 'name cell runs on: ' + JSON.stringify(row));
        assert.strictEqual(pos.trim(), T[side].pos[id], 'position column: ' + JSON.stringify(row));
        assert.ok(pos.endsWith(' ') || /^ /.test(row.slice(24)), 'position runs into PA: ' + JSON.stringify(row));
        const shown = cell.trim(), full = T[side].players[id].name;
        if (full.length <= 19) assert.strictEqual(shown, full);
        else assert.ok(shown.length <= 19 && shown[0] === full[0], shown + ' for ' + full);
      });
      const ph = text.findIndex((l) => l.startsWith(T[side].name + ' pitching'));
      T[side].used.forEach((id, k) => {
        const row = text[ph + 1 + k];
        assert.ok(row.slice(0, 24).endsWith(' ') && /^ *\d+\.\d /.test(row.slice(24)), 'pitching row: ' + JSON.stringify(row));
      });
    }
    assert.ok(text.some((l) => l.startsWith('Hudson Kawaguchi    C ') || l.startsWith('Hudson Kawaguchi    ' + T[0].pos[T[0].lineup[0]])));
    assert.ok(text.some((l) => l.startsWith('C. Jimenez-Altamir. ')), 'initial then cut');
    assert.ok(text.some((l) => l.startsWith('Bartholomewjonatha. ')), 'cut with a period');
    assert.ok(text.some((l) => l.startsWith('M. Villanueva-Castella. ')), 'pitcher initial then cut');
  });

  t.test('no he / him / his / "a man" in the box score or the play-by-play', () => {
    const B3 = loadCore();
    for (const g of games(B3, 60, 'boxtext pronoun ')) {
      const all = B3.box.text(g) + '\n' + B3.box.plays(g).join('\n');
      const names = new Set();
      for (const t of g.teams) for (const id of Object.keys(t.players)) names.add(t.players[id].name);
      let s = all;
      for (const n of names) s = s.split(n).join('NAME'); // invented names aren't the game's words
      const m = s.match(PRONOUN);
      assert.ok(!m, 'found "' + (m && m[0]) + '"');
    }
  });
};
