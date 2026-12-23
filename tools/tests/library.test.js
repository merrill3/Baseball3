// The Library's data (M3 step 3.2 task 1, Session 57; B3.library): tables, filters and sorting, addresses, standings, scores and
// box scores, leaders, every player's and team's page, moves, injuries and search, on a 20-day season (about 5 s).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const Lb = B3.library;
  let L = null, S = null;
  const setup = () => {
    if (L) return;
    L = B3.league.create(3);
    S = B3.season.create(L, { user: 'NYB' });
    B3.season.sim(L, S, { to: 20 });
  };

  t('the day\'s numbers are cached until a game is played or a move is made', () => {
    setup();
    const a = Lb.day(L, S), b = Lb.day(L, S);
    assert.strictEqual(a, b);
    const L2 = B3.league.create(4), S2 = B3.season.create(L2, {});
    B3.season.sim(L2, S2, { to: 2 });
    const c = Lb.day(L2, S2);
    B3.season.playDay(L2, S2);
    assert.notStrictEqual(Lb.day(L2, S2), c, 'a new day is computed again');
  });

  t('every table and column set: one row a player, every column filled or missing, sorted better first, missing last', () => {
    setup();
    for (const kind in Lb.COLS) {
      for (const set of Lb.SETS[kind]) {
        for (const q of [true, false]) {
          const tb = Lb.table(L, S, { kind: kind, set: set, qualified: q, reserves: true });
          assert.ok(tb.rows.length > 20, kind + ' ' + set + ' has rows');
          const ids = {};
          for (const r of tb.rows) { assert.ok(!ids[r.id], 'one row a player'); ids[r.id] = true; }
          for (const c of tb.cols) {
            if (c.name || c.text) continue;
            const s = Lb.table(L, S, { kind: kind, set: set, sort: c.k, qualified: q, reserves: true });
            assert.strictEqual(s.sort, c.k);
            const vals = s.rows.map((r) => r.v[c.k]);
            let seenMissing = false;
            for (let i = 0; i < vals.length; i++) {
              const v = vals[i];
              if (v === null || v === undefined) { seenMissing = true; continue; }
              assert.ok(!seenMissing, kind + ' ' + set + ' ' + c.k + ': missing values last');
              assert.strictEqual(typeof v, 'number', kind + ' ' + set + ' ' + c.k + ' is a number');
              if (i && vals[i - 1] !== null && vals[i - 1] !== undefined) {
                assert.ok(c.low ? vals[i - 1] <= v : vals[i - 1] >= v, kind + ' ' + set + ' ' + c.k + ' sorted better first');
              }
            }
            const up = Lb.table(L, S, { kind: kind, set: set, sort: c.k, asc: true, qualified: q, reserves: true }).rows.find((r) => r.v[c.k] !== null && r.v[c.k] !== undefined);
            const last = s.rows.filter((r) => r.v[c.k] !== null && r.v[c.k] !== undefined).pop();
            if (up && last) assert.strictEqual(up.v[c.k], last.v[c.k], kind + ' ' + set + ' ' + c.k + ': asc flips it');
          }
        }
      }
    }
  });

  t('filters: team, league, position, qualified and reserves', () => {
    setup();
    const nyb = Lb.table(L, S, { kind: 'batting', set: 'standard', team: 'NYB', qualified: false });
    assert.ok(nyb.rows.length >= 9 && nyb.rows.every((r) => r.team === 'NYB' && r.mine));
    const ul = Lb.table(L, S, { kind: 'pitching', set: 'standard', league: 'UL', qualified: false });
    assert.ok(ul.rows.every((r) => L.byId(r.team).league === 'UL'));
    const ss = Lb.table(L, S, { kind: 'batting', set: 'advanced', pos: 'SS', qualified: false });
    assert.ok(ss.rows.length && ss.rows.every((r) => r.pos === 'SS'));
    const sp = Lb.table(L, S, { kind: 'pitching', set: 'advanced', pos: 'SP', qualified: false });
    assert.ok(sp.rows.length && sp.rows.every((r) => r.pos === 'SP'));
    const fss = Lb.table(L, S, { kind: 'fielding', pos: 'SS' });
    assert.ok(fss.rows.every((r) => S.fld[r.id].SS), 'fielding: anyone who played the position');
    const all = Lb.table(L, S, { kind: 'batting', set: 'standard', qualified: false }), qual = Lb.table(L, S, { kind: 'batting', set: 'standard', qualified: true });
    assert.ok(qual.rows.length < all.rows.length && qual.rows.every((r) => r.qualified));
    const act = Lb.table(L, S, { kind: 'ratings', set: 'hitters' }), res = Lb.table(L, S, { kind: 'ratings', set: 'hitters', reserves: true });
    assert.ok(act.rows.every((r) => r.status !== 'reserves') && res.rows.some((r) => r.status === 'reserves'));
    // The ratings views together are every player of the league: the 40-man rosters, plus emergency signings less releases
    // (R2.1d: a signing made room on the IL is a 41st player; the 20-day season's path decides whether one happens).
    const everyone = Lb.table(L, S, { kind: 'ratings', set: 'hitters', reserves: true }).rows.length + Lb.table(L, S, { kind: 'ratings', set: 'pitchers', reserves: true }).rows.length;
    const moved = (k) => S.moves.filter((m) => m.kind === k).length;
    // R2.2d: a player released to make room (staff.js drop) keeps their season's line and stays listed (staff.js's header), so a
    // release doesn't shorten the list; R2.2d's 20-day path is the first here with one (LAT, day 16).
    assert.strictEqual(everyone, 30 * 40 + moved('sign'));
  });

  t('a table\'s address parts round-trip; batting and pitching are qualified unless "all"', () => {
    const cases = [{ kind: 'batting', set: 'standard', sort: 'HR', team: 'NYB', qualified: false },
      { kind: 'pitching', set: 'advanced', sort: 'FIP', asc: true, league: 'UL', pos: 'SP', qualified: true },
      { kind: 'ratings', set: 'pitchers', sort: 'velocity', reserves: true }, { kind: 'fielding', set: 'standard', pos: 'CF' }];
    for (const c of cases) {
      const back = Lb.parseTable(Lb.tableParts(c));
      for (const k in c) assert.deepStrictEqual(back[k], c[k], JSON.stringify(c) + ' ' + k);
    }
    assert.strictEqual(Lb.parseTable([]).qualified, true);
    assert.strictEqual(Lb.parseTable(['batting', 'standard', 'all']).qualified, false);
    assert.strictEqual(Lb.parseTable(['ratings']).qualified, undefined);
  });

  t('cells as text', () => {
    assert.strictEqual(Lb.fmt({ k: 'AVG', dec: 3 }, 0.3125), '.313');
    assert.strictEqual(Lb.fmt({ k: 'OPS', dec: 3 }, 1.0456), '1.046');
    assert.strictEqual(Lb.fmt({ k: 'ERA', dec: 2 }, 3.456), '3.46');
    assert.strictEqual(Lb.fmt({ k: 'ip', dec: 1 }, 20 / 3), '6.2');
    assert.strictEqual(Lb.fmt({ k: 'HR' }, 12), '12');
    assert.strictEqual(Lb.fmt({ k: 'AVG', dec: 3 }, null), '–');
    assert.strictEqual(Lb.fmt({ k: 'pos', text: true }, 'SS'), 'SS');
  });

  t('standings: divisions, the wild card with its cut line, the whole league', () => {
    setup();
    const d = Lb.standings(L, S, 'divisions');
    assert.strictEqual(d.leagues.length, 2);
    for (const lg of d.leagues) {
      assert.strictEqual(lg.groups.length, 3);
      for (const g of lg.groups) { assert.strictEqual(g.rows.length, 5); assert.strictEqual(g.rows[0].gb, '–'); }
    }
    const w = Lb.standings(L, S, 'wildcard');
    for (const lg of w.leagues) {
      assert.strictEqual(lg.groups[0].rows.length, 3);
      assert.strictEqual(lg.groups[1].rows.length, 12);
      assert.strictEqual(lg.groups[1].cut, 3);
      const wc = lg.groups[1].rows;
      assert.ok(wc[0].GB <= 0 && wc[1].GB <= 0 && wc[2].GB === 0, 'above the line: ahead (GB 0 or less)');
      for (const r of wc.slice(3)) assert.ok(r.GB >= 0, 'below the line: behind');
    }
    const all = Lb.standings(L, S, 'league');
    for (const lg of all.leagues) {
      const rows = lg.groups[0].rows;
      assert.strictEqual(rows.length, 15);
      for (let i = 1; i < rows.length; i++) assert.ok(rows[i - 1].pct >= rows[i].pct);
    }
    assert.ok(d.leagues.some((lg) => lg.groups.some((g) => g.rows.some((r) => r.mine))), 'your team marked');
    assert.strictEqual(Lb.gbText(2.5), '2½');
    assert.strictEqual(Lb.gbText(-1), '+1');
    assert.strictEqual(Lb.gbText(0.5), '½');
  });

  t('scores: the latest day by default, your game first, the days around it; a game kept in full or not', () => {
    setup();
    const days = Lb.scoreDays(L, S);
    assert.strictEqual(days[days.length - 1], S.day - 1);
    const sc = Lb.scores(L, S);
    assert.strictEqual(sc.day, S.day - 1);
    assert.strictEqual(sc.next, null);
    assert.strictEqual(sc.prev, days[days.length - 2]);
    assert.ok(sc.games.length > 0 && sc.games.every((g) => g.runs && g.kept));
    if (sc.games.some((g) => g.mine)) assert.ok(sc.games[0].mine, 'your game first');
    const first = Lb.scores(L, S, days[0]);
    assert.strictEqual(first.prev, null);
    const old = first.games.find((g) => !g.mine);
    assert.ok(old && !old.kept && !old.W, 'an old game\'s box score is not kept');
    const mine = first.games.find((g) => g.mine);
    if (mine) assert.ok(mine.kept, 'your games are kept all season');
    const g = Lb.game(L, S, sc.games[0].id);
    assert.ok(g.box && g.box.teams.length === 2 && g.played);
    assert.ok(g.decisions.W && g.decisions.L, 'a decision for each side');
    assert.strictEqual(g.others.length, sc.games.length - 1);
    assert.strictEqual(Lb.game(L, S, String(sc.games[0].id)).others.length, sc.games.length - 1, 'an id from the address (a string)');
    assert.strictEqual(Lb.game(L, S, 'nope'), null);
    const future = L.schedule.games.find((x) => x.day > S.day);
    const fg = Lb.game(L, S, future.id);
    assert.ok(fg && !fg.played && !fg.box);
  });

  t('leaders: B3.stats\' categories plus WAR; each links to its full table sorted by it, whose top row is the leader', () => {
    setup();
    for (const scope of ['UL', 'DL', 'all']) {
      const ld = Lb.leaders(L, S, scope, 5);
      assert.strictEqual(ld.cats.length, B3.stats.CATS.bat.length + B3.stats.CATS.pit.length + 2);
      for (const c of ld.cats) {
        assert.ok(c.rows.length <= 5);
        if (!c.rows.length) continue;
        const o = Lb.parseTable(c.parts);
        assert.strictEqual(o.sort, c.k);
        const tb = Lb.table(L, S, o);
        assert.ok(tb.cols.some((x) => x.k === c.k), c.k + ' is a column of its table');
        assert.strictEqual(tb.rows[0].v[c.k], c.rows[0].value, scope + ' ' + c.k + ': the table\'s top is the leader\'s value');
      }
    }
  });

  t('a page for every player and every team', () => {
    setup();
    let n = 0;
    for (const x of Lb.all(L, S)) {
      const p = Lb.player(L, S, x.p.id);
      assert.ok(p && p.name && p.overall >= 20 && p.overall <= 99 && p.groups.length, x.p.id);
      assert.ok(p.pos === 'SP' || p.pos === 'RP' ? p.arsenal && p.arsenal.pitches.length : !p.arsenal);
      assert.ok(p.potential === null || p.potential > p.overall, 'potential shown only above the overall, the same everywhere');
      if (p.batting || p.pitching) n++;
    }
    assert.ok(n > 300);
    assert.strictEqual(Lb.player(L, S, 'p999999'), null);
    for (const tm of L.teams) {
      const pg = Lb.team(L, S, tm.id);
      assert.ok(pg.place && pg.place.rank >= 1 && pg.place.rank <= 5);
      assert.strictEqual(pg.roster.lineup.length, 9);
      assert.strictEqual(pg.roster.active, 26);
      assert.strictEqual(pg.games.length, 162);
      for (const k in pg.ranks) assert.ok(pg.ranks[k].rank >= 1 && pg.ranks[k].rank <= 30);
      assert.ok(pg.park.name && pg.park.fences.CF > 380);
    }
  });

  t('moves: newest first, the bullpen shuttle left out unless asked, in the same words as Manage Team\'s alerts', () => {
    setup();
    const m = Lb.moves(L, S, {}), all = Lb.moves(L, S, { shuttle: true });
    assert.ok(m.length > 0 && all.length > m.length);
    assert.ok(m.every((x) => !x.shuttle));
    for (let i = 1; i < all.length; i++) assert.ok(all[i - 1].day >= all[i].day);
    const inj = Lb.moves(L, S, { kind: 'injuries' });
    assert.ok(inj.every((x) => x.kind === 'IL' || x.kind === 'activate'));
    const nyb = Lb.moves(L, S, { team: 'NYB', shuttle: true });
    assert.ok(nyb.every((x) => x.team === 'NYB'));
    const al = B3.home.alerts(L, S, 'NYB').filter((a) => a.kind === 'move');
    for (const a of al) assert.ok(all.some((x) => x.text === a.text), 'the alert\'s words: ' + a.text);
  });

  t('the injured now, and search by name', () => {
    setup();
    const inj = Lb.injured(L, S);
    const now = Object.keys(S.inj).filter((id) => S.inj[id].back > S.day);
    assert.strictEqual(inj.length, now.length);
    for (let i = 1; i < inj.length; i++) assert.ok(inj[i - 1].back <= inj[i].back);
    const p = L.teams[5].org.regulars[2];
    const found = Lb.search(L, S, p.last.toLowerCase(), 8);
    assert.ok(found.some((x) => x.id === p.id), 'a player by his last name');
    const tm = Lb.search(L, S, L.teams[0].name, 8);
    assert.strictEqual(tm[0].kind, 'team');
    assert.strictEqual(Lb.search(L, S, '  ', 8).length, 0);
  });

  t('a pitcher\'s location grid counts every pitch, and a hitter has none', () => {
    setup();
    for (const id in S.pit) {
      const g = S.loc[id], n = Object.keys(g).reduce((a, k) => a + g[k].reduce((x, y) => x + y, 0), 0);
      assert.strictEqual(n, S.pit[id].P, 'pitches of ' + id);
    }
    const ace = Object.keys(S.pit).sort((a, b) => S.pit[b].P - S.pit[a].P)[0];
    const z = Lb.player(L, S, ace).zone;
    assert.strictEqual(z.n, S.pit[ace].P);
    assert.ok(Math.abs(z.types.reduce((a, t) => a + t.share, 0) - 1) < 1e-9);
    for (let i = 1; i < z.types.length; i++) assert.ok(z.types[i - 1].n >= z.types[i].n);
    assert.ok(z.zonePct > 30 && z.zonePct < 70, 'in the zone ' + z.zonePct);
    const hitter = L.teams[0].org.regulars[0];
    assert.strictEqual(Lb.player(L, S, hitter.id).zone, null);
    // the grid's cells: the middle of the plate at the zone's middle height is the middle cell; far outside is the corners
    const Zd = B3.data.ZONE, mid = (Zd.top + Zd.bottom) / 2;
    assert.strictEqual(B3.season.zoneCell(0, mid), 12);
    assert.strictEqual(B3.season.zoneCell(-5, 0), 0);
    assert.strictEqual(B3.season.zoneCell(5, 9), 24);
    assert.strictEqual(B3.season.zoneCell(Zd.halfWidth - 0.01, mid), 13);
    assert.strictEqual(B3.season.zoneCell(Zd.halfWidth + 0.01, mid), 14);
  });

  t('every column and rating names a Reference address', () => {
    const refs = Lb.REFS();
    assert.ok(refs.length > 60);
    for (const r of refs) assert.ok(/^(stats|ratings)\/[a-z0-9-]+$/.test(r), r);
    if (B3.reference && B3.reference.get) for (const r of refs) assert.ok(B3.reference.get(r), 'the Reference has ' + r);
  });
  t('SIERA (Session 61): in the pitching diagnostics, the league\'s by batters faced equals its ERA, a plausible spread', () => {
    setup();
    const tb = Lb.table(L, S, { kind: 'pitching', set: 'diagnostics', qualified: false });
    assert.ok(tb.cols.some((c) => c.k === 'siera' && c.low && c.ref === 'stats/siera'));
    let w = 0, sum = 0;
    for (const r of tb.rows) if (r.v.siera !== null && r.v.siera !== undefined) { w += S.pit[r.id].BF; sum += r.v.siera * S.pit[r.id].BF; 
      assert.ok(Number.isFinite(r.v.siera), r.id + ' ' + r.v.siera);
      // R2.4 step 3: the limits from 20 batters up (a reliever with 1 K and 6 BB of 18 batters read 12.2).
      if (S.pit[r.id].BF >= 20) assert.ok(r.v.siera > -2 && r.v.siera < 12, r.id + ' ' + r.v.siera);
    }
    assert.ok(w > 0, 'some pitchers have a SIERA');
    const C = B3.stats.constants(L, S);
    assert.ok(Math.abs(sum / w - C.ERA) < 0.02, 'league SIERA ' + (sum / w) + ' against ERA ' + C.ERA);
  });
};
