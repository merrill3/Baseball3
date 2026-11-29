// Diamond Dash, Home style "The skyline" (Session 42a design proposal; not the game's code).
// One file draws every frame of the proposal: the sky, the skyline (the seismograph as the upper deck),
// Home, a dense page (the batting leaders), the "Sim to a date" popup and the sim's motion.
// home.html?s=<scenario>&page=home|leaders&popup=date&freeze=sim   (see SCEN below)
// Everything here is sample data; the real Home will read B3.season. Decisions: notes.md.
(function () {
  'use strict';
  var SK = window.SK = {};
  var NIGHT = '#0b0d14';

  // ---------------------------------------------------------------- colors
  function rgb(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  function hex(c) { return '#' + c.map(function (v) { v = Math.max(0, Math.min(255, Math.round(v))); return (v < 16 ? '0' : '') + v.toString(16); }).join(''); }
  function mix(a, b, t) { var x = rgb(a), y = rgb(b); return hex([0, 1, 2].map(function (i) { return x[i] + (y[i] - x[i]) * t; })); }
  function rgba(h, a) { var c = rgb(h); return 'rgba(' + c.join(',') + ',' + a + ')'; }
  function lum(h) { var c = rgb(h).map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; }
  function contrast(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
  function lift(h, bg, target) { var t = 0, c = h; while (contrast(c, bg) < target && t < 1) { t += 0.04; c = mix(h, '#ffffff', t); } return c; }

  // The team's two colors become the page's tokens (notes.md, "Team colors"). The fascia always shows both colors;
  // fills use the first color that stands 3:1 on the night (primary, else secondary, else primary lightened); text in
  // the team's color is that accent lightened to 4.5:1.
  SK.teamTokens = function (c1, c2) {
    var accent = contrast(c1, NIGHT) >= 3 ? c1 : contrast(c2, NIGHT) >= 3 ? c2 : lift(c1, NIGHT, 3);
    var onAccent = contrast(accent, '#ffffff') >= contrast(accent, NIGHT) ? '#ffffff' : NIGHT;
    return { '--team-1': c1, '--team-2': c2, '--accent': accent, '--on-accent': onAccent, '--accent-ink': lift(accent, NIGHT, 4.5) };
  };

  // ---------------------------------------------------------------- sample league
  var TEAMS = {
    // city, nickname, colors, park, division, the home city's horizon, the park's quirk
    NYB: ['New York', 'Bodegas', '#1F6F43', '#D9822B', 'The Corner Lot', 'UL East', 'towers', 'cornerlot'],
    SLC: ['Salt Lake', 'Powder', '#EEEDE8', '#3E5C8A', 'Wasatch Field', 'DL West', 'mountains', ''],
    IND: ['Indianapolis', 'Pit Crew', '#232323', '#E8682A', 'Pit Lane Park', 'UL Central', 'plains', ''],
    LV: ['Las Vegas', 'Locals', '#FF3EA5', '#1A1A2E', 'Off-Strip Park', 'DL West', 'neon', '']
  };
  var COLORS = { Bodegas: ['#1F6F43', '#D9822B'], Swans: ['#2E7F86', '#E8752C'], Peaches: ['#F4A261', '#A0442B'], Jawns: ['#8A5A2B', '#D9A520'],
    Pickers: ['#C1661C', '#2E4A6B'], 'Taco Trucks': ['#B83A2B', '#7DB84A'], 'Sea Lions': ['#1B7BAA', '#3B5323'], Powder: ['#EEEDE8', '#3E5C8A'],
    Locals: ['#FF3EA5', '#1A1A2E'], Chiles: ['#4C7A2C', '#30A3A0'], Els: ['#9EA3A8', '#1E5C8C'], Mittens: ['#5A6470', '#A8322D'],
    'Pit Crew': ['#232323', '#E8682A'], Cherries: ['#9E1B32', '#2E5339'], Curds: ['#E89B2F', '#3D6FA5'] };
  var DIVS = {
    'UL East': ['Swans', 'Peaches', 'Jawns', 'Pickers', 'Bodegas'],
    'DL West': ['Taco Trucks', 'Sea Lions', 'Powder', 'Locals', 'Chiles'],
    'UL Central': ['Els', 'Mittens', 'Pit Crew', 'Cherries', 'Curds']
  };
  var OTHERS = ['Cabbies', 'Raccoons', 'Wicked', 'Hams', 'Yinzers', 'Deep Dish', 'Bats', 'Coasters', 'Twisters', 'Pheasants',
    '405s', 'Sourdoughs', 'Gilas', 'Freeze', 'Poutine', 'Swans', 'Peaches', 'Jawns', 'Pickers', 'Els', 'Mittens', 'Curds'];

  // Scenarios: one team at one moment of the season. played = games already played; the next game is "today".
  var SCEN = {
    'nyb-mid': { team: 'NYB', seed: 11, played: 95, W: 54, L: 41, pitch: '7:05 PM', opp: 'Swans', home: true, series: 'game 1 of 3',
      place: '1st', race: '1st in the UL East, 3 up', alerts: 3,
      stand: [['Bodegas', 54, 41], ['Jawns', 51, 44], ['Pickers', 48, 46], ['Swans', 45, 50], ['Peaches', 41, 54]],
      news: ["Toronto's ace Tristan Rawlings goes to the 60-day IL", 'Malik Jordan (SEA) has hit in 20 straight games', 'Detroit has won eight in a row'] },
    'slc-day': { team: 'SLC', seed: 5, played: 101, W: 52, L: 49, pitch: '1:10 PM', opp: 'Chiles', home: true, series: 'game 3 of 3',
      place: '2nd', race: '2nd in the DL West, 6 back', alerts: 1,
      stand: [['Taco Trucks', 58, 43], ['Powder', 52, 49], ['Sea Lions', 51, 50], ['Chiles', 47, 54], ['Locals', 44, 57]],
      news: ['Omar Valenzuela (LAT) homers in four straight games', 'Boston trades for reliever Colt Steele', 'Ryo Higuchi (NM) leaves with a sore elbow'] },
    'ind-losing': { team: 'IND', seed: 23, played: 139, W: 58, L: 81, pitch: '7:10 PM', opp: 'Curds', home: false, series: 'game 2 of 3',
      place: '5th', race: '5th in the UL Central, 22 back', alerts: 5,
      stand: [['Els', 80, 59], ['Curds', 76, 63], ['Cherries', 71, 68], ['Mittens', 66, 73], ['Pit Crew', 58, 81]],
      news: ['The Els clinch a tie for the UL Central lead', 'Calvin Salisbury (OH) strikes out 14', 'Tyson Espinoza (PHI) reaches 40 home runs'] },
    'lv-open': { team: 'LV', seed: 3, played: 0, W: 0, L: 0, pitch: '7:40 PM', opp: 'Sea Lions', home: true, series: 'game 1 of 4',
      place: '', race: 'Opening Day', alerts: 0,
      stand: [['Chiles', 0, 0], ['Locals', 0, 0], ['Powder', 0, 0], ['Sea Lions', 0, 0], ['Taco Trucks', 0, 0]],
      news: ['Opening Day: all 30 teams play tonight', 'Rafael Monsalve (TOR) starts his 10th Opening Day', 'The Pheasants open the Prairie against the Curds'] },
    'nyb-over': { team: 'NYB', seed: 11, played: 162, W: 94, L: 68, pitch: '7:05 PM', over: true,
      place: '1st', race: '1st in the UL East, won by 6', alerts: 2,
      stand: [['Bodegas', 94, 68], ['Jawns', 88, 74], ['Pickers', 84, 78], ['Swans', 77, 85], ['Peaches', 70, 92]],
      news: ['Malik Jordan (SEA) wins the batting title at .331', 'Detroit finishes with 101 wins, the most in either league', 'Tristan Rawlings (TOR) returns for the final week'] }
  };

  function rng(seed) { var s = seed; return function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }

  // The calendar (Claude's default from Session 41: Opening Day is Thursday, March 25, 2027). 186 days: day 0 is
  // Opening Day, days 109-112 are the All-Star break, 20 off days spread through the rest; 162 game days.
  var DAY0 = Date.UTC(2027, 2, 25);
  function dayDate(d) { return new Date(DAY0 + d * 86400000); }
  var GAMEDAYS = (function () {
    var out = [], off = 0;
    for (var d = 0; out.length < 162; d++) {
      if (d >= 109 && d <= 112) continue;
      if (d % 9 === 8 && off < 20) { off++; continue; }
      out.push(d);
    }
    return out;
  })();
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function fmtDate(d, short) {
    var x = dayDate(d);
    return short ? WD[x.getUTCDay()].slice(0, 3) + ', ' + MO[x.getUTCMonth()].slice(0, 3) + ' ' + x.getUTCDate()
      : WD[x.getUTCDay()] + ', ' + MO[x.getUTCMonth()] + ' ' + x.getUTCDate();
  }
  function month(d) { return dayDate(d).getUTCMonth(); }

  // A season of 162 games for a scenario: opponents in series, home and road, and results. The first `played`
  // games come out exactly W-L; later games (for the sim's motion) win 55% of the time.
  function makeSeason(sc) {
    var r = rng(sc.seed), div = DIVS[TEAMS[sc.team][5]], me = TEAMS[sc.team][1];
    var rivals = div.filter(function (n) { return n !== me; }), games = [], home = r() < 0.5, left = 0, opp;
    for (var i = 0; i < 162; i++) {
      if (left === 0) {
        opp = r() < 0.42 ? rivals[Math.floor(r() * 4)] : OTHERS[Math.floor(r() * OTHERS.length)];
        if (opp === me) opp = 'Cabbies';
        left = r() < 0.15 ? 4 : r() < 0.1 ? 2 : 3;
        if (i % 9 === 0 || r() < 0.3) home = !home;
      }
      left--;
      games.push({ i: i, day: GAMEDAYS[i], opp: opp, home: home });
    }
    var w = sc.W, l = sc.L;
    games.forEach(function (g, i) {
      var win = i < sc.played ? r() < w / (w + l) : r() < 0.55;
      if (i < sc.played) { if (win) w--; else l--; }
      var m = 1 + Math.floor(Math.pow(r(), 2) * 7); if (r() < 0.06) m += 3 + Math.floor(r() * 6);
      var lo = Math.floor(r() * 5);
      g.win = win; g.m = m; g.us = win ? lo + m : lo; g.them = win ? lo : lo + m;
    });
    if (!sc.over && sc.opp) { games[sc.played].opp = sc.opp; games[sc.played].home = sc.home; }
    return games;
  }

  // ---------------------------------------------------------------- the sky
  // The sky is the sky over your ballpark at today's first pitch: minutes from sunset pick the light
  // (sunset follows the date on one curve for 40 degrees north). Season over and a running sim are night.
  function sunset(day) { var doy = 84 + day; return 1150 + 75 * Math.sin(2 * Math.PI * (doy - 80) / 365); }
  function mins(t) { var m = /(\d+):(\d+) (AM|PM)/.exec(t), h = +m[1] % 12 + (m[3] === 'PM' ? 12 : 0); return h * 60 + +m[2]; }
  var SKIES = [ // [minutes from sunset, four stops]
    [-300, ['#3a78c4', '#6aa3db', '#a9cde9', '#d8e9f2']],  // afternoon
    [-120, ['#3f6fb0', '#8fa6c9', '#e9c08a', '#f6d9a4']],  // golden hour
    [-20, ['#2b3f7c', '#8a5784', '#e27f3f', '#f3b064']],   // sunset
    [35, ['#18214b', '#4b3a6e', '#a85a48', '#d9894e']],    // dusk
    [100, ['#060914', '#0d1430', '#1a2246', '#2a2f55']]    // night
  ];
  function skyAt(dt) {
    var a = SKIES[0], b = SKIES[0];
    for (var k = 0; k < SKIES.length; k++) { if (dt >= SKIES[k][0]) a = SKIES[k]; if (dt <= SKIES[k][0]) { b = SKIES[k]; break; } b = SKIES[k]; }
    var t = a === b ? 0 : (dt - a[0]) / (b[0] - a[0]);
    return a[1].map(function (c, i) { return mix(c, b[1][i], Math.max(0, Math.min(1, t))); });
  }
  var cur = { dt: 0 };
  function applySky(dt) {
    cur.dt = dt;
    var st = skyAt(dt), R = document.documentElement.style;
    st.forEach(function (c, i) { R.setProperty('--sky-' + i, c); });
    R.setProperty('--loss', rgba(mix(st[3], '#ffffff', 0.15), dt > 60 ? 0.42 : 0.36));
    R.setProperty('--stars', String(Math.max(0, Math.min(1, (dt - 10) / 90))));
    R.setProperty('--moon', String(Math.max(0, Math.min(1, (dt - 50) / 60))));
    // depth: the city's horizon is hazy (close to the sky), the far grandstand halfway to the night, the deck the night
    var far = mix(mix(st[3], st[1], 0.35), NIGHT, 0.3);
    R.setProperty('--far', far); R.setProperty('--far-2', mix(far, st[3], 0.4));
    R.setProperty('--mid', mix(st[2], NIGHT, 0.64));
    R.setProperty('--cloud', mix(st[dt > 60 ? 1 : 3], '#ffffff', dt > 60 ? 0.05 : 0.3));
    R.setProperty('--cloud-a', String(dt > 60 ? 0.22 : dt > -60 ? 0.5 : 0.6));
    return dt > -90; // the light towers are lit from 90 minutes before sunset
  }
  // The moon's real phase on the game's date (0 new, 0.5 full), from a known new moon and the synodic month.
  function moonPhase(day) { var p = ((DAY0 + day * 86400000 + 2 * 3600000 - Date.UTC(2000, 0, 6, 18, 14)) / 86400000) % 29.530588; return p / 29.530588; }
  function starsSVG(day) {
    var r = rng(77), s = '<svg class="stars" aria-hidden="true" width="100%" height="100%">';
    // clouds, lit by the sky, placed by the date
    var rc = rng(1000 + (day || 0) * 7);
    s += '<defs><filter id="cblur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs><g filter="url(#cblur)" style="opacity:var(--cloud-a)">';
    for (var c = 0; c < 4; c++) s += '<ellipse cx="' + (5 + rc() * 90).toFixed(1) + '%" cy="' + (14 + rc() * 34).toFixed(1) + '%" rx="' + (40 + rc() * 90).toFixed(0) + '" ry="' + (5 + rc() * 7).toFixed(1) + '" style="fill:var(--cloud)"/>';
    s += '</g><g style="opacity:var(--stars)">';
    for (var i = 0; i < 46; i++) s += '<circle cx="' + (r() * 100).toFixed(1) + '%" cy="' + (r() * 62).toFixed(1) + '%" r="' + (0.5 + r() * 0.9).toFixed(2) + '" fill="#fff" opacity="' + (0.4 + r() * 0.6).toFixed(2) + '"/>';
    var ph = moonPhase(day || 0), off = 20 * (1 - Math.abs(ph - 0.5) * 2), dx = ph < 0.5 ? -off : off;
    return s + '</g><svg x="88%" y="37%" overflow="visible" style="opacity:var(--moon)"><defs><clipPath id="mclip"><circle r="10"/></clipPath></defs><circle r="10" fill="#f3efe0"/>' +
      '<circle cx="' + dx.toFixed(1) + '" r="10.4" style="fill:var(--sky-0)" opacity=".93" clip-path="url(#mclip)"/></svg></svg>';
  }

  // ---------------------------------------------------------------- the layers behind the deck
  // Far: the home city's horizon (one motif a team). Middle: the far side of your ballpark, a grandstand under a roof
  // canopy on struts, its seats lit at dusk, the division's standings flags on the roof and the park's own quirk.
  function farLayer(W, base, sc, motif, lit) {
    var r = rng(motif.length * 97 + 13), s = '', d, x = 0, y, h, w, k;
    if (motif === 'mountains') {
      [[0.95, 'var(--far-2)', 0], [0.62, 'var(--far)', 0.5]].forEach(function (L) {
        x = -10; d = 'M-10,' + base;
        while (x < W + 10) { y = base - (14 + r() * 58) * sc * L[0]; d += ' L' + x.toFixed(1) + ',' + y.toFixed(1); x += (9 + r() * 26) * sc; }
        s += '<path d="' + d + ' L' + (W + 10) + ',' + base + ' Z" fill="' + L[1] + '"/>';
      });
      return s;
    }
    if (motif === 'plains') {
      d = 'M0,' + base;
      for (x = 0; x <= W; x += 6) d += ' L' + x + ',' + (base - (7 + Math.sin(x / 23) * 1.5 + (r() < 0.25 ? 3 + r() * 3 : 0)) * sc).toFixed(1);
      s += '<path d="' + d + ' L' + W + ',' + base + ' Z" fill="var(--far)"/>';
      var wt = W * 0.18, ge = W * 0.66; // a water tower and a grain elevator
      s += '<rect x="' + (wt - 7 * sc) + '" y="' + (base - 34 * sc) + '" width="' + 14 * sc + '" height="' + 9 * sc + '" rx="' + 4 * sc + '" fill="var(--far)"/>';
      s += '<path d="M' + (wt - 5 * sc) + ',' + (base - 26 * sc) + ' L' + (wt - 7 * sc) + ',' + base + ' M' + (wt + 5 * sc) + ',' + (base - 26 * sc) + ' L' + (wt + 7 * sc) + ',' + base + '" stroke="var(--far)" stroke-width="1.4"/>';
      for (k = 0; k < 4; k++) s += '<rect x="' + (ge + k * 6 * sc) + '" y="' + (base - 30 * sc) + '" width="' + 5.4 * sc + '" height="' + 30 * sc + '" rx="2" fill="var(--far)"/>';
      s += '<rect x="' + (ge + 22 * sc) + '" y="' + (base - 40 * sc) + '" width="' + 8 * sc + '" height="' + 40 * sc + '" fill="var(--far)"/>';
      return s;
    }
    // towers and neon: a downtown, tallest around a third of the way across
    while (x < W) {
      w = (5 + r() * 12) * sc; var core = Math.exp(-Math.pow((x / W - 0.3) / 0.15, 2)) + 0.5 * Math.exp(-Math.pow((x / W - 0.8) / 0.08, 2));
      h = Math.min(74, (6 + r() * 14 + core * (18 + r() * 38))) * sc;
      s += '<rect x="' + x.toFixed(1) + '" y="' + (base - h).toFixed(1) + '" width="' + (w - 0.8).toFixed(1) + '" height="' + h.toFixed(1) + '" fill="var(--far)"/>';
      if (h > 46 * sc && r() < 0.5) s += '<rect x="' + (x + w / 2 - 0.6).toFixed(1) + '" y="' + (base - h - 8 * sc).toFixed(1) + '" width="1.2" height="' + 8 * sc + '" fill="var(--far)"/>';
      if (motif === 'neon' && lit && r() < 0.45) s += '<rect x="' + x.toFixed(1) + '" y="' + (base - h).toFixed(1) + '" width="' + (w - 0.8).toFixed(1) + '" height="2" fill="' + (r() < 0.6 ? 'var(--team-1)' : 'var(--lamp)') + '" opacity=".85"/>';
      else if (lit && h > 20 * sc) for (k = 0; k < 3; k++) if (r() < 0.6) s += '<rect x="' + (x + 1 + r() * (w - 4)).toFixed(1) + '" y="' + (base - h + 4 + r() * (h - 8)).toFixed(1) + '" width="1.2" height="1.2" fill="var(--lamp)" opacity=".45"/>';
      x += w;
    }
    return s;
  }
  function midLayer(W, base, sc, o) {
    var s = '', N = 64, i, x, d, d2 = '', d3 = '';
    function topAt(x) { var u = Math.abs(x / W - 0.5) * 2; return base - (24 + 22 * u * u) * sc; }
    d = 'M0,' + base; for (i = 0; i <= N; i++) { x = W * i / N; d += ' L' + x.toFixed(1) + ',' + topAt(x).toFixed(1); }
    s += '<path d="' + d + ' L' + W + ',' + base + ' Z" fill="var(--mid)"/>';
    // the roof canopy, floating on struts above the last row
    for (i = 0; i <= N; i++) { x = W * i / N; d2 += (i ? ' L' : 'M') + x.toFixed(1) + ',' + (topAt(x) - 8 * sc).toFixed(1); d3 = ' L' + x.toFixed(1) + ',' + (topAt(x) - 5.5 * sc).toFixed(1) + d3; }
    s += '<path d="' + d2 + d3 + ' Z" fill="var(--mid)"/>';
    for (x = 4; x < W; x += 24 * sc) s += '<rect x="' + x.toFixed(1) + '" y="' + (topAt(x) - 6).toFixed(1) + '" width="1.2" height="7" fill="var(--mid)"/>';
    // the seats' lights at dusk
    if (o.lit) for (var row = 0; row < 2; row++) for (x = 2 + row * 3; x < W; x += 6) s += '<rect x="' + x + '" y="' + (topAt(x) + (5 + row * 6) * sc).toFixed(1) + '" width="1.6" height="1" fill="var(--lamp)" opacity="' + (0.3 - row * 0.1) + '"/>';
    // the park's quirk: the Corner Lot's block of apartments over the tall right-field wall, with rooftop water towers
    if (o.park === 'cornerlot') {
      var bx = W * 0.8, rb = rng(5);
      while (bx < W) {
        var bw = (12 + rb() * 14) * sc, bh = (44 + rb() * 20) * sc, by = base - bh;
        s += '<rect x="' + bx.toFixed(1) + '" y="' + by.toFixed(1) + '" width="' + (bw - 1).toFixed(1) + '" height="' + bh.toFixed(1) + '" fill="var(--mid)"/>';
        if (o.lit) for (var wy = by + 4; wy < topAt(bx) - 2; wy += 5 * sc) for (var wx = bx + 2; wx < bx + bw - 3; wx += 4 * sc) if (rb() < 0.4) s += '<rect x="' + wx.toFixed(1) + '" y="' + wy.toFixed(1) + '" width="1.5" height="1.6" fill="var(--lamp)" opacity=".5"/>';
        if (rb() < 0.7) { var tx = bx + bw * 0.5, ty = by - 12 * sc; // a water tower: legs, tank, cone
          s += '<path d="M' + (tx - 3.5 * sc) + ',' + by + ' L' + (tx - 3 * sc) + ',' + (ty + 7 * sc) + ' M' + (tx + 3.5 * sc) + ',' + by + ' L' + (tx + 3 * sc) + ',' + (ty + 7 * sc) + '" stroke="var(--mid)" stroke-width="1.2"/>';
          s += '<rect x="' + (tx - 4.5 * sc) + '" y="' + ty + '" width="' + 9 * sc + '" height="' + 7.5 * sc + '" fill="var(--mid)"/><path d="M' + (tx - 5 * sc) + ',' + ty + ' L' + tx + ',' + (ty - 4.5 * sc) + ' L' + (tx + 5 * sc) + ',' + ty + ' Z" fill="var(--mid)"/>'; }
        bx += bw;
      }
    }
    // the division's standings flags on the roof: one pole a team, the leader's tallest
    if (o.flags) {
      var fx0 = W * 0.06, step = 11 * sc;
      o.flags.forEach(function (f, k) {
        var fx = fx0 + k * step, ft = topAt(fx) - 8 * sc, ph = (25 - k * 3.2) * sc, py = ft - ph;
        s += '<rect x="' + (fx - 0.5) + '" y="' + py.toFixed(1) + '" width="1" height="' + ph.toFixed(1) + '" fill="var(--mid)"/>';
        s += '<path d="M' + (fx + 0.5) + ',' + py.toFixed(1) + ' l' + 9 * sc + ',' + 2.6 * sc + ' l-' + 9 * sc + ',' + 2.6 * sc + ' Z" fill="' + f[0] + '"/>';
        s += '<rect x="' + (fx + 0.5) + '" y="' + (py + 4.2 * sc).toFixed(1) + '" width="' + 3 * sc + '" height="' + 1 * sc + '" fill="' + f[1] + '"/>';
      });
    }
    return s;
  }

  // ---------------------------------------------------------------- the skyline (the seismograph as the upper deck)
  // One column a game across the full width: a win stands up from the deck as tall as the run margin; a loss hangs
  // under the deck, as deep as the margin, in the sky's reflected color; games not played yet are scaffolding ticks.
  // Light towers stand at each month's first game (lit at dusk), with the month's name on the concourse below.
  // Today's column has a crane lifting the next piece of the deck, in your team's color.
  function drawSkyline(svg, st, o) {
    var W = Math.max(200, svg.clientWidth || svg.parentNode.clientWidth), H = o.H;
    svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    var labZ = o.labels ? 15 : 0, lossZ = o.lossZ, deck = H - labZ - lossZ, sc = o.scale || 1, cw = W / 162;
    var band = o.band || 0, roof = deck - band; // the upper deck's body: wins rise from its roof
    var games = st.games, played = st.played, gid = 'gl' + (svg.id || 'x');
    var s = '<defs><radialGradient id="' + gid + '"><stop offset="0" stop-color="var(--lamp)" stop-opacity=".55"/><stop offset="1" stop-color="var(--lamp)" stop-opacity="0"/></radialGradient></defs>';
    function up(g) { return Math.min(roof - 8, (4 + g.m * 4.2) * sc); }
    function down(g) { return Math.min(lossZ - 3, (2 + g.m * 2.4) * sc); }
    // a running sim counts a game as played before its column rises (o.rising)
    function hOf(i) { var g = games[i]; if (i >= played || !g.win) return 0; var h = up(g); return o.rising && o.rising.i === i ? h * o.rising.p : h; }
    // light towers at each month's first game, and the two ends
    var towers = [0];
    for (var i = 1; i < 162; i++) if (month(games[i].day) !== month(games[i - 1].day)) towers.push(i);
    towers.push(162);
    // the horizon stands on a line above the deck's roof so it shows over the grandstand
    if (o.layers) s += farLayer(W, roof - 16 * sc, sc, o.motif, o.lit) + '<rect x="0" y="' + (roof - 16 * sc) + '" width="' + W + '" height="' + 16 * sc + '" fill="var(--far)"/>' + midLayer(W, roof, sc, o);
    var TH = o.towerH, lamp = o.lit ? 'var(--lamp)' : '#2a2e3a';
    towers.forEach(function (t, k) {
      var x = Math.min(W - 3, Math.max(3, t * cw)), th = (k === 0 || k === towers.length - 1) ? TH * 1.12 : TH, top = deck - th, lw = Math.max(6, TH * 0.11);
      if (o.lit) s += '<ellipse cx="' + x + '" cy="' + (top - lw * 0.25) + '" rx="' + lw * 2.2 + '" ry="' + lw * 1.3 + '" fill="url(#' + gid + ')"/>';
      s += '<rect x="' + (x - 1) + '" y="' + top + '" width="2" height="' + th + '" fill="var(--night)"/>';
      s += '<rect x="' + (x - lw / 2) + '" y="' + (top - lw * 0.55) + '" width="' + lw + '" height="' + lw * 0.6 + '" rx="1" fill="' + lamp + '"/>';
    });
    // the scaffolding (future games) and the preview of a sim's reach
    for (i = played; i < 162; i++) {
      var inPrev = o.preview && i >= o.preview[0] && i <= o.preview[1];
      s += '<rect x="' + (i * cw + cw * 0.25).toFixed(2) + '" y="' + (roof - (inPrev ? 8 : 5)) + '" width="' + Math.max(0.8, cw * 0.5).toFixed(2) + '" height="' + (inPrev ? 8 : 5) + '" fill="' + (inPrev ? 'var(--accent-ink)' : 'var(--future)') + '"/>';
    }
    // the silhouette: the deck's skyline, one step a game, and the dark mass below it
    var d = 'M0,' + H + ' L0,' + roof;
    for (i = 0; i < 162; i++) { var y = (roof - hOf(i)).toFixed(1); d += ' L' + (i * cw).toFixed(2) + ',' + y + ' L' + ((i + 1) * cw).toFixed(2) + ',' + y; }
    s += '<path d="' + d + ' L' + W + ',' + roof + ' L' + W + ',' + H + ' Z" fill="var(--night)"/>';
    // the concourse lights along the deck's body, lit with the towers
    if (o.lit && band >= 6) for (var wx = 3; wx < W; wx += 7) s += '<rect x="' + wx + '" y="' + (deck - band / 2 - 0.75) + '" width="2.5" height="1.5" fill="var(--lamp)" opacity=".38"/>';
    // the fascia: your two colors along the deck's front
    s += '<rect x="0" y="' + deck + '" width="' + W + '" height="' + (o.fascia || 3) + '" fill="var(--team-1)"/>';
    s += '<rect x="0" y="' + (deck + (o.fascia || 3)) + '" width="' + W + '" height="1" fill="var(--team-2)"/>';
    var below = deck + (o.fascia || 3) + 2;
    // losses hang under the deck
    for (i = 0; i < Math.min(played, 162); i++) {
      var g = games[i]; if (g.win) continue;
      var dh = down(g) * (o.rising && o.rising.i === i ? o.rising.p : 1);
      s += '<rect x="' + (i * cw + 0.15).toFixed(2) + '" y="' + below + '" width="' + Math.max(0.6, cw - 0.3).toFixed(2) + '" height="' + dh.toFixed(1) + '" fill="var(--loss)"/>';
    }
    // the game you tapped
    if (o.pick != null && o.pick < played) {
      g = games[o.pick];
      if (g.win) s += '<rect x="' + (o.pick * cw).toFixed(2) + '" y="' + (roof - up(g)).toFixed(1) + '" width="' + Math.max(1.6, cw).toFixed(2) + '" height="' + up(g).toFixed(1) + '" fill="var(--pick)"/>';
      else s += '<rect x="' + (o.pick * cw).toFixed(2) + '" y="' + below + '" width="' + Math.max(1.6, cw).toFixed(2) + '" height="' + down(g).toFixed(1) + '" fill="var(--pick)"/>';
    }
    // the month names on the concourse
    if (o.labels) towers.forEach(function (t, k) {
      if (k === towers.length - 1) return;
      var x0 = t * cw, x1 = towers[k + 1] * cw; if (x1 - x0 < 20) return;
      s += '<text x="' + ((x0 + x1) / 2).toFixed(1) + '" y="' + (H - 3) + '" text-anchor="middle" font-size="9" font-weight="700" letter-spacing="1" fill="var(--ink-3)">' + MO[month(games[t].day)].slice(0, 3).toUpperCase() + '</text>';
    });
    // the crane over today's column
    if (o.crane && played < 162) {
      var cx = (played + 0.5) * cw, mast = o.craneH, mx = cx - 16 * sc > 8 ? cx - 16 * sc : cx + 16 * sc, top = roof - mast;
      var jl = Math.min(mx, cx) - 10 * sc, jr = Math.max(mx, cx) + 6 * sc;
      s += '<rect x="' + (mx - 1.5) + '" y="' + top + '" width="3" height="' + mast + '" fill="var(--night)"/>';
      s += '<rect x="' + jl + '" y="' + (top - 1) + '" width="' + (jr - jl) + '" height="2.5" fill="var(--night)"/>';
      s += '<rect x="' + (mx - 3.5) + '" y="' + (top + 2) + '" width="7" height="6" fill="var(--night)"/>';
      s += '<line x1="' + cx + '" y1="' + (top + 1) + '" x2="' + cx + '" y2="' + (roof - 18 * sc) + '" stroke="var(--night)" stroke-width="1"/>';
      s += '<rect x="' + (cx - Math.max(3, cw * 1.5)) + '" y="' + (roof - 18 * sc) + '" width="' + Math.max(6, cw * 3) + '" height="' + 5 * sc + '" rx="1" fill="var(--accent)"/>';
      s += '<circle cx="' + jr + '" cy="' + top + '" r="2.2" fill="var(--accent)"/>';
      if (o.craneLabel) {
        var right = cx < W - 90, tx = right ? jr + 6 : jl - 6;
        s += '<text x="' + tx + '" y="' + (top + 4) + '" text-anchor="' + (right ? 'start' : 'end') + '" font-size="10.5" font-weight="800" fill="var(--sky-ink)">' + o.craneLabel + '</text>';
      }
    }
    // the season's biggest win flies a flag when the season is over
    if (o.flag && played >= 162) {
      var best = 0; for (i = 1; i < 162; i++) if (games[i].win && (!games[best].win || games[i].m > games[best].m)) best = i;
      var fx = (best + 0.5) * cw, fy = roof - up(games[best]);
      s += '<rect x="' + (fx - 0.6) + '" y="' + (fy - 16) + '" width="1.2" height="16" fill="var(--night)"/><path d="M' + fx + ',' + (fy - 16) + ' l11,3.5 l-11,3.5 Z" fill="var(--accent)"/>';
    }
    svg.innerHTML = s;
    return { cw: cw, W: W };
  }

  // ---------------------------------------------------------------- page building
  var state, sc, el = function (id) { return document.getElementById(id); };
  var desk = function () { return window.matchMedia('(min-width: 900px)').matches; };
  var calm = function () { return window.matchMedia('(prefers-reduced-motion: reduce)').matches; };
  function me() { return TEAMS[sc.team]; }
  function rec() { return state.W + '-' + state.L; }
  function capFor(i, lead) {
    var g = state.games[i];
    return (lead ? lead + ' · ' : 'Game ' + (i + 1) + ' · ') + fmtDate(g.day, true) + ' · <span class="' + (g.win ? 'w' : 'l') + '">' + (g.win ? 'W' : 'L') + ' ' + g.us + '-' + g.them + '</span> ' + (g.home ? 'vs' : 'at') + ' <b>' + g.opp + '</b>';
  }
  function pitchOf(i) { var d = dayDate(state.games[i].day).getUTCDay(); return i === sc.played ? sc.pitch : d === 0 ? '1:35 PM' : sc.pitch; }
  function dtNow() { return state.over || state.played >= 162 ? 180 : mins(pitchOf(state.played)) - sunset(state.games[state.played].day); }
  // The five tabs' icons, thin lines in the style (no baseball clichés): home plate, a lineup card, a crane (the one
  // that builds the deck), a ticket stub, an open scorebook. 24-unit grid, drawn with the text's color.
  var ICON = {
    'Home': '<path d="M5 4h14v8l-7 8-7-8z"/>',
    'Manage Team': '<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M9 8h7M9 12h7M9 16h5"/><path d="M7 8h.01M7 12h.01M7 16h.01" stroke-width="2.4"/>',
    'Improve Team': '<path d="M8 21V4M3 4h17M8 4l-4 4M8 4l4 4M17 4v7"/><rect x="15" y="11" width="4" height="3" rx=".5"/><path d="M5 21h6"/>',
    'Finances': '<path d="M3 7h18v3a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4z"/><path d="M15 7v10" stroke-dasharray="1.6 1.8"/>',
    'Library': '<path d="M12 6c-2-1.6-5-2-8-1.5V19c3-.5 6-.1 8 1.5 2-1.6 5-2 8-1.5V4.5C17 4 14 4.4 12 6zM12 6v14.5"/>'
  };
  SK.iconSet = function () { return Object.keys(ICON).map(function (k) { return '<figure>' + icon(k).replace('width="22" height="22"', 'width="48" height="48"') + '<figcaption>' + k + '</figcaption></figure>'; }).join(''); };
  function icon(t) { return '<svg class="ic" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICON[t] + '</svg>'; }
  function tabs(on) {
    return '<nav class="tabs" aria-label="Main">' + ['Home', 'Manage Team', 'Improve Team', 'Finances', 'Library'].map(function (t) {
      return '<a href="#" class="' + (t === on ? 'on' : '') + '">' + (desk() ? t : icon(t) + '<span>' + t.split(' ')[0] + '</span>') + '</a>';
    }).join('') + '</nav>';
  }
  function bar(on) {
    var t = me();
    return '<div class="bar"><button class="menu" aria-label="Menu">☰</button><span class="team">' + t[0] + ' ' + t[1] + '</span><span class="rec num" id="rec">' + rec() + (state.place ? ' · ' + state.place : '') + '</span>' + tabs(on) + '</div>';
  }
  function heroHTML(playing) {
    var t = me();
    if (playing != null) { // during a sim the hero follows the game being played
      var q = state.games[playing];
      return '<div class="when">Simming · ' + fmtDate(q.day) + ' · game ' + (playing + 1) + '</div><div class="match">' + (q.home ? q.opp : t[1]) + ' at<br>' + (q.home ? t[1] : q.opp) + '</div><div class="where">' + (q.win ? 'W' : 'L') + ' ' + q.us + '-' + q.them + '</div>';
    }
    if (state.played >= 162) return '<div class="when">Season over · ' + fmtDate(state.games[161].day) + '</div><div class="match num">' + rec() + '</div><div class="where">' + sc.race + '</div>';
    var g = state.games[state.played], p = pitchOf(state.played), night = mins(p) >= 17 * 60;
    var home = g.home ? t[1] : g.opp, away = g.home ? g.opp : t[1];
    var lead = state.played === 0 ? 'Opening Day' : night ? 'Tonight' : 'Today';
    return '<div class="when">' + lead + ' · ' + p + ' · ' + fmtDate(g.day) + ' · game ' + (state.played + 1) + '</div><div class="match">' + away + ' at<br>' + home + '</div><div class="where">' + (g.home ? t[4] : (g.opp === 'Curds' ? 'Creamery Park' : 'on the road')) + ' · ' + (state.played === sc.played ? sc.series : 'game ' + (state.played + 1)) + '</div>';
  }
  // Desktops have room in the sky's right side: the race, large (on phones the top bar carries the record).
  function raceInner() { return '<div class="big num">' + rec() + '</div><div>' + sc.race + '</div>'; }
  function raceHTML() { return state.played >= 162 ? '' : '<div class="race" id="race">' + raceInner() + '</div>'; }
  function sortedStand() { return state.stand.slice().sort(function (a, b) { return (b[1] - b[2]) - (a[1] - a[2]) || a[0].localeCompare(b[0]); }); }
  function standHTML() {
    var rows = sortedStand();
    var lw = rows[0][1], ll = rows[0][2];
    return '<div class="lab"><span>' + me()[5] + '</span><a href="#">Standings ›</a></div><table><tr><th>Team</th><th>W</th><th>L</th><th>GB</th></tr>' + rows.map(function (r) {
      var gb = ((lw - r[1]) + (r[2] - ll)) / 2;
      return '<tr class="' + (r[0] === me()[1] ? 'me' : '') + '"><td>' + r[0] + '</td><td>' + r[1] + '</td><td>' + r[2] + '</td><td>' + (gb === 0 ? '–' : gb.toFixed(1)) + '</td></tr>';
    }).join('') + '</table>';
  }
  function alertsHTML() {
    var n = sc.alerts;
    return '<a class="alerts" href="#"><span class="n">' + (n ? n : '✓') + '</span><span>' + (n ? n + ' alert' + (n > 1 ? 's' : '') + ' for your team' : 'Nothing needs you') + '</span><span class="go">Manage Team ›</span></a>';
  }
  function leftHTML() {
    var g = state.games[state.played] || {}, night = state.played < 162 && mins(pitchOf(state.played)) >= 17 * 60;
    if (state.played >= 162) return '<div class="lab"><span>The season</span></div><button class="sim" id="sim1">See the final standings</button><div class="simline">The postseason arrives with M5; until then Home rests here.</div>';
    return '<div class="lab"><span>Today</span><span class="num" id="left">' + (162 - state.played) + ' games left</span></div><button class="sim" id="sim1">Sim ' + (night ? 'tonight' : 'today') + '</button>' +
      '<div class="sims"><button data-sim="week">A week</button><button data-sim="month">A month</button><button data-sim="date">To a date</button><button data-sim="end">To the end</button></div><div class="simline" id="simline"></div>';
  }

  // How far each sim goes (the last game it plays), so the skyline can preview it.
  function reach(kind) {
    var p = state.played, g = state.games, day = g[p].day, i;
    if (kind === 'today') return p;
    if (kind === 'end') return 161;
    if (kind === 'week') { for (i = p; i < 162 && g[i].day < day + 7; i++); return i - 1; }
    if (kind === 'month') { var x = dayDate(day), lim = (Date.UTC(x.getUTCFullYear(), x.getUTCMonth() + 1, x.getUTCDate()) - DAY0) / 86400000; for (i = p; i < 162 && g[i].day < lim; i++); return i - 1; }
    return p;
  }

  var skyOpts = function () { return desk() ? { H: 246, lossZ: 46, labels: true, scale: 1.3, towerH: 146, crane: true, craneH: 100, band: 11 } : { H: 190, lossZ: 38, labels: true, scale: 1, towerH: 110, crane: true, craneH: 80, band: 9 }; };
  function redraw(extra) {
    var svg = el('skyline'); if (!svg) return;
    var o = skyOpts(); o.lit = state.lit; o.pick = state.pick; o.preview = state.preview; o.rising = state.rising; o.flag = true;
    if (state.layers) { o.layers = true; o.motif = me()[6]; o.park = me()[7]; o.flags = sortedStand().map(function (r) { return COLORS[r[0]]; }); }
    o.craneLabel = state.played < 162 ? (state.running ? 'game ' + (state.played + 1) : state.played === 0 ? 'Opening Day' : (mins(pitchOf(state.played)) >= 17 * 60 ? 'tonight' : 'today')) : '';
    for (var k in extra) o[k] = extra[k];
    drawSkyline(svg, state, o);
  }
  function caption() {
    var c = el('cap'); if (!c) return;
    var hint = desk() ? '<span class="hint">point at the skyline for any game</span>' : '';
    if (state.pick != null) c.innerHTML = '<span>' + capFor(state.pick) + '</span>' + hint;
    else if (state.played === 0) c.innerHTML = '<span><b>162 games to build.</b> Each win raises the deck; each loss hangs below it.</span>';
    else c.innerHTML = '<span>' + capFor(state.played - 1, state.played >= 162 ? 'Final game' : 'Last game') + '</span>' + hint;
  }

  function renderHome() {
    var app = el('app');
    app.className = 'home';
    app.innerHTML = '<div class="sky" id="sky">' + starsSVG(state.games[Math.min(state.played, 161)].day) + bar('Home') + '<div class="hero" id="hero">' + heroHTML() + '</div>' + raceHTML() + '<svg class="skyline" id="skyline" role="img" aria-label="The season so far: one column a game"></svg></div>' +
      '<div class="cap" id="cap"></div>' +
      '<div class="inside"><div class="col"><div class="sec" id="today">' + leftHTML() + '</div></div>' +
      '<div class="col"><div class="sec">' + alertsHTML() + '</div><div class="sec"><div class="lab"><span>Around the league</span><a href="#">News ›</a></div><ul class="news">' + sc.news.map(function (n) { return '<li>' + n + '</li>'; }).join('') + '</ul></div></div>' +
      '<div class="col"><div class="sec" id="stand">' + standHTML() + '</div></div></div>';
    state.lit = applySky(dtNow());
    redraw(); caption(); wireHome();
  }

  function wireHome() {
    var svg = el('skyline');
    function pickAt(ev) {
      var r = svg.getBoundingClientRect(), i = Math.floor((ev.clientX - r.left) / (r.width / 162));
      var p = i >= 0 && i < state.played ? i : null;
      if (p !== state.pick) { state.pick = p; redraw(); caption(); }
    }
    svg.addEventListener('pointermove', function (ev) { if (ev.pointerType === 'mouse' && !state.running) pickAt(ev); });
    svg.addEventListener('pointerdown', function (ev) { if (!state.running) pickAt(ev); });
    svg.addEventListener('pointerleave', function (ev) { if (ev.pointerType === 'mouse') { state.pick = null; redraw(); caption(); } });
    var sim1 = el('sim1'); if (!sim1) return;
    sim1.onclick = function () { if (state.played >= 162) return; if (state.running) { state.stop = true; return; } runSim(reach('today')); };
    [].forEach.call(document.querySelectorAll('[data-sim]'), function (b) {
      var k = b.getAttribute('data-sim');
      b.onmouseenter = b.onfocus = function () { if (state.running || k === 'date') return; var e = reach(k); state.preview = [state.played, e]; redraw(); simline(e); };
      b.onmouseleave = b.onblur = function () { if (state.running) return; state.preview = null; redraw(); simline(); };
      b.onclick = function () { if (state.running) return; if (k === 'date') return openDate(); state.preview = null; runSim(reach(k)); };
    });
    simline();
  }
  function simline(e) {
    var s = el('simline'); if (!s) return;
    if (e == null) { s.textContent = ''; return; }
    var n = e - state.played + 1;
    s.textContent = 'Plays ' + n + ' game' + (n > 1 ? 's' : '') + ', through ' + fmtDate(state.games[e].day) + '.';
  }

  // ---------------------------------------------------------------- the sim's motion
  // The drawing follows the sim and never holds it back: in the game, each finished day raises its column. Here a
  // fake sim plays one game every STEP ms. The sky turns to night while games are played, the crane walks right,
  // each column rises (or hangs) over --t-rise, the record and the caption count along; Stop ends it after the
  // current day. When it ends the sky returns to the next first pitch's light. Reduced motion: no tweening.
  var STEP = 170;
  function tweenSky(to, ms, done) {
    var from = cur.dt, t0 = performance.now();
    if (calm() || ms === 0) { state.lit = applySky(to); redraw(); return done && done(); }
    (function f(now) {
      var p = Math.max(0, Math.min(1, (now - t0) / ms)), e = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
      var lit = applySky(from + (to - from) * e);
      if (lit !== state.lit) { state.lit = lit; redraw(); }
      if (p < 1) requestAnimationFrame(f); else if (done) done();
    })(t0);
  }
  function runSim(last) {
    state.running = true; state.stop = false; state.pick = null;
    var b = el('sim1'); b.textContent = 'Stop'; b.classList.add('stop');
    [].forEach.call(document.querySelectorAll('[data-sim]'), function (x) { x.disabled = true; });
    var n0 = state.played;
    el('simline').textContent = 'Simming: 0 of ' + (last - n0 + 1) + ' games';
    tweenSky(160, 600, function next() {
      if (state.stop || state.played > last) return finish();
      playOne(function () { el('simline').textContent = 'Simming: ' + (state.played - n0) + ' of ' + (last - n0 + 1) + ' games'; setTimeout(next, calm() ? 0 : STEP - 120); });
    });
    function finish() {
      state.running = false; state.rising = null;
      el('hero').innerHTML = heroHTML(); el('today').innerHTML = leftHTML(); wireHome();
      tweenSky(dtNow(), 900);
      redraw(); caption();
    }
  }
  function playOne(done) {
    var i = state.played, g = state.games[i], t0 = performance.now(), dur = calm() ? 0 : 240;
    state.played++; if (g.win) state.W++; else state.L++;
    state.stand.forEach(function (r) { if (r[0] === me()[1]) { r[1] = state.W; r[2] = state.L; } });
    el('rec').textContent = rec() + (state.place ? ' · ' + state.place : '');
    if (el('race')) el('race').innerHTML = raceInner();
    el('stand').innerHTML = standHTML();
    var left = el('left'); if (left) left.textContent = (162 - state.played) + ' games left';
    el('cap').innerHTML = '<span>' + capFor(i) + '</span>';
    el('hero').innerHTML = heroHTML(i);
    (function f(now) {
      var p = dur ? Math.max(0, Math.min(1, (now - t0) / dur)) : 1;
      state.rising = { i: i, p: 1 - Math.pow(1 - p, 3) }; redraw();
      if (p < 1) requestAnimationFrame(f); else { state.rising = null; done(); }
    })(t0);
  }

  // ---------------------------------------------------------------- the popup: Sim to a date
  // A bottom sheet on phones, a dialog on desktops (one popup stack; Escape or Back closes it). You choose where to
  // stop on the same skyline (tap a point in the scaffolding) or with a quick pick.
  function openDate() {
    var p = state.played, g = state.games, picks = [];
    var i = p; while (i + 1 < 162 && g[i + 1].opp === g[p].opp && g[i + 1].home === g[p].home) i++;
    picks.push(['End of this series', i]);
    for (i = p; i + 1 < 162 && g[i + 1].day === g[i].day + 1; i++); picks.push(['Next off day', i]);
    for (i = p; i + 1 < 162 && g[i + 1].day < 109; i++); if (g[p].day < 109) picks.push(['All-Star break', i]);
    var m = month(g[p].day); for (i = p; i + 1 < 162 && month(g[i + 1].day) === m; i++); picks.push(['End of ' + MO[m], i]);
    for (; i + 1 < 162 && month(g[i + 1].day) === m + 1; i++); if (m + 1 < 9) picks.push(['End of ' + MO[m + 1], i]);
    picks.push(['To the end', 161]);
    var seen = {}; picks = picks.filter(function (x) { if (seen[x[1]]) return false; seen[x[1]] = 1; return true; });
    var sel = (picks.filter(function (x) { return x[0] === 'All-Star break'; })[0] || picks[Math.min(2, picks.length - 1)])[1];
    var wrap = document.createElement('div');
    wrap.className = 'scrim'; wrap.id = 'pop';
    wrap.innerHTML = '<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="popt"><div class="grab"></div><h2 id="popt">Sim to a date</h2><p>Tap the skyline where you want to stop, or pick one.</p>' +
      '<div class="pickline"><svg id="pickline" width="100%"></svg></div><div class="picks" id="picks"></div><div class="sum" id="psum"></div>' +
      '<div class="acts"><button class="no" id="pno">Cancel</button><button class="yes" id="pyes"></button></div></div>';
    document.body.appendChild(wrap);
    function draw() {
      var o = desk() ? { H: 124, lossZ: 24, labels: true, scale: 0.6, towerH: 70, band: 5 } : { H: 108, lossZ: 20, labels: true, scale: 0.5, towerH: 60, band: 4 };
      o.lit = state.lit; o.preview = [p, sel]; o.crane = true; o.craneH = o.towerH * 0.8; o.craneLabel = '';
      var geo = drawSkyline(el('pickline'), state, o), x = (sel + 1) * geo.cw;
      el('pickline').insertAdjacentHTML('beforeend', '<rect x="' + (x - 0.75) + '" y="6" width="1.5" height="' + (o.H - o.lossZ - 21 - o.band) + '" fill="var(--sky-ink)"/><path d="M' + x + ',6 l10,4 l-10,4 Z" fill="var(--accent-ink)"/>');
      el('picks').innerHTML = picks.map(function (x) { return '<button data-i="' + x[1] + '" class="' + (x[1] === sel ? 'on' : '') + '">' + x[0] + '</button>'; }).join('');
      var n = sel - p + 1;
      el('psum').innerHTML = 'Plays <b>' + n + ' game' + (n > 1 ? 's' : '') + '</b>, through <b>' + fmtDate(g[sel].day) + '</b>' + (sel < 161 ? '. Home stops before game ' + (sel + 2) + '.' : ', the last day of the season.');
      el('pyes').textContent = 'Sim ' + n + ' game' + (n > 1 ? 's' : '');
      [].forEach.call(el('picks').children, function (b) { b.onclick = function () { sel = +b.getAttribute('data-i'); draw(); }; });
    }
    draw();
    el('pickline').addEventListener('pointerdown', function (ev) {
      var r = this.getBoundingClientRect(), i = Math.floor((ev.clientX - r.left) / (r.width / 162));
      if (i >= p && i < 162) { sel = i; draw(); }
    });
    function close() { wrap.remove(); document.removeEventListener('keydown', esc); }
    function esc(e) { if (e.key === 'Escape') close(); }
    document.addEventListener('keydown', esc);
    wrap.onclick = function (e) { if (e.target === wrap) close(); };
    el('pno').onclick = close;
    el('pyes').onclick = function () { close(); runSim(sel); };
  }

  // ---------------------------------------------------------------- a dense page: the batting leaders (Library)
  // Every page keeps a slim slice of the same sky as its header, with the skyline in miniature along its foot; the
  // table sits on the night below it. Your players carry your fascia color on their row's edge.
  var HIT = [ // name, team code, mine, PA, AVG, OBP, SLG, HR, RBI, SB, WAR
    ['Malik Jordan', 'SEA', 0, 402, .336, .409, .571, 21, 64, 9, 4.6], ['Omar Valenzuela', 'LAT', 0, 398, .291, .377, .604, 29, 77, 2, 4.1],
    ['Cooper Graves', 'NYB', 1, 411, .302, .388, .552, 22, 70, 11, 4.4], ['Tyson Espinoza', 'PHI', 0, 389, .268, .351, .588, 27, 73, 0, 3.0],
    ['Ryan Foster', 'DET', 0, 420, .310, .372, .531, 17, 59, 18, 4.0], ['Wesley Statia', 'CHE', 0, 377, .284, .392, .497, 15, 55, 4, 3.3],
    ['Franklin Rosa', 'NYB', 1, 398, .279, .346, .536, 24, 69, 3, 3.1], ['Peter Chandler', 'TOR', 0, 405, .297, .369, .503, 16, 61, 6, 2.9],
    ['Dane Acosta', 'NM', 0, 366, .288, .355, .512, 18, 57, 1, 2.2], ['Gus Yeh', 'SD', 0, 390, .305, .380, .474, 9, 44, 22, 3.6],
    ['Jay Fitch', 'BOS', 0, 412, .262, .366, .489, 20, 66, 5, 2.4], ['Andre Sampson', 'WI', 0, 381, .274, .331, .515, 23, 62, 7, 2.6],
    ['Quentin Matthews', 'ATL', 0, 396, .293, .358, .477, 12, 50, 14, 2.8], ['Edgar Medina', 'NYB', 1, 364, .281, .350, .478, 13, 48, 2, 1.9],
    ['Noah McDonald', 'OH', 0, 401, .270, .342, .480, 19, 58, 8, 2.0], ['Brad Hodges', 'VA', 0, 385, .265, .349, .470, 17, 54, 3, 1.7]
  ];
  var COLS = [['AVG', 4, 3], ['OBP', 5, 3], ['SLG', 6, 3], ['OPS', -1, 3], ['HR', 7, 0], ['RBI', 8, 0], ['SB', 9, 0], ['WAR', 10, 1]];
  function val(r, c) { return c[1] < 0 ? r[5] + r[6] : r[c[1]]; }
  function fmt(v, d) { return d === 3 ? v.toFixed(3).replace(/^0/, '') : d === 1 ? v.toFixed(1) : String(v); }
  function renderLeaders() {
    var app = el('app'); app.className = 'leaders';
    app.innerHTML = '<div class="band sky" id="sky">' + starsSVG(state.games[Math.min(state.played, 161)].day) + bar('Library') + '<div class="crumb"><a href="#" style="color:inherit;font-weight:600">Library</a> › Leaders</div><h1>Batting leaders</h1><svg id="mini" class="mini"></svg></div>' +
      '<div class="page"><div class="chips"><button class="on">Batting</button><button>Pitching</button><span class="gap"></span><button>UL</button><button>DL</button><button class="on">All</button></div>' +
      '<div class="scroller"><table class="lead" id="lead"></table></div><div class="foot">Hitters with 3.1 plate appearances per team game (295 after 95 games). Tap a column to sort it; tap a hitter for his page.</div></div>';
    state.lit = applySky(dtNow());
    var sortBy = 3;
    function table() {
      var c = COLS[sortBy], rows = HIT.slice().sort(function (a, b) { return val(b, c) - val(a, c); });
      el('lead').innerHTML = '<tr><th></th><th>Hitter</th>' + COLS.map(function (x, k) { return '<th data-k="' + k + '" class="' + (k === sortBy ? 'sort' : '') + '" style="cursor:pointer">' + x[0] + (k === sortBy ? ' ▾' : '') + '</th>'; }).join('') + '</tr>' +
        rows.map(function (r, n) {
          return '<tr class="' + (r[2] ? 'me' : '') + '"><td class="rank">' + (n + 1) + '</td><td class="who">' + r[0] + '<small>' + r[1] + '</small></td>' + COLS.map(function (x, k) { return '<td class="' + (k === sortBy ? 'sort' : '') + '">' + fmt(val(r, x), x[2]) + '</td>'; }).join('') + '</tr>';
        }).join('');
      [].forEach.call(el('lead').querySelectorAll('th[data-k]'), function (th) { th.onclick = function () { sortBy = +th.getAttribute('data-k'); table(); }; });
    }
    table();
    drawSkyline(el('mini'), state, { H: desk() ? 40 : 32, lossZ: desk() ? 10 : 8, labels: false, scale: desk() ? 0.42 : 0.3, towerH: desk() ? 30 : 24, lit: state.lit, fascia: 2, band: 3 });
  }

  // ---------------------------------------------------------------- boot
  SK.boot = function () {
    var q = {}; location.search.replace(/[?&]([^=&]+)=([^&]*)/g, function (_, k, v) { q[k] = decodeURIComponent(v); });
    sc = SCEN[q.s] || SCEN['nyb-mid'];
    var t = TEAMS[sc.team], tok = SK.teamTokens(t[2], t[3]);
    for (var k in tok) document.documentElement.style.setProperty(k, tok[k]);
    state = { games: makeSeason(sc), played: sc.played, W: sc.W, L: sc.L, over: !!sc.over, place: sc.place, pick: null,
      stand: sc.stand.map(function (r) { return r.slice(); }), layers: q.layers !== '0' };
    document.title = 'The skyline: ' + t[1];
    var render = q.page === 'leaders' ? renderLeaders : renderHome;
    render();
    if (q.pick) { state.pick = +q.pick; redraw(); caption(); }
    if (q.preview) { state.preview = [state.played, reach(q.preview)]; redraw(); simline(state.preview[1]); var b = document.querySelector('[data-sim="' + q.preview + '"]'); if (b) b.classList.add('on'); }
    if (q.popup === 'date') openDate();
    if (q.freeze === 'sim') { // a still of a running sim, for the screenshots: "A month", the 5th game's column rising
      var last = reach('month'), n0 = state.played; STEP = 1e9;
      state.games[state.played + 4].win = true; state.games[state.played + 4].us = 6; state.games[state.played + 4].them = 2; state.games[state.played + 4].m = 4;
      for (var j = 0; j < 5; j++) { var g = state.games[state.played++]; if (g.win) state.W++; else state.L++; }
      state.stand.forEach(function (r) { if (r[0] === me()[1]) { r[1] = state.W; r[2] = state.L; } });
      state.running = true; state.lit = applySky(160);
      el('rec').textContent = rec() + ' · ' + state.place; el('stand').innerHTML = standHTML(); el('race').innerHTML = raceInner();
      el('left').textContent = (162 - state.played) + ' games left';
      var b1 = el('sim1'); b1.textContent = 'Stop'; b1.classList.add('stop');
      el('simline').textContent = 'Simming: 5 of ' + (last - n0 + 1) + ' games';
      el('cap').innerHTML = '<span>' + capFor(state.played - 1) + '</span>'; el('hero').innerHTML = heroHTML(state.played - 1);
      state.rising = { i: state.played - 1, p: 0.55 }; redraw();
    }
    var w = window.innerWidth;
    window.addEventListener('resize', function () { if (window.innerWidth !== w) { w = window.innerWidth; render(); } });
  };
})();
