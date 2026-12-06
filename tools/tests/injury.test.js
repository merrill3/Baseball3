// Injuries and roster moves (M2 step 2.3, Session 39): the injured lists' rules, the hidden proneness, injured players sit,
// the 26 stay full, fill-ins go back down, MLB's option clock, the bullpen shuttle.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();

  t('injury: the lists follow the length (day-to-day 1-5 days, 10-day for hitters, 15-day for pitchers, 60-day from 60)', () => {
    const rng = B3.rng.create('injury-test'), LI = B3.injury.LIST;
    const hitter = { id: 'h', pos: 'SS', throws: 'R', age: 28 }, pitcher = { id: 'p', pos: 'P', pitches: ['FF'], throws: 'L', age: 28 };
    for (let i = 0; i < 400; i++) {
      const p = i % 2 ? pitcher : hitter, day = 10;
      const k = B3.injury.make(rng, p, day, 'dtd');
      assert.strictEqual(k.list, 'DTD');
      assert.ok(k.days >= 1 && k.days <= LI.knockMax, 'a knock lasts 1-5 days');
      assert.strictEqual(k.back, day + 1 + k.days);
      const x = B3.injury.make(rng, p, day, 'il');
      assert.ok(x.days >= (p.pitches ? LI.pit : LI.hit), 'the list\'s least days');
      assert.strictEqual(x.list, x.days >= LI.long ? 'IL60' : p.pitches ? 'IL15' : 'IL10');
      if (x.side && /elbow|shoulder|forearm|lat|biceps/.test(x.name) && p.pitches) assert.strictEqual(x.side, 'left', 'a pitcher\'s arm injury is to his throwing arm');
      assert.ok(/^[A-Z]/.test(B3.injury.text(x)) && /IL|day-to-day/.test(B3.injury.text(x)));
    }
  });

  t('injury: the hidden proneness is fixed by the seed and the id, and averages about 1', () => {
    assert.strictEqual(B3.injury.prone('s', 'p1'), B3.injury.prone('s', 'p1'));
    let sum = 0, n = 4000;
    for (let i = 0; i < n; i++) sum += B3.injury.prone('s', 'p' + i);
    assert.ok(Math.abs(sum / n - 1) < 0.05, 'mean ' + (sum / n).toFixed(3));
  });

  t('injury: over 45 days the injured don\'t play, the 26 stay full, fill-ins go down, the option clock holds', () => {
    const L = B3.league.create('injury-test');
    const S = B3.season.create(L, { keepDays: 60 });
    const clock = B3.staff.MOVES.clock;
    while (S.day < 45) {
      B3.season.playDay(L, S);
      for (const tm of L.teams) {
        const o = S.org[tm.id], here = o.active.filter((id) => o.il.indexOf(id) < 0);
        for (const pit of [false, true]) {
          const n = here.filter((id) => !!B3.staff.player(L, id).pitches === pit).length;
          assert.ok(n <= 13, tm.id + ' has ' + n + (pit ? ' pitchers' : ' hitters'));
          if (n < 13) assert.ok(!o.reserves.some((id) => !!B3.staff.player(L, id).pitches === pit && !S.inj[id]), tm.id + ' day ' + S.day + ': a reserve could fill the 26');
        }
        for (const id of o.il) assert.ok(o.active.indexOf(id) >= 0, 'the injured list is part of the organization\'s active spots');
        // MLB's 40-man roster leaves out the 60-day list (B3.staff's emergency signings, Session 44; Session 67 fixed the test)
        assert.strictEqual([...new Set(o.active.concat(o.reserves))].filter((id) => !(S.inj[id] && S.inj[id].list === 'IL60')).length <= 40, true, 'the 40-man roster stays 40 or under');
        assert.ok(new Set(o.active.concat(o.reserves)).size >= 40, 'the organization keeps at least 40');
      }
    }
    assert.ok(S.injLog.length > 0 && S.moves.some((m) => m.kind === 'IL') && S.moves.some((m) => m.kind === 'activate'), 'injuries, placements and returns happen');
    // Nobody plays while hurt.
    const hurt = {};
    for (const x of S.injLog) (hurt[x.id] = hurt[x.id] || []).push(x);
    for (const day of S.boxes) for (const gm of day.games) for (const tm of gm.box.teams) {
      const ids = tm.batting.map((b) => b.id).concat(tm.pitching.map((p) => p.id));
      for (const id of ids) for (const x of hurt[id] || []) assert.ok(!(day.day > x.day && day.day < x.back), id + ' played on day ' + day.day + ' while hurt (' + x.name + ', days ' + (x.day + 1) + '-' + (x.back - 1) + ')');
    }
    // MLB's option clock: a player sent down comes back within his days only for an injured player.
    const down = {};
    for (const m of S.moves) {
      const key = m.team + ':' + m.id;
      if (m.kind === 'option') down[key] = m.day;
      if (m.kind === 'recall' && down[key] !== undefined && !m.for) {
        const p = B3.staff.player(L, m.id);
        assert.ok(m.day - down[key] >= (p.pitches ? clock.pit : clock.hit), m.id + ' came back ' + (m.day - down[key]) + ' days after he went down');
      }
    }
    assert.ok(S.moves.some((m) => m.shuttle), 'the bullpen shuttle runs');
    // Plain data: a copy through a save plays on identically. The league goes with the season, as in a real save: an
    // emergency signing adds a player to the league (Session 65: with one shared league the copy signed the next id).
    const U = B3.save.unpack(JSON.parse(JSON.stringify(B3.save.pack(L, S))));
    B3.season.sim(L, S, { days: 3 });
    B3.season.sim(U.league, U.season, { days: 3 });
    assert.strictEqual(JSON.stringify(U.season), JSON.stringify(S));
    assert.strictEqual(JSON.stringify(U.league.teams), JSON.stringify(L.teams));
  });
};
