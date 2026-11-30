// The seam (Session 42b): the proposal's page logic. Not the game's code: it reads window.SEAM_DATA (data.js,
// written by gen-data.js from the game's own season sim) and draws Home, a Library page and a popup.
// SEAM.theme turns a team's two colors into the CSS tokens of seam.css; SEAM.drawSeam draws the seismograph as the
// edge between the two colors. Everything here is Claude's default (notes.md lists the decisions).
var SEAM = (function () {
  'use strict';
  var D = window.SEAM_DATA;
  var TEAMS = {}; D.teams.forEach(function (t) { TEAMS[t.id] = t; });
  var LG = { 'United League': 'UL', 'Diamond League': 'DL' };

  // ---------- Color: WCAG luminance and contrast ----------
  function hex(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); }
  function css(c, a) { c = c.map(function (v) { return Math.max(0, Math.min(255, Math.round(v))); }); return a === undefined ? 'rgb(' + c.join(',') + ')' : 'rgba(' + c.join(',') + ',' + a + ')'; }
  function lum(c) { var v = c.map(function (x) { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; }
  function contrast(a, b) { var A = lum(a), B = lum(b); return (Math.max(A, B) + 0.05) / (Math.min(A, B) + 0.05); }
  function mix(a, b, t) { return a.map(function (v, i) { return v + (b[i] - v) * t; }); }
  var WHITE = [255, 255, 255], BLACK = [0, 0, 0];

  // A color with readable text on it: the ink is a near-white or near-black tinted by the color, whichever reads
  // better; if body text (4.5:1) still fails, the color moves only as far as it must, away from its ink.
  function readable(bg) {
    var light = mix(bg, WHITE, 0.94), dark = mix(bg, BLACK, 0.86);
    var ink = contrast(bg, light) >= contrast(bg, dark) ? light : dark, out = bg, t = 0;
    while (contrast(out, ink) < 4.5 && t < 0.5) { t += 0.02; out = mix(bg, ink === light ? BLACK : WHITE, t); }
    var soft = mix(ink, out, 0.24);
    if (contrast(out, soft) < 4.5) soft = mix(ink, out, 0.12);
    return { bg: out, ink: ink, soft: soft, moved: t };
  }

  // ---------- The theme: tokens from a team's two colors ----------
  // o.road: the poster wears the second color on top (home and road); o.scheme: 'light' | 'dark'.
  function theme(id, o) {
    o = o || {};
    var tm = TEAMS[id], c0 = hex(tm.colors[0]), c1 = hex(tm.colors[1]);
    var dim = function (c) { return o.scheme === 'dark' && lum(c) > 0.4 ? mix(c, BLACK, 0.16) : c; };
    var T = readable(dim(o.road ? c1 : c0)), B = readable(dim(o.road ? c0 : c1));
    var paper = o.scheme === 'dark' ? [19, 21, 24] : [245, 243, 238];
    var paper2 = o.scheme === 'dark' ? [31, 34, 39] : [235, 232, 224];
    var pInk = o.scheme === 'dark' ? [233, 231, 226] : [25, 27, 31];
    // The accent on paper: whichever team color reads better on it, moved toward the paper's ink until 3:1.
    var acc = contrast(c0, paper) >= contrast(c1, paper) ? c0 : c1, at = 0, accent = acc;
    while (contrast(accent, paper) < 3 && at < 0.6) { at += 0.04; accent = mix(acc, pInk, at); }
    var H = readable(dim(c0));
    var close = contrast(T.bg, B.bg) < 1.5;
    var ink = mix(c0, BLACK, 0.82);
    var tok = {
      '--team0': css(c0), '--team1': css(c1),
      '--top': css(T.bg), '--top-ink': css(T.ink), '--top-soft': css(T.soft), '--top-line': css(T.ink, 0.34),
      '--bottom': css(B.bg), '--bottom-ink': css(B.ink), '--bottom-soft': css(B.soft), '--bottom-line': css(B.ink, 0.24),
      '--go': css(B.bg), '--go-ink': css(B.ink), '--go-ring': close ? css(T.ink, 0.85) : css(B.bg),
      '--edge': close ? css(T.ink, 0.55) : 'transparent',
      '--ink': css(ink), '--ink-text': 'rgba(255,255,255,.66)', '--ink-on': '#ffffff',
      '--paper': css(paper), '--paper-2': css(paper2), '--paper-ink': css(pInk), '--paper-soft': css(mix(pInk, paper, 0.38)),
      '--paper-line': css(mix(pInk, paper, 0.84)),
      '--accent': css(accent), '--accent-ink': css(readable(accent).ink),
      '--head': css(H.bg), '--head-ink': css(H.ink), '--head-soft': css(H.soft)
    };
    tok.info = { close: close, topMoved: T.moved, bottomMoved: B.moved, accentMoved: at };
    return tok;
  }
  function apply(tok) { var s = document.documentElement.style; for (var k in tok) if (k[0] === '-') s.setProperty(k, tok[k]); }
  function chip(id) { var c = TEAMS[id].colors; return '<span class="chip" style="background:linear-gradient(135deg,' + c[0] + ' 50%,' + c[1] + ' 50%)"></span>'; }

  // ---------- The season, derived from the data at any day ----------
  // Day 0 is Thursday, March 25, 2027 (the plan check's example calendar).
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function dateOf(day) { return new Date(Date.UTC(2027, 2, 25 + day)); }
  function fmt(day, o) {
    var d = dateOf(day), m = MONTHS[d.getUTCMonth()], w = DAYS[d.getUTCDay()];
    if (o === 'short') return w.slice(0, 3) + ', ' + m.slice(0, 3) + ' ' + d.getUTCDate();
    if (o === 'md') return m + ' ' + d.getUTCDate();
    return w + ', ' + m + ' ' + d.getUTCDate();
  }
  function iso(day) { return dateOf(day).toISOString().slice(0, 10); }
  function dayOfIso(s) { return Math.round((Date.parse(s + 'T00:00:00Z') - Date.UTC(2027, 2, 25)) / 864e5); }
  function timeOf(day) { var w = dateOf(day).getUTCDay(); return w === 0 ? '1:35 PM' : w === 6 ? '4:05 PM' : '7:05 PM'; }

  function season(seed) {
    var S = D.seasons[seed], mine = {};
    function games(id) {
      if (mine[id]) return mine[id];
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
      return (mine[id] = out);
    }
    function played(id, day) { return games(id).filter(function (g) { return g.day < day; }); }
    function record(id, day) { var w = 0, l = 0; played(id, day).forEach(function (g) { if (g.rs > g.ra) w++; else l++; }); return [w, l]; }
    function division(id, day) {
      var t = TEAMS[id];
      var rows = D.teams.filter(function (x) { return x.league === t.league && x.division === t.division; }).map(function (x) {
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
    // The league's news on a day: real events from the data (a blowout, a streak, a new division leader, the injured list).
    function news(day, me) {
      var out = [], y = day - 1;
      while (y >= 0 && !S.games.some(function (g) { return g[0] === y; })) y--;
      if (day === 0) out.push('Opening Day: all 30 teams play, the first of 2,430 games.');
      var big = null;
      S.games.forEach(function (g, i) { if (g[0] === y && S.results[i]) { var r = S.results[i], m = Math.abs(r[0] - r[1]); if (!big || m > big.m) big = { g: g, r: r, m: m }; } });
      if (big && big.m >= 7) {
        var hw = big.r[1] > big.r[0], wi = hw ? big.g[2] : big.g[1], lo = hw ? big.g[1] : big.g[2];
        out.push('The ' + TEAMS[wi].name + ' beat the ' + TEAMS[lo].name + ' ' + Math.max(big.r[0], big.r[1]) + '-' + Math.min(big.r[0], big.r[1]) + ' ' + (day - y === 1 ? 'yesterday' : 'on ' + fmt(y, 'md')) + '.');
      }
      var hot = null;
      D.teams.forEach(function (t) { var s = streak(t.id, day); if (s.win && s.n >= 5 && (!hot || s.n > hot.n)) hot = { id: t.id, n: s.n }; });
      var WORDS = ['', '', '', '', '', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
      if (hot) out.push('The ' + TEAMS[hot.id].city + ' ' + TEAMS[hot.id].name + ' have won ' + (WORDS[hot.n] || hot.n) + ' in a row.');
      if (day > 1) {
        D.teams.forEach(function (t) {
          if (out.length >= 4) return;
          var now = division(t.id, day)[0], before = division(t.id, y)[0];
          if (now.id === t.id && before.id !== t.id && now.GB === 0 && TEAMS[now.id].division && t.id === now.id)
            out.push('The ' + TEAMS[t.id].name + ' take first place in the ' + t.division.replace('-', ' ') + '.');
        });
      }
      var inj = S.inj.filter(function (x) { return x.day <= y && x.day >= y - 3 && x.team !== me && (x.pos === 'SP' || x.list === 'IL60' || x.season); });
      inj.slice(-3).reverse().forEach(function (x) {
        if (out.length >= 4) return;
        var t = TEAMS[x.team];
        out.push(t.city + (x.pos === 'SP' ? ' starter ' : x.pos === 'RP' ? ' reliever ' : ' ' + x.pos + ' ') + x.who + (x.season ? ' is out for the season' : ' goes to the ' + x.list.replace('IL', '') + '-day injured list') + ': ' + x.what + '.');
      });
      if (day === 0) S.inj.filter(function (x) { return x.day === 0 && x.team !== me; }).slice(0, 2).forEach(function (x) {
        out.push(TEAMS[x.team].city + (x.pos === 'SP' ? ' starter ' : x.pos === 'RP' ? ' reliever ' : ' ' + x.pos + ' ') + x.who + ' opens the season on the injured list: ' + x.what + '.');
      });
      return out.slice(0, 4);
    }
    function alerts(id, day) {
      return S.inj.filter(function (x) { return x.team === id && x.day < day && day <= x.day + x.days; });
    }
    function lastDay() { return S.days - 1; }
    return { S: S, games: games, played: played, record: record, division: division, news: news, alerts: alerts, streak: streak, lastDay: lastDay };
  }

  // Where a moment sits: the day before the team's game n+1 is played (so n games are done and game n+1 is today).
  function dayAtGame(se, id, n) {
    var g = se.games(id);
    if (n <= 0) return 0;
    if (n >= g.length) return se.S.days + 2;
    return g[n].day;
  }

  // ---------- The seismograph as the seam ----------
  // games: the team's 162 { day, home, rs, ra }; o: { day (today), width, run, cap, ticks, preview: lastDay, grow: from n,
  // months: true, tag: text, ahead: [from, to] }. Wins lift the edge into the top color; losses drop it into the bottom.
  var NS = 'http://www.w3.org/2000/svg';
  function el(p, t, a, txt) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (txt !== undefined) e.textContent = txt; p.appendChild(e); return e; }
  function drawSeam(box, games, o) {
    var W = o.width || box.clientWidth || 390, run = o.run, cap = o.cap, half = run * cap + 4;
    var monthsH = o.months ? 18 : 0, H = half * 2 + monthsH, base = half, gw = W / games.length;
    box.innerHTML = '';
    var svg = el(box, 'svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, role: 'img', 'aria-label': o.label || 'Your season, one bar a game' });
    // the two fields (the band itself, so the svg works on any background)
    el(svg, 'rect', { x: 0, y: 0, width: W, height: base, class: 'l' });
    el(svg, 'rect', { x: 0, y: base, width: W, height: H - base, class: 'w' });
    var next = -1, edge = 'M0,' + base;
    games.forEach(function (g, i) {
      var x = i * gw, done = g.day < o.day && g.rs !== null;
      if (done) {
        var win = g.rs > g.ra, h = Math.min(Math.abs(g.rs - g.ra), cap) * run;
        var r = el(svg, 'rect', { x: x.toFixed(2), y: win ? base - h : base, width: (gw + 0.6).toFixed(2), height: h, class: (win ? 'w' : 'l') + (o.grow !== undefined && i >= o.grow ? ' grow' : '') });
        if (o.grow !== undefined && i >= o.grow) r.style.animationDelay = ((i - o.grow) * (o.stagger || 0)) + 'ms';
        el(r, 'title', {}, fmt(g.day, 'short') + ' · ' + (win ? 'W ' : 'L ') + g.rs + '-' + g.ra + (g.home ? ' vs ' : ' at ') + TEAMS[g.opp].name);
        var y = win ? base - h : base + h;
        edge += ' L' + x.toFixed(1) + ',' + y + ' L' + (x + gw).toFixed(1) + ',' + y;
      } else {
        if (next < 0) next = i;
        edge += ' L' + (x + gw).toFixed(1) + ',' + base;
        var cx = x + gw / 2, len = g.home ? o.ticks : o.ticks * 0.5;
        var ahead = o.ahead && g.day >= o.ahead[0] && g.day <= o.ahead[1];
        var grp = el(svg, 'g', ahead ? { class: 'ahead' } : {});
        el(grp, 'line', { x1: cx, x2: cx, y1: base - len, y2: base, class: 'tick-t', 'stroke-width': Math.min(1.2, gw * 0.55) });
        el(grp, 'line', { x1: cx, x2: cx, y1: base, y2: base + len, class: 'tick-b', 'stroke-width': Math.min(1.2, gw * 0.55) });
        el(grp, 'title', {}, fmt(g.day, 'short') + (g.home ? ' vs ' : ' at ') + TEAMS[g.opp].name);
      }
    });
    el(svg, 'path', { d: edge, class: 'edge', fill: 'none' });
    if (o.ahead && next >= 0) { // the sim's reach, a band from today to its last game
      var last = next; games.forEach(function (g, i) { if (g.day <= o.ahead[1] && i >= next) last = i; });
      var x0 = next * gw, x1 = (last + 1) * gw;
      el(svg, 'rect', { x: x0, y: base - half + 2, width: x1 - x0, height: half - 2, class: 'band-t' });
      el(svg, 'rect', { x: x0, y: base, width: x1 - x0, height: half - 2, class: 'band-b' });
    }
    if (next >= 0 && o.needle !== false) { // today
      var nx = next * gw + gw / 2;
      el(svg, 'line', { x1: nx, x2: nx, y1: base - half + 3, y2: base, class: 'needle-t', 'stroke-width': 2 });
      el(svg, 'line', { x1: nx, x2: nx, y1: base, y2: base + half - 3, class: 'needle-b', 'stroke-width': 2 });
      if (o.tag) { var right = nx < W - 120; el(svg, 'text', { x: right ? nx + 6 : nx - 6, y: base - half + 13, class: 'tag', 'text-anchor': right ? 'start' : 'end' }, o.tag); }
    } else if (next < 0 && o.tag) {
      el(svg, 'text', { x: W - 6, y: base - half + 13, class: 'tag', 'text-anchor': 'end' }, o.tag);
    }
    if (o.months) {
      var seen = {};
      games.forEach(function (g, i) {
        var m = dateOf(g.day).getUTCMonth();
        if (seen[m] || (m === 2)) return; seen[m] = 1;
        el(svg, 'text', { x: i * gw + 2, y: H - 4, class: 'month' }, MONTHS[m].slice(0, 3).toUpperCase());
      });
    }
    return { next: next, gw: gw };
  }

  // A team's last ten as a tiny seam in its own colors (the standings' column).
  function mini(id, last) {
    var c = TEAMS[id].colors, w = 4.4, run = 1.15, cap = 6, half = run * cap + 1, s = '';
    s += '<svg width="' + (10 * w) + '" height="' + (half * 2) + '" viewBox="0 0 ' + (10 * w) + ' ' + (half * 2) + '" aria-label="last ten">';
    s += '<rect width="' + (10 * w) + '" height="' + half + '" fill="' + c[0] + '"/><rect y="' + half + '" width="' + (10 * w) + '" height="' + half + '" fill="' + c[1] + '"/>';
    last.forEach(function (g, i) {
      var win = g.rs > g.ra, h = Math.max(1.5, Math.min(Math.abs(g.rs - g.ra), cap) * run);
      s += '<rect x="' + (i * w + (10 - last.length) * w) + '" y="' + (win ? half - h : half) + '" width="' + (w + 0.3) + '" height="' + h + '" fill="' + (win ? c[1] : c[0]) + '"/>';
    });
    return s + '</svg>';
  }

  return { D: D, TEAMS: TEAMS, LG: LG, theme: theme, apply: apply, chip: chip, season: season, dayAtGame: dayAtGame,
    drawSeam: drawSeam, mini: mini, fmt: fmt, iso: iso, dayOfIso: dayOfIso, timeOf: timeOf, dateOf: dateOf, contrast: contrast, hex: hex };
})();
