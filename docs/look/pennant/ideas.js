// Session 42c: three further ideas grown from the pennant (Session 41's idea 5). Each draws a phone Home (390 x 844)
// from the real simmed season (data.js, model.js). Mockups only: nothing here is the game's code.
(function () {
  'use strict';
  var T = LOOK.TEAMS, hex = LOOK.hex, css = LOOK.css, mix = LOOK.mix, con = LOOK.contrast;
  var ME = 'NYB', N = 95; // the Bodegas with 95 games played: game 96 is today (Saturday, July 10, at the 405s)

  function ctx(seed, me, n) {
    var se = LOOK.season(seed), day = LOOK.dayAtGame(se, me, n), g = se.games(me);
    var rec = se.record(me, day), div = se.division(me, day), mine = div.filter(function (r) { return r.id === me; })[0];
    var place = ['1st', '2nd', '3rd', '4th', '5th'][div.indexOf(mine)];
    return { se: se, me: me, n: n, day: day, games: g, rec: rec, div: div, place: place, gb: mine.GB, lead: div[0],
      news: se.news(day, me), alerts: se.alerts(me, day), reach: LOOK.reach(se, me, day), next: g[n] };
  }
  function matchup(c) { var x = c.next, t = T[c.me], o = T[x.opp]; return x.home ? o.name + ' at ' + t.name : t.name + ' at ' + o.name; }
  function parkOf(c) { return T[c.next.home ? c.me : c.next.opp].park; }
  function placeLine(c) { return c.place + ' in the ' + LOOK.divName(T[c.me]) + (c.gb ? ', ' + c.gb + ' back' : ', ' + (c.div[0].W - c.div[1].W) + ' up'); }
  function fmtGB(x) { return x === 0 ? '–' : String(x); }
  function tabs() { return '<nav class="tabs"><b>Home</b><span>Manage</span><span>Improve</span><span>Finances</span><span>Library</span></nav>'; }
  function margin(g) { return Math.min(10, Math.abs(g.rs - g.ra)); }
  function win(g) { return g.rs > g.ra; }
  // Thread on felt: the second color if it stands out, else the felt's own near-white or near-black.
  function thread(c0, c1) { return con(c0, c1) >= 2 ? c1 : LOOK.inkOn(c0); }
  function divRows(c, cls) {
    return '<table class="' + (cls || 'div') + '">' + c.div.map(function (r) {
      return '<tr' + (r.id === c.me ? ' class="me"' : '') + '><td>' + flag(r.id) + T[r.id].name + '</td><td>' + r.W + '-' + r.L + '</td><td>' + fmtGB(r.GB) + '</td></tr>';
    }).join('') + '</table>';
  }
  // A team named with a tiny felt pennant in its colors (instead of a logo, which the game doesn't have).
  function flag(id) {
    var c = T[id].colors;
    return '<svg class="flag" viewBox="0 0 18 12" aria-hidden="true"><rect x="0" y="0" width="3" height="12" fill="' + c[1] + '"/><path d="M3 0 L18 6 L3 12 Z" fill="' + c[0] + '"/></svg>';
  }
  function newsList(c, n) { return '<ul class="news">' + c.news.slice(0, n || 3).map(function (x) { return '<li>' + (x.t ? flag(x.t) : '') + x.s + '</li>'; }).join('') + '</ul>'; }
  var FELT = function (id) {
    return '<filter id="' + id + '" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>' +
      '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.1 0.62" result="a"/>' +
      '<feComposite in="a" in2="SourceGraphic" operator="in" result="d"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="d"/></feMerge></filter>';
  };

  // ======================= A · The rafters =======================
  // Every season gets its own pennant, hung from the rafters when it ends. This season's is still being sewn.
  function vPennant(o) {
    // o: x, y, w, h, team colors, games (with results or not), upto (games played), year, rec, note, current
    var c0 = hex(o.colors[0]), c1 = hex(o.colors[1]), th = css(thread(c0, c1)), sl = 26, s = '';
    var bg = [16, 19, 26], edge = con(c0, bg) < 1.6 ? css(mix(c0, [255, 255, 255], 0.35)) : 'none';
    s += '<line x1="' + (o.x + 8) + '" y1="' + (o.y - 22) + '" x2="' + (o.x + 8) + '" y2="' + o.y + '" class="wire"/><line x1="' + (o.x + o.w - 8) + '" y1="' + (o.y - 22) + '" x2="' + (o.x + o.w - 8) + '" y2="' + o.y + '" class="wire"/>';
    s += '<g filter="url(#feltA)"><rect x="' + o.x + '" y="' + o.y + '" width="' + o.w + '" height="' + sl + '" fill="' + css(mix(c0, [0, 0, 0], 0.25)) + '" stroke="' + edge + '"/>' +
      '<path d="M' + o.x + ' ' + (o.y + sl) + ' H' + (o.x + o.w) + ' L' + (o.x + o.w / 2) + ' ' + (o.y + o.h) + ' Z" fill="' + o.colors[0] + '" stroke="' + edge + '"/></g>';
    s += '<rect x="' + (o.x + 3) + '" y="' + (o.y + 3) + '" width="' + (o.w - 6) + '" height="' + (sl - 6) + '" fill="none" stroke="' + th + '" stroke-width=".8" stroke-dasharray="2.5 2" opacity=".7"/>';
    s += '<text x="' + (o.x + o.w / 2) + '" y="' + (o.y + 18.5) + '" class="yr" fill="' + th + '" font-size="' + (o.current ? 15 : 13) + '">' + o.year + '</text>';
    var cx = o.x + o.w / 2, y0 = o.y + sl + 10, y1 = o.y + o.h - 16, k = o.w / 2 / 11.5;
    s += '<line x1="' + cx + '" y1="' + y0 + '" x2="' + cx + '" y2="' + (o.y + o.h - 10) + '" stroke="' + th + '" stroke-width=".7" stroke-dasharray="2 1.6" opacity=".55"/>';
    o.games.forEach(function (g, i) {
      var yy = y0 + i / 161 * (y1 - y0), hw = (o.w / 2) * (1 - (yy - o.y - sl) / (o.h - sl)) - 2;
      if (i >= o.upto) { if (i % 3 === 0) s += '<circle cx="' + cx + '" cy="' + yy.toFixed(1) + '" r=".7" fill="#fff" opacity=".45"/>'; return; }
      var a = Math.min(hw, 1.2 + margin(g) * k);
      s += '<line x1="' + cx + '" y1="' + yy.toFixed(1) + '" x2="' + (win(g) ? cx + a : cx - a).toFixed(1) + '" y2="' + yy.toFixed(1) + '" stroke="' + th + '" stroke-width="1.15"' + (win(g) ? '' : ' opacity=".5"') + '/>';
    });
    if (o.current) { // the needle at today's game, its thread back to the last stitch
      var yn = y0 + o.upto / 161 * (y1 - y0);
      s += '<path d="M' + cx + ' ' + (yn - 3) + ' C ' + (cx + 30) + ' ' + (yn + 4) + ', ' + (cx + 34) + ' ' + (yn + 30) + ', ' + (cx + 46) + ' ' + (yn + 26) + '" fill="none" stroke="' + th + '" stroke-width="1"/>' +
        '<line x1="' + (cx + 46) + '" y1="' + (yn + 26) + '" x2="' + (cx + 62) + '" y2="' + (yn + 8) + '" class="needle"/><circle cx="' + (cx + 60.5) + '" cy="' + (yn + 9.8) + '" r="1.1" fill="#10131a"/>' +
        '<text x="' + (cx + 66) + '" y="' + (yn + 6) + '" class="lbl">game ' + (o.upto + 1) + '</text>';
    }
    s += '<text x="' + cx + '" y="' + (o.y + o.h + 16) + '" class="rec">' + o.rec + '</text>';
    if (o.note) s += '<text x="' + cx + '" y="' + (o.y + o.h + 29) + '" class="note">' + o.note + '</text>';
    return s;
  }
  function rafters(el) {
    var c = ctx(1, ME, N), t = T[ME], s = '';
    var past = [{ seed: 12, year: 2027 }, { seed: 3, year: 2028 }].map(function (p) {
      var se = LOOK.season(p.seed), r = se.record(ME, 999), v = se.verdict(ME);
      return { games: se.games(ME), year: p.year, rec: r[0] + '-' + r[1], note: v.kind === 'out' ? 'missed by ' + v.line.match(/\d+/)[0] : v.short.toLowerCase() };
    });
    s += '<svg class="truss" viewBox="0 0 390 330" width="390" height="330"><defs>' + FELT('feltA') + '</defs>';
    s += '<g class="beam"><line x1="0" y1="20" x2="390" y2="20"/><line x1="0" y1="34" x2="390" y2="34"/>';
    for (var x = 0; x < 390; x += 14) s += '<line x1="' + x + '" y1="20" x2="' + (x + 14) + '" y2="34"/>';
    s += '</g>';
    s += vPennant({ x: 18, y: 56, w: 72, h: 214, colors: t.colors, games: past[0].games, upto: 162, year: 2027, rec: past[0].rec, note: past[0].note });
    s += vPennant({ x: 104, y: 56, w: 72, h: 214, colors: t.colors, games: past[1].games, upto: 162, year: 2028, rec: past[1].rec, note: past[1].note });
    s += vPennant({ x: 194, y: 56, w: 112, h: 248, colors: t.colors, games: c.games, upto: N, year: 2029, rec: c.rec.join('-') + ' so far', current: true });
    s += '<line x1="356" y1="34" x2="356" y2="56" class="wire"/><path d="M332 56 H380 L356 150 Z" class="ghost"/><text x="356" y="74" class="yr ghosttxt">2030</text>';
    s += '</svg>';
    el.innerHTML = '<div class="scr">' +
      '<header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.rec.join('-') + ' · ' + c.place + '</span></header>' + s +
      '<div class="caption">The rafters: a pennant for every season. 2029\'s is still being sewn: game ' + (N + 1) + ' tonight.</div>' +
      '<section class="today"><div class="k">' + LOOK.timeOf(c.day) + ' · Game ' + (N + 1) + ' · ' + LOOK.fmt(c.day) + '</div>' +
      '<h2>' + matchup(c) + '</h2><div class="sub">' + parkOf(c) + ' · game ' + c.next.sIdx + ' of ' + c.next.sLen + ' · ' + placeLine(c) + '</div>' +
      '<div class="sims"><button class="go">Sim today</button><button>A week</button><button>A month</button><button>To a date</button><button>To the end</button></div></section>' +
      '<a class="alerts"><b>' + c.alerts.length + '</b> alert' + (c.alerts.length === 1 ? '' : 's') + ' for your team · Manage Team ›</a>' +
      '<h3>Around the league</h3>' + newsList(c, 2) + '<h3>' + LOOK.divName(t) + '</h3>' + divRows(c) + '</div>' + tabs();
  }

  // ======================= B · The sewing table =======================
  // Home is the worktable where this season's pennant is being made: tailor's chalk marks the games to come, the
  // needle sits at today's, and the cards are tissue pattern pieces pinned to the mat. The sims are a tape measure.
  function hPennant(o) {
    var c0 = hex(o.colors[0]), c1 = hex(o.colors[1]), th = css(thread(c0, c1)), s = '';
    var x = o.x, y = o.y, w = o.w, h = o.h, sl = 22;
    s += '<g filter="url(#feltB)"><rect x="' + x + '" y="' + y + '" width="' + sl + '" height="' + h + '" fill="' + css(mix(c0, [0, 0, 0], 0.22)) + '"/>' +
      '<path d="M' + (x + sl) + ' ' + y + ' L' + (x + w) + ' ' + (y + h / 2) + ' L' + (x + sl) + ' ' + (y + h) + ' Z" fill="' + o.colors[0] + '"/></g>';
    // letters shrink toward the point, as on old felt pennants
    var name = T[ME].name.toUpperCase(), lx = x + sl + 12;
    for (var i = 0; i < name.length; i++) {
      var hgt = h * (1 - (lx - x - sl) / (w - sl)), fs = Math.max(8, hgt * 0.3), wide = 'BEFLTSIJPRZ'.indexOf(name[i]) < 0 ? 0.8 : 0.66;
      s += '<text x="' + lx.toFixed(1) + '" y="' + (y + h * 0.5 - hgt * 0.04).toFixed(1) + '" font-size="' + fs.toFixed(1) + '" class="felt" fill="' + o.colors[1] + '" stroke="' + th + '">' + name[i] + '</text>';
      lx += fs * wide + 2;
    }
    // the season along the lower hem: a straight seam from the sleeve to the point; wins stitched up, losses down
    var ax = x + sl + 6, ay = y + h * 0.8, bx = x + w - 8, by = y + h / 2 + 1, k = 1.55;
    s += '<line x1="' + ax + '" y1="' + ay + '" x2="' + bx + '" y2="' + by + '" stroke="' + th + '" stroke-width=".7" stroke-dasharray="2 1.5" opacity=".6"/>';
    o.games.forEach(function (g, i) {
      var t = i / 161, gx = ax + (bx - ax) * t, gy = ay + (by - ay) * t, room = (y + h / 2 + (h / 2) * (1 - (gx - x - sl) / (w - sl))) - gy - 1.5;
      if (i >= o.upto) { if (i % 2 === 0) s += '<line x1="' + gx.toFixed(1) + '" y1="' + (gy - 2).toFixed(1) + '" x2="' + gx.toFixed(1) + '" y2="' + (gy + 2).toFixed(1) + '" class="chalk"/>'; return; }
      var a = 1 + margin(g) * k; if (!win(g)) a = Math.min(a, Math.max(1, room));
      s += '<line x1="' + gx.toFixed(1) + '" y1="' + gy.toFixed(1) + '" x2="' + gx.toFixed(1) + '" y2="' + (win(g) ? gy - a : gy + a).toFixed(1) + '" stroke="' + th + '" stroke-width="1.1"' + (win(g) ? '' : ' opacity=".55"') + '/>';
    });
    var tn = o.upto / 161, nx = ax + (bx - ax) * tn, ny = ay + (by - ay) * tn;
    s += '<path d="M' + nx + ' ' + ny + ' c 6 22, 30 26, 48 30" fill="none" stroke="' + th + '" stroke-width="1"/><line x1="' + (nx + 48) + '" y1="' + (ny + 30) + '" x2="' + (nx + 74) + '" y2="' + (ny + 36) + '" class="needle"/>';
    // the spool of thread
    s += '<g transform="translate(' + (x + w - 44) + ',' + (y + h + 4) + ')"><rect x="0" y="0" width="34" height="5" rx="1" fill="#c9a77a"/><rect x="3" y="5" width="28" height="15" fill="' + th + '"/>' +
      '<g stroke="rgba(0,0,0,.18)" stroke-width=".6">' + [7, 10, 13, 16, 19].map(function (q) { return '<line x1="3" y1="' + q + '" x2="31" y2="' + (q - 1.5) + '"/>'; }).join('') + '</g><rect x="0" y="20" width="34" height="5" rx="1" fill="#c9a77a"/></g>';
    return s;
  }
  function tape(c) {
    // the tape's marks are games; each sim sits where its reach ends (square-root scale so a week isn't crowded)
    var R = c.reach, max = R.end.games, x0 = 70, x1 = 360, pos = function (n) { return x0 + Math.sqrt(n / max) * (x1 - x0); };
    var s = '<div class="tape"><svg viewBox="0 0 390 64" width="390" height="64" aria-hidden="true">' +
      '<rect x="' + x0 + '" y="20" width="' + (x1 - x0 + 6) + '" height="22" fill="#e9c74a"/><rect x="' + (x1 + 2) + '" y="16" width="5" height="30" fill="#9aa0a6"/>';
    for (var n = 1; n <= max; n++) { var px = pos(n), big = n % 10 === 0 || n === 5; if (n < 10 || n % 5 === 0) s += '<line x1="' + px.toFixed(1) + '" y1="20" x2="' + px.toFixed(1) + '" y2="' + (big ? 31 : 26) + '" stroke="#3b3320" stroke-width=".8"/>' + (big ? '<text x="' + (px + 1.5).toFixed(1) + '" y="39" class="tn">' + n + '</text>' : ''); }
    s += '<circle cx="40" cy="31" r="27" fill="#3a3f45"/><circle cx="40" cy="31" r="20" fill="none" stroke="#5a6068"/></svg>';
    var b = function (label, n, cls, left) { return '<button class="mark ' + (cls || '') + '" style="left:' + Math.round(left) + 'px">' + label + (n !== null ? '<i>' + n + (n === 1 ? ' game' : ' games') + '</i>' : '') + '</button>'; };
    s += '<button class="case">To a<br>date</button>' + b('A week', R.week.games, '', pos(R.week.games) - 26) + b('A month', R.month.games, '', pos(R.month.games) - 30) + b('To the end', R.end.games, 'end', x1 - 64) + '</div>';
    return s;
  }
  function sewing(el) {
    var c = ctx(1, ME, N), t = T[ME];
    var svg = '<svg viewBox="0 0 390 230" width="390" height="230" class="table"><defs>' + FELT('feltB') + '</defs>' +
      '<g transform="rotate(-4 195 115)">' + hPennant({ x: 8, y: 26, w: 382, h: 170, colors: t.colors, games: c.games, upto: N }) + '</g>' +
      '<text x="18" y="222" class="chalklbl">chalk: the 67 games to come · the needle: game ' + (N + 1) + ', today</text></svg>';
    var pin = function (col, x) { return '<i class="pin" style="left:' + x + 'px;background:' + col + '"></i>'; };
    el.innerHTML = '<div class="scr">' +
      '<header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.rec.join('-') + ' · ' + c.place + '</span></header>' + svg +
      '<section class="piece pa">' + pin(t.colors[1], 18) + pin(t.colors[0], 340) + '<div class="pl">Piece A · Today · cut 1</div>' +
      '<h2>' + matchup(c) + '</h2><div class="sub">' + LOOK.fmt(c.day) + ', ' + LOOK.timeOf(c.day) + ' · ' + parkOf(c) + ' · game ' + (N + 1) + '</div>' +
      '<button class="go">Sim today</button></section>' + tape(c) +
      '<section class="piece pb">' + pin('#d23b3b', 24) + '<div class="pl">Piece B · Around the league</div><a class="alerts">' + c.alerts.length + ' alert for your team · Manage Team ›</a>' + newsList(c, 2) + '</section>' +
      '<section class="piece pc">' + pin(t.colors[0], 330) + '<div class="pl">Piece C · ' + LOOK.divName(t) + ' · ' + placeLine(c) + '</div>' + divRows(c) + '</section></div>' + tabs();
  }

  // ======================= C · The garland =======================
  // The season as bunting: six strings, one a month, and a small pennant for each series in the opponent's colors.
  // A series you won hangs in full color; one you lost shows the felt's pale back; games still to come are chalk.
  // Each pennant carries its own games stitched in thread (the seismograph, cut into series).
  function garland(el) {
    var c = ctx(1, ME, N), t = T[ME], g = c.games, ser = [];
    g.forEach(function (x) { if (x.sIdx === 1) ser.push([]); ser[ser.length - 1].push(x); });
    var rows = { Apr: [], May: [], Jun: [], Jul: [], Aug: [], Sep: [] };
    ser.forEach(function (s) { var m = LOOK.fmt(s[0].day, 'mon'); (rows[m === 'Mar' ? 'Apr' : m] || rows.Sep).push(s); });
    var wall = [243, 239, 230], won = 0, lost = 0, split = 0, svg = '<svg viewBox="0 0 390 372" width="390" height="372" class="bunting"><defs>' + FELT('feltC') + '</defs>';
    Object.keys(rows).forEach(function (m, ri) {
      var y = 14 + ri * 60, list = rows[m], games = list.reduce(function (a, s) { return a + s.length; }, 0), gw = (390 - 54 - 10) / Math.max(games, 27), x = 50;
      svg += '<text x="8" y="' + (y + 18) + '" class="mon">' + m.toUpperCase() + '</text><circle cx="44" cy="' + y + '" r="2.2" fill="#8d8473"/>';
      var pts = []; // the string: a gentle sag between nails
      list.forEach(function (s) {
        var w = s.length * gw - 3, cx = x + w / 2, sag = 3 * Math.sin(Math.PI * (cx - 44) / 340), top = y + sag;
        pts.push([x, top]); pts.push([x + w, top]);
        var played = s.filter(function (q) { return q.n <= N; }), wins = played.filter(win).length, done = played.length === s.length, isNow = s.some(function (q) { return q.n === N + 1; });
        var c0 = hex(T[s[0].opp].colors[0]), oc = T[s[0].opp].colors, hgt = 40;
        if (!played.length) {
          svg += '<path d="M' + x + ' ' + top + ' H' + (x + w) + ' L' + cx + ' ' + (top + hgt) + ' Z" class="chalkp"/>';
        } else {
          var good = wins * 2 > s.length, bad = (played.length - wins) * 2 > s.length;
          if (done) { if (good) won++; else if (bad) lost++; else split++; }
          var fill = (!done || good) ? oc[0] : css(mix(c0, wall, bad ? 0.72 : 0.45)), band = (!done || good) ? oc[1] : css(mix(hex(oc[1]), wall, bad ? 0.72 : 0.45));
          svg += '<g filter="url(#feltC)"><rect x="' + x + '" y="' + top + '" width="' + w + '" height="5" fill="' + band + '"/><path d="M' + x + ' ' + (top + 5) + ' H' + (x + w) + ' L' + cx + ' ' + (top + hgt) + ' Z" fill="' + fill + '"/></g>';
          if (con(c0, wall) < 1.5 && (!done || good)) svg += '<path d="M' + x + ' ' + top + ' H' + (x + w) + ' L' + cx + ' ' + (top + hgt) + ' Z" fill="none" stroke="#8d8473" stroke-width=".6"/>';
          var th = (!done || good) ? css(thread(c0, hex(oc[1]))) : '#6e6656';
          var by = top + 14;
          s.forEach(function (q, i) {
            var qx = x + (i + 0.5) * gw - 1.5, hw = (w / 2) * (1 - 9 / hgt);
            if (q.n > N) { svg += '<circle cx="' + qx.toFixed(1) + '" cy="' + by + '" r=".9" fill="' + th + '" opacity=".6"/>'; return; }
            var a = 1 + margin(q) * 0.8;
            svg += '<line x1="' + qx.toFixed(1) + '" y1="' + by + '" x2="' + qx.toFixed(1) + '" y2="' + (win(q) ? by - Math.min(a, 8) : by + a).toFixed(1) + '" stroke="' + th + '" stroke-width="1.3"' + (win(q) ? '' : ' opacity=".6"') + '/>';
          });
          if (!s[0].home) svg += '<circle cx="' + cx + '" cy="' + (top + hgt - 8) + '" r="1.6" fill="none" stroke="' + th + '" stroke-width=".7"/>';
        }
        if (isNow) svg += '<path d="M' + (x - 2) + ' ' + (top - 2) + ' H' + (x + w + 2) + ' L' + cx + ' ' + (top + hgt + 4) + ' Z" fill="none" stroke="' + t.colors[0] + '" stroke-width="1.6"/><text x="' + cx + '" y="' + (top + hgt + 14) + '" class="now">today</text>';
        x += w + 3;
      });
      if (pts.length) svg += '<path d="M44 ' + y + ' L' + pts.map(function (p) { return p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' L') + ' L382 ' + y + '" class="string"/><circle cx="382" cy="' + y + '" r="2.2" fill="#8d8473"/>';
    });
    svg += '</svg>';
    el.innerHTML = '<div class="scr">' +
      '<header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.rec.join('-') + ' · ' + c.place + '</span></header>' +
      '<div class="tally"><b>' + won + '</b> series won · <b>' + lost + '</b> lost · <b>' + split + '</b> split · <span>full color: won · pale: lost · ○ on the road</span></div>' + svg +
      '<section class="today"><div class="k">Today · ' + LOOK.fmt(c.day) + ' · ' + LOOK.timeOf(c.day) + '</div><h2>' + matchup(c) + '</h2>' +
      '<div class="sub">Game ' + c.next.sIdx + ' of ' + c.next.sLen + ' · ' + parkOf(c) + ' · ' + placeLine(c) + '</div>' +
      '<div class="sims"><button class="go">Sim today</button><button>A week</button><button>A month</button><button>To a date</button><button>To the end</button></div></section>' +
      '<a class="alerts">' + c.alerts.length + ' alert for your team · Manage Team ›</a><h3>Around the league</h3>' + newsList(c, 2) + '<h3>' + LOOK.divName(t) + '</h3>' + divRows(c) + '</div>' + tabs();
  }

  window.PENNANT_IDEAS = { rafters: rafters, sewing: sewing, garland: garland };
})();
