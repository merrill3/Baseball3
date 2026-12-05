// Manage Team's figures (step 3.3, Session 58): the areas ranked, the record against the runs, strengths and needs, today's
// preview and the staff's covers.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const L = B3.league.create('manage-test'), S = B3.season.create(L, { user: L.teams[3].id });
  const id = S.user;

  t('manage: before a game the areas rank on paper only, and nothing breaks', () => {
    const R = B3.manage.ranks(L, S);
    for (const a of B3.manage.AREAS) { assert.strictEqual(R[a.k].res, null); assert.ok(R[a.k].paper >= 1 && R[a.k].paper <= 30); }
    const A = B3.manage.assess(L, S);
    assert.ok(A.strong.length <= 4 && A.need.length <= 4);
    const r = B3.manage.record(L, S);
    assert.deepStrictEqual([r.W, r.L, r.xw, r.xl], [0, 0, 0, 0]);
  });

  t('manage: 60 days in: ranks 1-30 cover every team once, the record against the runs, items well formed', () => {
    B3.season.sim(L, S, { days: 60 });
    const F = B3.manage.figures(L, S);
    for (const a of B3.manage.AREAS) for (const side of ['res', 'paper']) {
      const seen = L.teams.map((tm) => F.rank(side, a.k, tm.id)).sort((x, y) => x - y);
      assert.strictEqual(seen.join(','), Array.from({ length: 30 }, (_, i) => i + 1).join(','), a.k + ' ' + side);
    }
    const r = B3.manage.record(L, S), tm = S.teams[id];
    assert.strictEqual(r.W + r.L, tm.W + tm.L);
    assert.strictEqual(r.xw + r.xl, r.W + r.L);
    const e = Math.pow(tm.RS, 1.83) / (Math.pow(tm.RS, 1.83) + Math.pow(tm.RA, 1.83));
    assert.ok(Math.abs(r.xw - e * (r.W + r.L)) <= 0.5, 'Pythagorean wins');
    let one = 0;
    for (const g of L.schedule.games) { const x = S.results[g.id]; if (x && (g.home === id || g.away === id) && Math.abs(x[0] - x[1]) === 1) one++; }
    assert.strictEqual(r.one[0] + r.one[1], one, 'one-run games');
    const A = B3.manage.assess(L, S);
    for (const it of A.strong.concat(A.need)) {
      assert.ok(typeof it.head === 'string' && Array.isArray(it.body) && it.body.length, it.k);
      for (const b of it.body) assert.ok(typeof b === 'string' || B3.staff.player(L, b.player), 'a player id');
      assert.ok(it.act === null || ['lineup', 'pitching', 'roster', 'injuries'].indexOf(it.act) >= 0);
    }
    const R = B3.manage.ranks(L, S);
    for (const it of A.strong.filter((x) => x.k === 'area')) assert.ok(R[it.area].res <= 8);
    for (const it of A.need.filter((x) => x.k === 'area')) assert.ok(R[it.area].res >= 21);
  });

  t('manage: today\'s preview changes nothing, matches the next game, and shows the staff\'s cover on your card', () => {
    let guard = 0;
    while (B3.manage.today(L, S).game === null && guard++ < 5) B3.season.sim(L, S, { days: 1 });
    const before = JSON.stringify(S);
    const T = B3.manage.today(L, S);
    assert.strictEqual(JSON.stringify(S), before, 'the preview changed the season');
    assert.strictEqual(T.me.lineup.length, 9);
    // The game played today uses the same lineup and starter.
    const seen = [];
    const orig = B3.staff.gameTeam;
    B3.staff.gameTeam = function (L0, S0, tid, day, o) { const g = orig.apply(this, arguments); if (tid === id) seen.push(g); return g; };
    B3.season.sim(L, S, { days: 1 });
    B3.staff.gameTeam = orig;
    assert.ok(seen.length >= 1);
    assert.deepStrictEqual(seen[0].lineup, T.me.lineup, 'the lineup');
    assert.strictEqual(seen[0].pitcher, T.me.pitcher, 'the starter');
    // Your card with a man hurt: the cover shows in today's covers and the alerts.
    while (B3.manage.today(L, S).game === null) B3.season.sim(L, S, { days: 1 });
    B3.staff.setMine(L, S, id, 'lineup', true);
    const T2 = B3.manage.today(L, S), card = S.org[id].cards[T2.hand];
    const x = card.find((c) => c.pos !== 'DH' && T2.me.lineup.some((l) => l.id === c.id));
    S.inj[x.id] = { name: 'test', list: 'DTD', days: 2, day: S.day, back: S.day + 2, team: id };
    S.moves.push({ day: S.day, team: id, kind: 'test', id: x.id }); // a new stamp for the cache
    const T3 = B3.manage.today(L, S);
    const c = T3.covers.find((v) => v.for === x.id);
    assert.ok(c && c.part === 'lineup' && c.pos === x.pos, 'the cover');
    assert.ok(B3.manage.alerts(L, S).some((a) => a.kind === 'cover' && a.for === x.id), 'the alert');
    delete S.inj[x.id]; S.moves.pop();
  });
};
