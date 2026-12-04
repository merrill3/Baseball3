// The calendar and Home's content (M3 step 3.1 task 1, Session 45): dates, the break, the season's end, and Home on Opening
// Day, an off day, mid-season, the All-Star break and after the last game (one season, about 45 s).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const C = B3.calendar;
  // The core runs in its own context, so its objects are compared as plain data.
  const same = (a, b, m) => assert.deepStrictEqual(JSON.parse(JSON.stringify(a)), b, m);

  t('calendar: Opening Day is Thursday, March 25, 2027, and every day\'s weekday matches the schedule\'s', () => {
    same(C.date(0), { y: 2027, m: 3, d: 25, wd: 3 });
    assert.strictEqual(C.iso(0), '2027-03-25');
    assert.strictEqual(C.label(0), 'Thu, Mar 25');
    assert.strictEqual(C.label(0, 'long'), 'Thursday, March 25');
    assert.strictEqual(C.label(0, 'full'), 'Thursday, March 25, 2027');
    assert.strictEqual(C.label(0, 'md'), 'Mar 25');
    assert.strictEqual(C.label(7, 'month'), 'April');
    for (let d = 0; d < 186; d++) assert.strictEqual(C.date(d).wd, B3.schedule.weekday(d), 'day ' + d);
    assert.strictEqual(C.iso(6), '2027-03-31');
    assert.strictEqual(C.iso(7), '2027-04-01');
  });

  t('calendar: the All-Star break is Monday, July 12 to Thursday, July 15; the last day is Sunday, September 26', () => {
    const L = { schedule: B3.schedule.make('cal-test') };
    same(L.schedule.breakDays, [109, 110, 111, 112]);
    assert.strictEqual(C.label(109, 'long'), 'Monday, July 12');
    assert.strictEqual(C.label(112, 'long'), 'Thursday, July 15');
    assert.strictEqual(L.schedule.days, 186);
    assert.strictEqual(C.label(185, 'long'), 'Sunday, September 26');
    assert.strictEqual(C.iso(186), '2027-09-27', 'tiebreaker days follow on');
  });

  t('calendar: dayOf round-trips, month ends and "a month later" (the calendar month, clamped at short months)', () => {
    for (let d = -40; d < 220; d++) {
      assert.strictEqual(C.dayOf(C.iso(d)), d);
      assert.strictEqual(C.dayOf(C.date(d)), d);
    }
    assert.strictEqual(C.monthEnd(0), 6);
    assert.strictEqual(C.iso(C.monthEnd(C.dayOf('2027-04-10'))), '2027-04-30');
    assert.strictEqual(C.iso(C.monthLater(0)), '2027-04-25');
    assert.strictEqual(C.iso(C.monthLater(C.dayOf('2027-08-31'))), '2027-09-30');
    assert.strictEqual(C.iso(C.monthLater(C.dayOf('2027-01-31'))), '2027-02-28');
    assert.strictEqual(C.iso(C.monthLater(C.dayOf('2027-12-15'))), '2028-01-15');
    assert.throws(() => C.dayOf('2027-02-30'), /no such date/);
    assert.throws(() => C.dayOf('April 1'), /2027-04-01/);
    assert.throws(() => C.date(1.5), /whole number/);
  });

  t('calendar: first pitches are 7:05 PM on weeknights, 4:05 PM on Saturdays and 1:35 PM on Sundays', () => {
    same(C.firstPitch(0), { min: 19 * 60 + 5, label: '7:05 PM' });
    same(C.firstPitch(2), { min: 16 * 60 + 5, label: '4:05 PM' });
    same(C.firstPitch(3), { min: 13 * 60 + 35, label: '1:35 PM' });
    for (let d = 0; d < 186; d++) assert.ok(/^\d{1,2}:\d\d (AM|PM)$/.test(C.firstPitch(d).label));
  });

  // Checks that hold on any morning.
  function always(L, S, c, id) {
    assert.strictEqual(c.team.id, id);
    assert.strictEqual(c.games.length, 162);
    assert.strictEqual(c.games.filter((g) => g.home).length, 81);
    for (let i = 0; i < 162; i++) {
      const g = c.games[i];
      assert.strictEqual(g.n, i + 1);
      if (i) assert.ok(g.day > c.games[i - 1].day, 'one game a day, in order');
      assert.strictEqual(g.date, C.iso(g.day));
      assert.strictEqual(g.rs === null, g.ra === null);
      assert.strictEqual(g.rs === null, g.day >= S.day, 'played exactly when its day has passed');
      if (g.rs !== null) assert.notStrictEqual(g.rs, g.ra);
    }
    const won = c.games.filter((g) => g.rs !== null && g.rs > g.ra).length + c.extra.filter((g) => g.rs !== null && g.rs > g.ra).length;
    assert.strictEqual(won, c.record.W);
    assert.strictEqual(c.played + c.extra.filter((g) => g.rs !== null).length, c.record.W + c.record.L);
    assert.strictEqual(c.played + c.left, 162);
    assert.strictEqual(c.division.length, 5);
    assert.strictEqual(c.division.filter((r) => r.me).length, 1);
    assert.strictEqual(c.division[c.place.rank - 1].id, id);
    assert.ok(c.news.length <= B3.home.NEWS_MAX);
    for (const n of c.news) assert.ok(typeof n.text === 'string' && n.text.length && typeof n.day === 'number', JSON.stringify(n));
    assert.strictEqual(c.alerts, B3.home.alerts(L, S, id).length);
    assert.strictEqual(c.alertParts.injured + c.alertParts.moves, c.alerts);
    for (const r of c.division) {
      assert.ok(r.recent.length <= 10);
      // Before any tiebreaker game, the last ten are the standings' last ten.
      if (S.phase === 'regular') {
        assert.strictEqual(r.recent.length, Math.min(10, S.teams[r.id].W + S.teams[r.id].L), 'the last ten games of ' + r.id);
        assert.strictEqual(r.recent.filter((g) => g.rs > g.ra).length + '-' + r.recent.filter((g) => g.rs < g.ra).length, r.last10);
      }
    }
    if (c.today.game) assert.strictEqual(c.today.game.time, C.firstPitch(c.today.game.day).label);
    for (const k of ['today', 'week', 'month']) {
      const r = c.reach[k];
      if (!r) continue;
      const n = c.games.filter((g) => g.day >= S.day && g.day < r.to).length;
      assert.strictEqual(r.games, n, k);
      assert.ok(r.to > S.day, k + ' plays at least one day');
    }
    assert.strictEqual(c.date, C.label(S.day, 'long'));
  }

  t('home: content on Opening Day, an off day, mid-season, the All-Star break and after the last game', () => {
    const L = B3.league.create('home-test');
    const id = 'BOS';
    const S = B3.season.create(L, { user: id });

    // Opening Day.
    let c = B3.home.content(L, S);
    always(L, S, c, id);
    same([c.record.W, c.record.L, c.record.pct, c.record.streak], [0, 0, '.000', '']);
    assert.strictEqual(c.today.kind, 'game');
    assert.strictEqual(c.today.game.day, 0);
    assert.strictEqual(c.number, 1);
    assert.strictEqual(c.reach.today.games, 1);
    assert.strictEqual(c.reach.today.to, 1);
    assert.strictEqual(c.reach.week.to, 7);
    assert.strictEqual(c.reach.month.to, C.monthLater(0));
    assert.strictEqual(c.reach.end.to, Infinity);
    assert.strictEqual(c.reach.end.games, 162);
    assert.ok(/Opening Day/.test(c.news[0].text));
    assert.ok(/tied for 1st/.test(c.place.text));
    assert.strictEqual(c.verdict, null);
    assert.strictEqual(c.alerts, 0);

    // The first off day: Sim today plays through the next game day.
    const days = c.games.map((g) => g.day);
    let off = 1;
    while (days.indexOf(off) >= 0) off++;
    B3.season.sim(L, S, { to: off });
    c = B3.home.content(L, S);
    always(L, S, c, id);
    assert.strictEqual(c.today.kind, 'off');
    assert.ok(c.today.game.day > off);
    assert.strictEqual(c.reach.today.to, c.today.game.day + 1);
    assert.strictEqual(c.reach.today.games, 1);
    assert.strictEqual(c.number, c.played + 1);

    // Mid-season.
    B3.season.sim(L, S, { to: 70 });
    c = B3.home.content(L, S);
    always(L, S, c, id);
    assert.ok(c.played > 50 && c.played < 70);
    assert.ok(['game', 'off'].indexOf(c.today.kind) >= 0);
    assert.strictEqual(c.record.pct, (c.record.W / (c.record.W + c.record.L)).toFixed(3).replace(/^0/, ''));
    assert.strictEqual(c.record.RS - c.record.RA, c.record.diff);
    assert.ok(c.reach.week.games >= 4 && c.reach.week.games <= 7);
    assert.ok(c.reach.month.games >= 22 && c.reach.month.games <= 31);
    if (c.place.rank > 1) assert.ok(c.place.gb >= 0 && /back|tied/.test(c.place.text));
    for (const a of B3.home.alerts(L, S, id)) {
      assert.ok(a.kind === 'injury' || a.kind === 'move');
      if (a.kind === 'injury') assert.ok(S.inj[a.id] && S.inj[a.id].team === id);
      else assert.ok(a.day >= S.day - B3.home.ALERT_DAYS);
    }

    // The All-Star break.
    B3.season.sim(L, S, { to: 110 });
    c = B3.home.content(L, S);
    always(L, S, c, id);
    assert.strictEqual(c.today.kind, 'break');
    assert.ok(/All-Star break: no games until Friday, July 16/.test(c.news[0].text));
    assert.ok(c.today.game.day >= 113);

    // The last day, then the season over.
    B3.season.sim(L, S, { to: 185 });
    c = B3.home.content(L, S);
    assert.ok(c.news.some((n) => /last day of the regular season/.test(n.text)));
    assert.strictEqual(c.reach.week.to, 186, 'a week stops at the regular season\'s end');
    B3.season.sim(L, S);
    c = B3.home.content(L, S);
    always(L, S, c, id);
    assert.strictEqual(c.phase, 'done');
    assert.strictEqual(c.today.kind, 'over');
    same([c.played, c.left, c.number], [162, 0, 162]);
    same(c.reach, { today: null, week: null, month: null, end: null });
    const post = S.post.leagues[L.byId(id).league];
    const kind = post.division.indexOf(id) >= 0 ? 'division' : post.wild.indexOf(id) >= 0 ? 'wild' : 'missed';
    assert.strictEqual(c.verdict.kind, kind);
    if (kind === 'missed') assert.ok(/^Missed the postseason (by \d+½? games?|in a tiebreaker)$/.test(c.verdict.text), c.verdict.text);
    assert.ok(/regular season is over/.test(c.news[0].text));
    // Every team's Home works on the season's last morning.
    for (const tm of L.teams) always(L, S, B3.home.content(L, S, tm.id), tm.id);
    // The plain-data rule: content is JSON-safe apart from "to the end"'s Infinity.
    JSON.stringify(c);
  });

  t('home: news finds milestones, feats and streaks in the kept box scores', () => {
    const L = B3.league.create('home-news');
    const S = B3.season.create(L, { user: 'NYB' });
    B3.season.sim(L, S, { days: 3 });
    const day = S.boxes[S.boxes.length - 1];
    const bt = day.games[0].box.teams[0];
    const hitter = bt.batting[0];
    Object.assign(hitter, { H: 4, '2B': 1, '3B': 1, HR: 3 });
    S.bat[hitter.id].HR = 30; // his third homer of the day took him past 30
    S.teams[L.teams[4].id].streak = -8;
    const n = B3.home.news(L, S, { max: 50 });
    assert.ok(n.some((x) => x.kind === 'milestone' && x.text.indexOf(hitter.name + ' (' + (bt.code || bt.id) + ') reached 30 home runs') === 0), JSON.stringify(n));
    assert.ok(n.some((x) => x.kind === 'feat' && /hit 3 home runs in a game/.test(x.text)));
    assert.ok(n.some((x) => x.kind === 'streak' && x.text === 'The ' + L.teams[4].full + ' have lost 8 in a row.'));
    assert.ok(n.filter((x) => x.kind === 'injury').length <= 2);
    for (let i = 1; i < n.length; i++) assert.ok(n[i].day <= n[i - 1].day, 'newest first');
  });
};
