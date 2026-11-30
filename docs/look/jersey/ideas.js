// Session 42c: three further ideas grown from the jersey (Session 41's idea 6). Each draws a phone Home (390 x 844)
// from the real simmed season (data.js, model.js). Mockups only: nothing here is the game's code.
(function () {
  'use strict';
  var T = LOOK.TEAMS, hex = LOOK.hex, css = LOOK.css, mix = LOOK.mix, con = LOOK.contrast, WHITE = LOOK.WHITE, BLACK = LOOK.BLACK;
  var ME = 'NYB', N = 95; // the Bodegas with 95 games played: game 96 is today (Saturday, July 10, at the 405s)

  function ctx(seed, me, n) {
    var se = LOOK.season(seed), day = LOOK.dayAtGame(se, me, n), g = se.games(me);
    var rec = se.record(me, day), div = se.division(me, day), mine = div.filter(function (r) { return r.id === me; })[0];
    var place = ['1st', '2nd', '3rd', '4th', '5th'][div.indexOf(mine)];
    return { se: se, me: me, n: n, day: day, games: g, rec: rec, div: div, place: place, gb: mine.GB,
      news: se.news(day, me), alerts: se.alerts(me, day), reach: LOOK.reach(se, me, day), next: g[n] };
  }
  function matchup(c) { var x = c.next, t = T[c.me], o = T[x.opp]; return x.home ? o.name + ' at ' + t.name : t.name + ' at ' + o.name; }
  function parkOf(c) { return T[c.next.home ? c.me : c.next.opp].park; }
  function placeLine(c) { return c.place + ' in the ' + LOOK.divName(T[c.me]) + (c.gb ? ', ' + c.gb + ' back' : ', ' + (c.div[0].W - c.div[1].W) + ' up'); }
  function fmtGB(x) { return x === 0 ? '–' : String(x); }
  function tabs() { return '<nav class="tabs"><b>Home</b><span>Manage</span><span>Improve</span><span>Finances</span><span>Library</span></nav>'; }
  function margin(g) { return Math.min(10, Math.abs(g.rs - g.ra)); }
  function win(g) { return g.rs > g.ra; }
  function chip(id) { var c = T[id].colors; return '<i class="chip" style="background:' + c[0] + ';box-shadow:inset 0 -3px 0 ' + c[1] + '"></i>'; }
  function divRows(c) {
    return '<table class="div">' + c.div.map(function (r) {
      return '<tr' + (r.id === c.me ? ' class="me"' : '') + '><td>' + chip(r.id) + T[r.id].name + '</td><td>' + r.W + '-' + r.L + '</td><td>' + fmtGB(r.GB) + '</td></tr>';
    }).join('') + '</table>';
  }
  function newsList(c, n) { return '<ul class="news">' + c.news.slice(0, n || 3).map(function (x) { return '<li>' + (x.t ? chip(x.t) : '') + x.s + '</li>'; }).join('') + '</ul>'; }
  // The uniform's two inks on white: the darker-reading color for lettering (3:1 at least), the other for trim.
  function inks(id, fabric) {
    var c0 = hex(T[id].colors[0]), c1 = hex(T[id].colors[1]), f = fabric || [247, 245, 239];
    var main = con(c0, f) >= con(c1, f) || con(c0, f) >= 3 ? c0 : c1, trim = main === c0 ? c1 : c0;
    return { main: css(LOOK.against(main, f, 3)), trim: css(LOOK.against(trim, f, 1.6)), raw: T[id].colors };
  }

  // ======================= A · The back =======================
  // Home is the back of your jersey: the name bar arched across the shoulders and, as the number, today's game.
  // Game 1 on Opening Day, 162 on the last day. The seismograph is the piping down the side seam.
  function piping(c, x, y0, y1, ink) {
    var s = '<line x1="' + x + '" y1="' + y0 + '" x2="' + x + '" y2="' + y1 + '" stroke="' + ink.trim + '" stroke-width="2.4"/>';
    c.games.forEach(function (g, i) {
      var y = y0 + 4 + i / 161 * (y1 - y0 - 8);
      if (i >= c.n) { if (i % 2 === 0) s += '<circle cx="' + x + '" cy="' + y.toFixed(1) + '" r=".8" fill="' + ink.main + '" opacity=".45"/>'; return; }
      var a = 1.5 + margin(g) * 1.15;
      s += '<line x1="' + x + '" y1="' + y.toFixed(1) + '" x2="' + (win(g) ? x + a : x - Math.min(a, x - 1)).toFixed(1) + '" y2="' + y.toFixed(1) + '" stroke="' + ink.main + '" stroke-width="1.6"' + (win(g) ? '' : ' opacity=".5"') + '/>';
    });
    var yt = y0 + 4 + c.n / 161 * (y1 - y0 - 8);
    s += '<path d="M' + (x + 4) + ' ' + yt + ' l7 -4 v8 z" fill="' + ink.trim + '"/>';
    return s;
  }
  function back(el) {
    var c = ctx(1, ME, N), t = T[ME], ink = inks(ME), num = String(N + 1);
    var name = '<svg viewBox="0 0 340 74" width="340" height="74" class="nob"><defs><path id="arc" d="M20 66 Q170 6 320 66"/></defs>' +
      '<text class="nobt" fill="' + ink.main + '" stroke="' + ink.trim + '"><textPath href="#arc" startOffset="50%" text-anchor="middle">' + t.name.toUpperCase() + '</textPath></text></svg>';
    var number = '<svg viewBox="0 0 340 200" width="340" height="200" class="num"><g transform="translate(170 0) scale(.84 1)">' +
      '<text x="0" y="182" class="numt" fill="' + ink.main + '" stroke="' + ink.trim + '">' + num + '</text>' +
      '<text x="0" y="182" class="numt stitch">' + num + '</text></g></svg>';
    el.innerHTML = '<div class="scr"><svg class="pipe" viewBox="0 0 26 742" width="26" height="742">' + piping(c, 12, 50, 738, ink) + '</svg>' +
      '<header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.rec.join('-') + ' · ' + c.place + '</span></header>' +
      '<div class="body">' + name + number +
      '<div class="cap">Game ' + num + ' of 162 · ' + LOOK.fmt(c.day) + ', ' + LOOK.timeOf(c.day) + '</div>' +
      '<h2>' + matchup(c) + '</h2><div class="sub">' + parkOf(c) + ' · game ' + c.next.sIdx + ' of ' + c.next.sLen + ' · ' + placeLine(c) + '</div>' +
      '<div class="sims"><button class="go">Sim today</button><button>A week</button><button>A month</button><button>To a date</button><button>To the end</button></div>' +
      '<a class="alerts"><span class="patch">' + c.alerts.length + '</span>alert for your team · Manage Team ›</a>' +
      '<h3>Around the league</h3>' + newsList(c, 2) + '<h3>' + LOOK.divName(t) + '</h3>' + divRows(c) + '</div></div>' + tabs();
  }

  // ======================= B · The fabric is the season =======================
  // Home is the pinstriped home white, and each pinstripe is one game: 162 of them across the page. A played game's
  // stripe is woven bold, up for a win and down for a loss, as long as the run margin; games to come are plain stripes.
  // Today's stripe runs bright from the top of the page to the bottom, behind everything.
  function fabric(el) {
    var c = ctx(1, ME, N), t = T[ME], ink = inks(ME, WHITE), x0 = 14, dx = 362 / 161, mid = 226, H = 788;
    var s = '<svg class="cloth" viewBox="0 0 390 ' + H + '" width="390" height="' + H + '">';
    c.games.forEach(function (g, i) {
      var x = (x0 + i * dx).toFixed(2);
      s += '<line x1="' + x + '" y1="0" x2="' + x + '" y2="' + H + '" stroke="' + ink.main + '" stroke-width=".55" opacity=".16"/>';
      if (i < c.n) {
        var a = 5 + margin(g) * 7.4;
        s += '<line x1="' + x + '" y1="' + mid + '" x2="' + x + '" y2="' + (win(g) ? mid - a : mid + a) + '" stroke="' + (win(g) ? ink.main : ink.trim) + '" stroke-width="1.35"/>';
      }
    });
    var tx = (x0 + c.n * dx).toFixed(2);
    s += '<line x1="' + tx + '" y1="0" x2="' + tx + '" y2="' + H + '" stroke="' + ink.trim + '" stroke-width="1.6"/>';
    s += '<line x1="' + x0 + '" y1="' + mid + '" x2="376" y2="' + mid + '" stroke="' + ink.main + '" stroke-width=".5" opacity=".5"/>';
    // month starts under the band
    var seen = {};
    c.games.forEach(function (g, i) { var m = LOOK.fmt(g.day, 'mon'); if (m === 'Mar' || seen[m]) return; seen[m] = 1; s += '<text x="' + (x0 + i * dx).toFixed(1) + '" y="' + (mid + 98) + '" class="mon">' + m.toUpperCase() + '</text>'; });
    s += '<text x="' + (+tx + 5) + '" y="' + (mid - 74) + '" class="tl">today\'s stripe</text><text x="' + (+tx + 5) + '" y="' + (mid - 62) + '" class="tl2">game ' + (c.n + 1) + '</text>';
    s += '</svg>';
    var script = '<svg class="script" viewBox="0 0 390 96" width="390" height="96"><text x="196" y="66" class="scr-t" fill="#fff" stroke="' + ink.main + '">' + t.name + '</text>' +
      '<path d="M78 74 C 140 92, 250 88, 330 70 C 338 68, 344 72, 336 76 C 270 96, 150 100, 70 80 Z" fill="' + ink.main + '"/></svg>';
    el.innerHTML = s + '<div class="scr"><header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.rec.join('-') + ' · ' + c.place + '</span></header>' +
      script + '<div class="gap"></div>' +
      '<div class="card"><div class="k">Today · Game ' + (c.n + 1) + ' · ' + LOOK.fmt(c.day) + ' · ' + LOOK.timeOf(c.day) + '</div><h2>' + matchup(c) + '</h2>' +
      '<div class="sub">' + parkOf(c) + ' · ' + placeLine(c) + '</div>' +
      '<div class="sims"><button class="go">Sim today</button><button>A week</button><button>A month</button><button>To a date</button><button>To the end</button></div></div>' +
      '<div class="card"><a class="alerts">' + c.alerts.length + ' alert for your team · Manage Team ›</a>' + newsList(c, 2) + '</div>' +
      '<div class="card"><h3>' + LOOK.divName(t) + '</h3>' + divRows(c) + '</div></div>' + tabs();
  }

  // ======================= C · The labels inside =======================
  // Home is the inside of the jersey: the fabric's reverse (the chest script shows through backwards, as stitching),
  // and everything you need is a label sewn in. The collar label gives your size: the record. A woven jacquard ribbon
  // carries the seismograph. The care label holds today's instructions: the sims. The inspector's slip has the alerts.
  function jacquard(c, ink) {
    var W = 362, H = 58, mid = 29, dx = W / 162, s = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" class="jq">';
    s += '<rect width="' + W + '" height="' + H + '" fill="' + c.ribbon + '"/>';
    for (var y = 1; y < H; y += 2) s += '<line x1="0" y1="' + y + '" x2="' + W + '" y2="' + y + '" stroke="rgba(0,0,0,.06)" stroke-width=".6"/>';
    c.games.forEach(function (g, i) {
      var x = (i * dx).toFixed(2);
      if (i >= c.n) { if (i % 2 === 0) s += '<rect x="' + x + '" y="' + (mid - 1) + '" width="1.4" height="2" fill="' + c.weave + '" opacity=".45"/>'; return; }
      var cells = 1 + Math.round(margin(g) * 1.15), h = cells * 2; // woven: heights come in whole threads
      s += '<rect x="' + x + '" y="' + (win(g) ? mid - h : mid) + '" width="' + (dx - .5).toFixed(2) + '" height="' + h + '" fill="' + c.weave + '"' + (win(g) ? '' : ' opacity=".55"') + '/>';
    });
    s += '<rect x="' + (c.n * dx).toFixed(2) + '" y="3" width="1.4" height="' + (H - 6) + '" fill="' + c.weave + '"/>';
    s += '<rect y="0" width="' + W + '" height="2.5" fill="rgba(0,0,0,.25)"/><rect y="' + (H - 2.5) + '" width="' + W + '" height="2.5" fill="rgba(0,0,0,.25)"/></svg>';
    return s;
  }
  function labels(el) {
    var c = ctx(1, ME, N), t = T[ME], c0 = hex(t.colors[0]), c1 = hex(t.colors[1]);
    var inside = mix(c0, BLACK, 0.58);
    c.ribbon = t.colors[1]; c.weave = css(con(c0, c1) >= 1.8 ? mix(c0, BLACK, 0.2) : LOOK.inkOn(c1));
    el.style.background = css(inside);
    var ghost = '<svg class="ghost" viewBox="0 0 390 300" width="390" height="300"><text x="195" y="190" transform="scale(-1 1) translate(-390 0) rotate(-8 195 160)" class="gh">' + t.name + '</text></svg>';
    var R = c.reach;
    el.innerHTML = ghost + '<div class="scr"><header class="top"><span>☰</span><b>New York Bodegas</b><span class="r">' + c.place + ' · ' + (c.gb ? c.gb + ' GB' : 'first') + '</span></header>' +
      '<div class="collar"><div class="cl1">Bodegas · Authentic · 2027</div><div class="cl2"><small>Size</small>' + c.rec.join('–') + '</div>' +
      '<div class="cl3">' + placeLine(c) + '</div></div>' +
      '<div class="ribbon">' + jacquard(c) + '<div class="rl">Woven: games 1–' + c.n + ' · today, game ' + (c.n + 1) + ' · 67 to weave</div></div>' +
      '<section class="care"><div class="ch">Today · Game ' + (c.n + 1) + '</div><h2>' + matchup(c) + '</h2>' +
      '<div class="sub">' + LOOK.fmt(c.day) + ' · ' + LOOK.timeOf(c.day) + ' · ' + parkOf(c) + '</div>' +
      '<button class="go">□ Sim today</button><div class="carerow">' +
      '<button>△ A week<i>' + R.week.games + ' games</i></button><button>○ A month<i>' + R.month.games + ' games</i></button>' +
      '<button>◇ To a date<i>pick a day</i></button><button>▽ To the end<i>' + R.end.games + ' games</i></button></div>' +
      '<div class="fine">Sim on a cool day · Do not tumble in the standings</div></section>' +
      '<a class="slip"><span>Inspected by<br><b>No. ' + c.alerts.length + '</b></span><em>' + c.alerts.length + ' alert for your team<br>Manage Team ›</em></a>' +
      '<section class="size"><div class="sh">Around the league</div>' + newsList(c, 2) + '<div class="sh">Size chart · ' + LOOK.divName(t) + '</div>' + divRows(c) + '</section></div>' + tabs();
  }

  window.JERSEY_IDEAS = { back: back, fabric: fabric, labels: labels };
})();
