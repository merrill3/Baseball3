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
    assert.ok(emergency <= S.notes.shortRest, 'short rest only in the noted emergencies (' + emergency + ' > ' + S.notes.shortRest + ')');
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
    for (const id of gt.bullpen) assert.ok(B3.staff.ready(S, id, S.day) || gt.info.shortRest > 0, id + ' is rested');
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

  t('staff: a team short of healthy pitchers signs replacements within the 40-man roster, and releases them when the 60-day list empties (Session 44)', () => {
    const L2 = B3.league.create('staff-sign-test');
    const S = B3.season.create(L2);
    B3.season.sim(L2, S, { days: 3 });
    const tid = L2.teams[0].id, o = S.org[tid], P = (id) => B3.staff.player(L2, id);
    const isP = (id) => !!P(id).pitches;
    const forty = () => o.active.length + o.reserves.length - o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length;
    // Every pitcher of the organization hurt: twelve on the 60-day list, the rest on the 15-day list.
    const pits = o.active.concat(o.reserves).filter(isP);
    pits.forEach((id, i) => {
      const long = i < 12, back = S.day + (long ? 80 : 20);
      S.inj[id] = { name: 'test', list: long ? 'IL60' : 'IL15', days: back - S.day, day: S.day, back: back, team: tid };
      if (o.active.indexOf(id) < 0) { o.reserves.splice(o.reserves.indexOf(id), 1); o.active.push(id); o.il.push(id); } // hurt reserves join the list
    });
    const day = S.day;
    B3.staff.startDay(L2, S, day);
    const signed = S.moves.filter((m) => m.day === day && m.team === tid && m.kind === 'sign').map((m) => m.id);
    // Twelve spots from the 60-day list, and a thirteenth made by releasing a spare reserve hitter.
    assert.strictEqual(signed.length, 13, 'thirteen signings (' + signed.length + ')');
    const room = S.moves.filter((m) => m.day === day && m.team === tid && m.kind === 'release' && m.room);
    assert.ok(room.length === 1 && !isP(room[0].id), 'one reserve hitter released for room');
    assert.ok(forty() <= 40, 'the 40-man roster holds 40 at most');
    for (const id of signed) assert.ok(P(id) && P(id).signed === day && isP(id) && L2.teams[0].org.reserves.indexOf(P(id)) >= 0, id + ' joins the league');
    const here = o.active.filter((id) => o.il.indexOf(id) < 0);
    assert.strictEqual(here.filter(isP).length, 13, 'the signed pitchers come up for the injured');
    const gt = B3.staff.gameTeam(L2, S, tid, day);
    assert.ok(signed.indexOf(gt.pitcher) >= 0, 'a signed pitcher starts');
    // The 60-day list empties: the 40-man roster is over 40, so the weakest signed players go.
    for (const id of pits.slice(0, 12)) delete S.inj[id];
    B3.staff.startDay(L2, S, day + 1);
    const gone = S.moves.filter((m) => m.day === day + 1 && m.team === tid && m.kind === 'release').map((m) => m.id);
    assert.strictEqual(gone.length, 12, 'twelve released (' + gone.length + ')');
    assert.ok(forty() === 40 && o.active.length + o.reserves.length === 40, 'back to 40');
    for (const id of gone) assert.ok(P(id).released === day + 1 && P(id).signed !== undefined, id + ' marked released');
    // The save keeps the signed players, and a new season leaves the released ones out.
    const back2 = B3.save.unpack(JSON.parse(B3.save.text(B3.save.pack(L2, S))));
    assert.ok(back2.league.teams[0].org.reserves.some((p) => p.id === signed[0]), 'the save holds the signed players');
    const S2 = B3.season.create(L2);
    for (const id of gone) assert.ok(S2.org[tid].reserves.indexOf(id) < 0 && S2.org[tid].active.indexOf(id) < 0, id + ' not in a new season');
  });
};
