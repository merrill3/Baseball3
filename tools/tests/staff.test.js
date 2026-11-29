// The staff (M2 step 2.3, Session 39): position moves, the rotation by rest, bullpen rest (DESIGN.md section 8), the day's
// roles, planned days off and plain data.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const L = B3.league.create('staff-test');

  t('staff: position moves follow DESIGN.md section 5 (down the ladder, 2B <-> 3B, outfield swaps, catchers only catch)', () => {
    const M = B3.staff.MOVE, c = (pos, to, cross) => B3.staff.moveCost({ pos: pos, cross: cross }, to);
    assert.strictEqual(c('SS', 'SS'), 0);
    assert.strictEqual(c('SS', '2B'), M.step);
    assert.strictEqual(c('SS', '3B'), M.step);
    assert.strictEqual(c('SS', '1B'), 2 * M.step);
    assert.strictEqual(c('2B', '3B'), M.step);
    assert.strictEqual(c('3B', '2B'), M.step);
    assert.strictEqual(c('2B', '1B'), M.step);
    assert.strictEqual(c('1B', '3B'), null, 'never up the ladder');
    assert.strictEqual(c('2B', 'SS'), null);
    assert.strictEqual(c('LF', 'CF'), M.outfield);
    assert.strictEqual(c('SS', 'CF'), null, 'infield to outfield only with a cross position');
    assert.strictEqual(c('SS', 'CF', 'CF'), M.cross);
    assert.strictEqual(c('C', '1B'), M.step);
    assert.strictEqual(c('1B', 'C'), null, 'only catchers catch');
    assert.strictEqual(c('DH', 'LF'), null);
    assert.strictEqual(c('CF', 'DH'), 0, 'anyone can DH');
  });

  t('staff: 30 days keep the rest rules (no reliever 3 days in a row, rest after long outings, starters 4 days apart), valid lineups', () => {
    const S = B3.season.create(L, { keepDays: 40 });
    B3.season.sim(L, S, { days: 30 });
    const R = B3.staff.REST, outings = {}, starts = {};
    let emergency = 0;
    for (const day of S.boxes) for (const gm of day.games) for (const tm of gm.box.teams) {
      tm.pitching.forEach((p, i) => {
        if (i === 0) (starts[p.id] = starts[p.id] || []).push(day.day);
        else (outings[p.id] = outings[p.id] || []).push([day.day, p.P]);
      });
      // A lineup: nine different players at the nine positions (no in-game substitutions yet).
      const pos = {}, ids = {};
      for (const b of tm.batting) { pos[b.pos] = true; ids[b.id] = true; }
      assert.strictEqual(Object.keys(pos).length, 9, 'nine positions');
      assert.strictEqual(Object.keys(ids).length, 9, 'nine players');
    }
    for (const id in outings) {
      const o = outings[id];
      for (let i = 2; i < o.length; i++) assert.ok(!(o[i][0] === o[i - 1][0] + 1 && o[i - 1][0] === o[i - 2][0] + 1), id + ' pitched 3 days in a row');
      for (let i = 1; i < o.length; i++) {
        let need = 0;
        for (const r of R.pen) if (o[i - 1][1] > r[0]) { need = r[1]; break; }
        if (o[i][0] <= o[i - 1][0] + need) emergency++;
      }
    }
    assert.ok(emergency <= S.notes.emergency, 'short rest only in the noted emergencies (' + emergency + ' > ' + S.notes.emergency + ')');
    for (const id in starts) {
      const s = starts[id];
      for (let i = 1; i < s.length; i++) assert.ok(s[i] - s[i - 1] >= R.starter, id + ' started on ' + (s[i] - s[i - 1] - 1) + ' days\' rest');
    }
    assert.ok(S.notes.sat > 0 && S.notes.subs >= S.notes.sat, 'regulars rest and the bench plays');
  });

  t('staff: the day\'s roles come from the rested arms; catchers rest most', () => {
    const S = B3.season.create(L);
    B3.season.sim(L, S, { days: 20 });
    const tid = L.teams[0].id, o = S.org[tid];
    const gt = B3.staff.gameTeam(L, S, tid, S.day);
    const cl = Object.keys(gt.roles).filter((id) => gt.roles[id] === 'CL');
    assert.ok(cl.length <= 1, 'one closer a day');
    for (const id of gt.bullpen) assert.ok(B3.staff.ready(S, id, S.day) || gt.info.emergency > 0, id + ' is rested');
    if (cl.length) {
      const first = o.pen.find((id) => gt.bullpen.indexOf(id) >= 0 && B3.staff.player(L, id).role !== 'LR');
      assert.strictEqual(cl[0], first, 'the closer is the first rested arm in the bullpen\'s order');
    }
    // Over 20 days a catcher starts a smaller share of his team's games than the other regulars.
    let cG = 0, cN = 0, oG = 0, oN = 0;
    for (const t0 of L.teams) {
      const og = S.org[t0.id];
      for (const pos in og.reg) {
        const l = S.bat[og.reg[pos]];
        if (!l) continue;
        if (pos === 'C') { cG += l.G; cN++; } else { oG += l.G; oN++; }
      }
    }
    assert.ok(cG / cN < oG / oN, 'catchers ' + (cG / cN).toFixed(1) + ' games, others ' + (oG / oN).toFixed(1));
  });
};
