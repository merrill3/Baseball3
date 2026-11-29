// The season (M2 step 2.2, Session 38): days, records, season lines, plain data, the tiebreaker games.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const L = B3.league.create('season-test');

  t('season: a few days add up (records, the season lines against the box scores) and repeat from the seed', () => {
    const S = B3.season.create(L, { keepDays: 4 });
    B3.season.sim(L, S, { days: 4 });
    assert.strictEqual(S.day, 4);
    let games = 0;
    for (let d = 0; d < 4; d++) games += B3.season.gamesOn(L, S, d).length;
    assert.strictEqual(Object.keys(S.results).length, games);
    let W = 0, Lo = 0;
    for (const id in S.teams) { W += S.teams[id].W; Lo += S.teams[id].L; assert.strictEqual(S.teams[id].W + S.teams[id].L, S.teams[id].games); }
    assert.strictEqual(W, games);
    assert.strictEqual(Lo, games);
    // The kept box scores sum to the season lines.
    const sum = { bat: {}, pit: {} };
    for (const day of S.boxes) for (const gm of day.games) for (const tm of gm.box.teams) {
      for (const b of tm.batting) sum.bat[b.id] = (sum.bat[b.id] || 0) + b.H;
      for (const p of tm.pitching) sum.pit[p.id] = (sum.pit[p.id] || 0) + p.outs;
    }
    for (const id in S.bat) assert.strictEqual(S.bat[id].H, sum.bat[id], 'hits of ' + id);
    for (const id in S.pit) assert.strictEqual(S.pit[id].outs, sum.pit[id], 'outs of ' + id);
    // Wins and losses: one each a game.
    let w = 0, l = 0;
    for (const id in S.pit) { w += S.pit[id].W; l += S.pit[id].L; }
    assert.strictEqual(w, games);
    assert.strictEqual(l, games);
    // The same seed plays the same games.
    const S2 = B3.season.create(L, { keepDays: 4 });
    B3.season.sim(L, S2, { days: 4 });
    assert.strictEqual(JSON.stringify(S2.results), JSON.stringify(S.results));
  });

  t('season: plain data; a copy through JSON plays on exactly as the original', () => {
    const S = B3.season.create(L, { keepDays: 1, user: L.teams[0].id });
    B3.season.sim(L, S, { days: 2 });
    const C = JSON.parse(JSON.stringify(S));
    B3.season.sim(L, S, { days: 2 });
    B3.season.sim(L, C, { days: 2 });
    assert.strictEqual(JSON.stringify(C), JSON.stringify(S));
    assert.ok(S.userBoxes.length >= 2, 'your team\'s box scores are kept');
    assert.strictEqual(S.boxes.length, 1, 'keepDays 1 keeps one day');
  });

  t('season: sim stops before a day the stop test picks, and sim to a day plays the days before it', () => {
    const S = B3.season.create(L);
    const me = L.teams[3].id;
    B3.season.sim(L, S, { stop: (games) => games.some((g) => g.home === me || g.away === me) });
    const first = L.schedule.games.find((g) => g.home === me || g.away === me).day;
    assert.strictEqual(S.day, first);
    B3.season.sim(L, S, { to: first + 2 });
    assert.strictEqual(S.day, first + 2);
  });

  t('season: standings: divisions in order, GB, the wild card line', () => {
    const S = B3.season.create(L, { keepDays: 0 });
    B3.season.sim(L, S, { days: 6 });
    const st = B3.season.standings(L, S);
    assert.strictEqual(st.leagues.length, 2);
    for (const lg of st.leagues) {
      assert.strictEqual(lg.divisions.length, 3);
      for (const d of lg.divisions) {
        assert.strictEqual(d.teams.length, 5);
        assert.strictEqual(d.teams[0].GB, 0);
        for (let i = 1; i < 5; i++) assert.ok(d.teams[i].pct <= d.teams[i - 1].pct);
      }
      assert.strictEqual(lg.wild.length, 12);
      assert.strictEqual(lg.wild[2].GB, 0, 'the third wild card is the line');
    }
  });

  // Ties made by hand: the regular season "over" with planted records, then the tiebreakers play out.
  function planted(records) {
    const S = B3.season.create(L, { keepDays: 0 });
    S.day = S.days;
    // Every team .500 against one fixed opponent outside its league, unless planted: wins and losses as given.
    for (const tm of L.teams) {
      const r = records[tm.id] || [70, 92];
      const opp = L.teams.find((x) => x.league !== tm.league).id;
      S.teams[tm.id].vs = { [opp]: r.slice() };
      S.teams[tm.id].W = r[0]; S.teams[tm.id].L = r[1];
    }
    return S;
  }

  t('season: a two-way division tie is one game, at the team ahead on the tiebreaks; wild cards fill in order', () => {
    const lg = B3.teams.LEAGUES[0], div = lg.divisions[0].teams;
    const rec = {};
    rec[div[0]] = [90, 72]; rec[div[1]] = [90, 72];
    const others = lg.divisions[1].teams.concat(lg.divisions[2].teams);
    others.forEach((id, i) => { rec[id] = [88 - i, 74 + i]; });
    const S = planted(rec);
    B3.season.sim(L, S);
    assert.strictEqual(S.phase, 'done');
    const tb = S.extra.filter((x) => x.league === lg.id);
    assert.strictEqual(tb.length, 1);
    assert.strictEqual(tb[0].for, 'division');
    const r = S.results[tb[0].id], winner = r[0] > r[1] ? tb[0].away : tb[0].home;
    assert.ok(S.post.leagues[lg.id].division.indexOf(winner) >= 0);
    // The loser (90-72 before the game) is the top wild card; then the best of the rest.
    const loser = winner === tb[0].away ? tb[0].home : tb[0].away;
    assert.strictEqual(S.post.leagues[lg.id].wild[0], loser);
    assert.strictEqual(S.post.leagues[lg.id].wild.length, 3);
    assert.strictEqual(S.teams[winner].W + S.teams[winner].L, 163, 'Game 163 counts in the record');
  });

  t('season: a three-way tie for the last wild card is a ladder of two games; a tie for spots all get is not played', () => {
    const lg = B3.teams.LEAGUES[1];
    const rec = {};
    // Division leaders clear; wild cards: one clear, then three tied for the last two spots... and in the other league
    // two tied for the last spot.
    lg.divisions.forEach((d, i) => { rec[d.teams[0]] = [100 - i, 62 + i]; });
    rec[lg.divisions[0].teams[1]] = [95, 67];
    rec[lg.divisions[1].teams[1]] = [90, 72];
    rec[lg.divisions[2].teams[1]] = [90, 72];
    rec[lg.divisions[0].teams[2]] = [90, 72];
    const lg0 = B3.teams.LEAGUES[0];
    lg0.divisions.forEach((d, i) => { rec[d.teams[0]] = [100 - i, 62 + i]; });
    rec[lg0.divisions[0].teams[1]] = [92, 70];
    rec[lg0.divisions[1].teams[1]] = [92, 70]; // two tied for the first two wild cards: no game
    rec[lg0.divisions[2].teams[1]] = [91, 71];
    const S = planted(rec);
    B3.season.sim(L, S);
    assert.strictEqual(S.extra.filter((x) => x.league === lg0.id).length, 0, 'no game for spots both teams get');
    const tb = S.extra.filter((x) => x.league === lg.id);
    // Three tied for two spots: A hosts B (the winner is in), then the loser and C play for the last spot.
    assert.strictEqual(tb.length, 2);
    assert.ok(tb[1].day > tb[0].day, 'one round a day');
    const wild = S.post.leagues[lg.id].wild;
    assert.strictEqual(wild[0], lg.divisions[0].teams[1]);
    assert.strictEqual(wild.length, 3);
    const tied = [lg.divisions[1].teams[1], lg.divisions[2].teams[1], lg.divisions[0].teams[2]];
    for (const x of tb) { assert.ok(tied.indexOf(x.home) >= 0 && tied.indexOf(x.away) >= 0); }
    assert.strictEqual(wild.filter((id) => tied.indexOf(id) >= 0).length, 2);
  });
};
