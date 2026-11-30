// Session 42c: the content model both looks (the pennant, the jersey) read. The same file sits in docs/look/pennant/ and
// docs/look/jersey/ so each folder opens on its own; in step 3.1 it would be one shared module (notes.md, "What a
// customizable Home would need"). It reads window.LOOK_DATA (gen-data.js: the game's own season sim) and knows nothing
// about drawing. Adapted from 42b's season model (docs/look/seam/seam.js), so the four looks show the same content.
var LOOK = (function () {
  'use strict';
  var D = window.LOOK_DATA;
  var TEAMS = {}; D.teams.forEach(function (t) { TEAMS[t.id] = t; });

  // ---------- Color: WCAG luminance and contrast ----------
  function hex(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function css(c, a) { c = c.map(function (v) { return Math.max(0, Math.min(255, Math.round(v))); }); return a === undefined ? 'rgb(' + c.join(',') + ')' : 'rgba(' + c.join(',') + ',' + a + ')'; }
  function lum(c) { var v = c.map(function (x) { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; }
  function contrast(a, b) { var A = lum(a), B = lum(b); return (Math.max(A, B) + 0.05) / (Math.min(A, B) + 0.05); }
  function mix(a, b, t) { return a.map(function (v, i) { return v + (b[i] - v) * t; }); }
  var WHITE = [255, 255, 255], BLACK = [0, 0, 0];
  // Move color c toward black or white (whichever gains contrast) until it stands `min`:1 against bg.
  function against(c, bg, min) {
    var to = lum(bg) > 0.18 ? BLACK : WHITE, t = 0, out = c;
    while (contrast(out, bg) < min && t < 1) { t += 0.02; out = mix(c, to, t); }
    return out;
  }
  // The near-white or near-black ink, tinted by bg, that reads better on it.
  function inkOn(bg) {
    var light = mix(bg, WHITE, 0.93), dark = mix(bg, BLACK, 0.85);
    return contrast(bg, light) >= contrast(bg, dark) ? light : dark;
  }

  // ---------- The calendar (mockup only; day 0 is Thursday, March 25, 2027, the plan check's example) ----------
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function dateOf(day) { return new Date(Date.UTC(2027, 2, 25 + day)); }
  function fmt(day, o) {
    var d = dateOf(day), m = MONTHS[d.getUTCMonth()], w = DAYS[d.getUTCDay()];
    if (o === 'short') return w.slice(0, 3) + ', ' + m.slice(0, 3) + ' ' + d.getUTCDate();
    if (o === 'md') return m + ' ' + d.getUTCDate();
    if (o === 'mon') return m.slice(0, 3);
    return w + ', ' + m + ' ' + d.getUTCDate();
  }
  function iso(day) { return dateOf(day).toISOString().slice(0, 10); }
  function dayOfIso(s) { return Math.round((Date.parse(s + 'T00:00:00Z') - Date.UTC(2027, 2, 25)) / 864e5); }
  function timeOf(day) { var w = dateOf(day).getUTCDay(); return w === 0 ? '1:35 PM' : w === 6 ? '4:05 PM' : '7:05 PM'; }
  function divName(t) { return t.division.replace('-', ' '); }

  // ---------- One season, read at any day ----------
  function season(seed) {
    var S = D.seasons[seed], cache = {};
    function games(id) {
      if (cache[id]) return cache[id];
      var out = [];
      S.games.forEach(function (g, i) {
        if (g[1] !== id && g[2] !== id) return;
        var home = g[2] === id, r = S.results[i];
        out.push({ n: out.length + 1, day: g[0], opp: home ? g[1] : g[2], home: home,
          rs: r ? r[home ? 1 : 0] : null, ra: r ? r[home ? 0 : 1] : null });
      });
      out.forEach(function (g, i) { // series: consecutive games against the same team in the same park
        var a = i; while (a > 0 && out[a - 1].opp === g.opp && out[a - 1].home === g.home && g.day - out[a - 1].day <= 1 + (i - a)) a--;
        g.sIdx = i - a + 1;
      });
      out.forEach(function (g, i) { var b = i; while (b + 1 < out.length && out[b + 1].opp === g.opp && out[b + 1].home === g.home && out[b + 1].sIdx === out[b].sIdx + 1) b++; g.sLen = out[b].sIdx; });
      return (cache[id] = out);
    }
    function played(id, day) { return games(id).filter(function (g) { return g.day < day; }); }
    function record(id, day) { var w = 0, l = 0; played(id, day).forEach(function (g) { if (g.rs > g.ra) w++; else l++; }); return [w, l]; }
    function division(id, day) {
      var t = TEAMS[id];
      var rows = D.teams.filter(function (x) { return x.division === t.division; }).map(function (x) {
        var r = record(x.id, day); return { id: x.id, W: r[0], L: r[1], pct: r[0] + r[1] ? r[0] / (r[0] + r[1]) : 0 };
      });
      rows.sort(function (a, b) { return b.pct - a.pct || b.W - a.W || (TEAMS[a.id].name < TEAMS[b.id].name ? -1 : 1); });
      var lead = rows[0];
      rows.forEach(function (r) { r.GB = ((lead.W - r.W) + (r.L - lead.L)) / 2; r.last = played(r.id, day).slice(-10); });
      return rows;
    }
    function streak(id, day) {
      var p = played(id, day), n = 0, kind = null;
      for (var i = p.length - 1; i >= 0; i--) { var w = p[i].rs > p[i].ra; if (kind === null) kind = w; if (w !== kind) break; n++; }
      return { n: n, win: kind };
    }
    function news(day, me) {
      var out = [], y = day - 1;
      while (y >= 0 && !S.games.some(function (g) { return g[0] === y; })) y--;
      if (day === 0) out.push({ t: null, s: 'Opening Day: all 30 teams play, the first of 2,430 games.' });
      var big = null;
      S.games.forEach(function (g, i) { if (g[0] === y && S.results[i]) { var r = S.results[i], m = Math.abs(r[0] - r[1]); if (!big || m > big.m) big = { g: g, r: r, m: m }; } });
      if (big && big.m >= 7) {
        var hw = big.r[1] > big.r[0], wi = hw ? big.g[2] : big.g[1], lo = hw ? big.g[1] : big.g[2];
        out.push({ t: wi, s: 'The ' + TEAMS[wi].name + ' beat the ' + TEAMS[lo].name + ' ' + Math.max(big.r[0], big.r[1]) + '-' + Math.min(big.r[0], big.r[1]) + ' ' + (day - y === 1 ? 'yesterday' : 'on ' + fmt(y, 'md')) + '.' });
      }
      var hot = null;
      D.teams.forEach(function (t) { var s = streak(t.id, day); if (s.win && s.n >= 5 && (!hot || s.n > hot.n)) hot = { id: t.id, n: s.n }; });
      var WORDS = ['', '', '', '', '', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
      if (hot) out.push({ t: hot.id, s: 'The ' + TEAMS[hot.id].city + ' ' + TEAMS[hot.id].name + ' have won ' + (WORDS[hot.n] || hot.n) + ' in a row.' });
      if (day > 1) {
        D.teams.forEach(function (t) {
          if (out.length >= 4) return;
          var now = division(t.id, day)[0], before = division(t.id, y)[0];
          if (now.id === t.id && before.id !== t.id && now.GB === 0) out.push({ t: t.id, s: 'The ' + t.name + ' take first place in the ' + divName(t) + '.' });
        });
      }
      var pos = function (x) { return x.pos === 'SP' ? ' starter ' : x.pos === 'RP' ? ' reliever ' : ' ' + x.pos + ' '; };
      var inj = S.inj.filter(function (x) { return x.day <= y && x.day >= y - 3 && x.team !== me && (x.pos === 'SP' || x.list === 'IL60' || x.season); });
      inj.slice(-3).reverse().forEach(function (x) {
        if (out.length >= 4) return;
        out.push({ t: x.team, s: TEAMS[x.team].city + pos(x) + x.who + (x.season ? ' is out for the season' : ' goes to the ' + x.list.replace('IL', '') + '-day injured list') + ': ' + x.what + '.' });
      });
      if (day === 0) S.inj.filter(function (x) { return x.day === 0 && x.team !== me; }).slice(0, 2).forEach(function (x) {
        out.push({ t: x.team, s: TEAMS[x.team].city + pos(x) + x.who + ' opens the season on the injured list: ' + x.what + '.' });
      });
      return out.slice(0, 4);
    }
    function alerts(id, day) { return S.inj.filter(function (x) { return x.team === id && x.day < day && day <= x.day + x.days; }); }
    // The season's end for a team: its place and the postseason (division winners, then three wild cards a league).
    function verdict(id) {
      var t = TEAMS[id], end = S.days + 2, rows = division(id, end), me = rows.filter(function (r) { return r.id === id; })[0];
      if (rows[0].id === id) return { kind: 'division', line: 'Won the ' + divName(t), short: divName(t) + ' champions' };
      var winners = {}; D.teams.forEach(function (x) { if (x.league === t.league) winners[division(x.id, end)[0].id] = 1; });
      var wc = D.teams.filter(function (x) { return x.league === t.league && !winners[x.id]; }).map(function (x) {
        var r = record(x.id, end); return { id: x.id, W: r[0], L: r[1] };
      }).sort(function (a, b) { return (b.W - b.L) - (a.W - a.L); });
      var i = wc.map(function (r) { return r.id; }).indexOf(id);
      if (i < 3) return { kind: 'wild', line: 'In the postseason: the ' + ['1st', '2nd', '3rd'][i] + ' wild card', short: ['First', 'Second', 'Third'][i] + ' wild card' };
      var gb = ((wc[2].W - me.W) + (me.L - wc[2].L)) / 2;
      return { kind: 'out', line: 'Missed the postseason by ' + gb + (gb === 1 ? ' game' : ' games'), short: 'Missed by ' + gb };
    }
    return { S: S, games: games, played: played, record: record, division: division, news: news, alerts: alerts, streak: streak, verdict: verdict };
  }

  // The day on which a team's game n+1 is played (n games done); n <= 0 is Opening Day, n >= 162 the season over.
  function dayAtGame(se, id, n) {
    var g = se.games(id);
    if (n <= 0) return 0;
    if (n >= g.length) return se.S.days + 2;
    return g[n].day;
  }
  // How far each sim reaches from day `day`: the last day it plays and the games it covers (for the team).
  function reach(se, id, day) {
    var g = se.games(id), next = g.filter(function (x) { return x.day >= day; }), today = next[0];
    function upto(lastDay) { var n = next.filter(function (x) { return x.day <= lastDay; }); return { last: lastDay, games: n.length, to: n.length ? n[n.length - 1] : null }; }
    var end = se.S.days - 1;
    return {
      today: upto(today ? today.day : day),
      week: upto(day + 6),
      month: upto(day + 29),
      end: upto(end),
      next: today || null
    };
  }

  return { D: D, TEAMS: TEAMS, hex: hex, css: css, lum: lum, contrast: contrast, mix: mix, against: against, inkOn: inkOn, WHITE: WHITE, BLACK: BLACK,
    fmt: fmt, iso: iso, dayOfIso: dayOfIso, dateOf: dateOf, timeOf: timeOf, divName: divName, season: season, dayAtGame: dayAtGame, reach: reach };
})();
