// Session 44, jersey B (the fabric): Home's content at any day, gathered in one place and drawn by nothing.
// It reads ../model.js (LOOK) and adds only what this mockup's Home needs beyond it (the off day, the sims' quick picks).
// No DOM here: in step 3.1 this is the shape of js/core/home.js, shared by every Home style. Mockup only.
var HOME = (function () {
  'use strict';
  var T = LOOK.TEAMS;
  function ord(n) { return n + (n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th'); }
  function gbNum(x) { return x === 0 ? '–' : String(x); }

  // Everything Home shows on `day` for team `me` (season `se` from LOOK.season).
  function content(se, me, day) {
    var all = se.games(me), lastDay = all[all.length - 1].day, team = T[me];
    // The 162-game list every style draws: games to come have rs and ra null.
    var games = all.map(function (g) {
      var done = g.day < day;
      return { n: g.n, day: g.day, home: g.home, opp: g.opp, rs: done ? g.rs : null, ra: done ? g.ra : null, sIdx: g.sIdx, sLen: g.sLen };
    });
    var played = games.filter(function (g) { return g.rs !== null; }).length;
    var next = games[played] || null;
    var rec = se.record(me, day), rows = se.division(me, day);
    var i = rows.map(function (r) { return r.id; }).indexOf(me), mine = rows[i];
    var gb = i === 0 ? (rows[1].GB === 0 ? 'tied for first' : rows[1].GB + ' up') : mine.GB + ' back';
    var c = {
      me: me, team: team, day: day, lastDay: lastDay, games: games, played: played, left: 162 - played,
      rec: rec, rank: i + 1, place: ord(i + 1), gb: gb, gbShort: i === 0 ? (rows[1].GB === 0 ? 'tied' : rows[1].GB + ' up') : mine.GB + ' GB',
      divName: LOOK.divName(team), div: rows, news: se.news(day, me), alerts: se.alerts(me, day),
      next: next, isToday: !!next && next.day === day, over: !next, verdict: next ? null : se.verdict(me)
    };
    c.reach = next ? LOOK.reach(se, me, day) : null;
    return c;
  }
  function matchup(c, g) {
    g = g || c.next; var o = T[g.opp];
    return g.home ? o.name + ' at ' + c.team.name : c.team.name + ' at ' + o.name;
  }
  function park(c, g) { g = g || c.next; return T[g.home ? c.me : g.opp].park; }
  // Games team plays from c.day through `to` (inclusive), with how many at home.
  function count(c, to) {
    var g = c.games.filter(function (x) { return x.day >= c.day && x.day <= to; });
    return { n: g.length, home: g.filter(function (x) { return x.home; }).length, last: g.length ? g[g.length - 1] : null };
  }
  // Index (0-161) of the last game played by the end of day `to`, or -1.
  function lastIndex(c, to) { var j = -1; c.games.forEach(function (g, i) { if (g.day <= to) j = i; }); return j; }
  // The quick picks of "Sim to a date" (docs/plan.md step 3.1's list).
  function picks(c) {
    if (!c.next) return [];
    var out = [], seen = {}, day = c.day, last = c.lastDay, g = c.games, i = c.played;
    function add(d, label) { if (d < day || d > last) return; if (seen[d]) { (seen[d].also = seen[d].also || []).push(label); return; } out.push(seen[d] = { day: d, label: label }); }
    add(g[Math.min(161, i + (g[i].sLen - g[i].sIdx))].day, 'End of this series');
    var gameDays = {}; g.forEach(function (x) { gameDays[x.day] = 1; });
    for (var d = day + 1; d <= last; d++) if (!gameDays[d]) { add(d - 1, 'Up to the next off day'); break; }
    add(108, 'The All-Star break');
    var dt = LOOK.dateOf(day), eom = function (k) { return LOOK.dayOfIso(new Date(Date.UTC(2027, dt.getUTCMonth() + k + 1, 0)).toISOString().slice(0, 10)); };
    add(eom(0), 'End of ' + LOOK.fmt(eom(0), 'md').split(' ')[0]);
    add(eom(1), 'End of ' + LOOK.fmt(eom(1), 'md').split(' ')[0]);
    add(last, 'The last day');
    return out.sort(function (a, b) { return a.day - b.day; });
  }
  return { content: content, matchup: matchup, park: park, count: count, lastIndex: lastIndex, picks: picks, ord: ord, gbNum: gbNum };
})();
