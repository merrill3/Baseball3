// Diamond Dash, Home style "The skyline": the scene behind the deck (Session 42a, part 3; a design proposal, not
// the game's code). Every one of the 30 parks gets its own scene from a few ingredients (the city's horizon, a
// landmark-type element, a grandstand style, trees, the park's quirk), and everything follows a day clock (sunrise,
// the sun's height, sunset, the stadium's hours). Animated life (birds, bats, fireflies, planes, fog, a train...)
// lives in two thin layers in front of and behind the skyline, so redrawing the deck never restarts it.
// Loaded before skyline.js; window.SKS. Decisions: notes.md, "The scenes and the day clock".
(function () {
  'use strict';
  var SKS = window.SKS = {};
  var NIGHT = '#0b0d14';
  function rgb(h) { h = h.replace('#', ''); return [0, 2, 4].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
  function hex(c) { return '#' + c.map(function (v) { v = Math.max(0, Math.min(255, Math.round(v))); return (v < 16 ? '0' : '') + v.toString(16); }).join(''); }
  function mix(a, b, t) { var x = rgb(a), y = rgb(b); return hex([0, 1, 2].map(function (i) { return x[i] + (y[i] - x[i]) * t; })); }
  function rgba(h, a) { return 'rgba(' + rgb(h).join(',') + ',' + a + ')'; }
  function rng(seed) { var s = seed; return function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function f1(v) { return (+v).toFixed(1); }
  function R(x, y, w, h, fill, more) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(Math.max(0, w)) + '" height="' + f1(Math.max(0, h)) + '" fill="' + fill + '"' + (more || '') + '/>'; }
  function P(d, fill, more) { return '<path d="' + d + '" fill="' + fill + '"' + (more || '') + '/>'; }
  SKS.util = { mix: mix, rgba: rgba, rng: rng, clamp: clamp };

  // ---------------------------------------------------------------- the 30 scenes
  // h: the city's horizon (towers k = height, mountains, mesas, hills, plains, desert); stand: the far grandstand's
  // style (classic arcade, modern cantilever roof, open, roof = a retractable roof's arch, bleachers); trees; x: the
  // landmark-type elements and life; quirk: the odd five parks (DESIGN.md section 6). Shapes are generated, never a
  // real building's likeness.
  var S = SKS.SCENES = {
    NYB: { h: 'towers', k: 1.1, stand: 'classic', trees: '', x: ['watertowers'], quirk: 'cornerlot' },
    ORL: { h: 'plains', stand: 'open', trees: 'palms', x: ['lake', 'herons'] },
    ATL: { h: 'hills', k2: 'towers', k: 0.6, stand: 'modern', trees: 'orchard', fruit: '#f4a261', x: ['fireflies'] },
    PHI: { h: 'towers', k: 0.75, stand: 'classic', trees: '', x: ['rowhouses', 'fireflies'] },
    NSH: { h: 'hills', k2: 'towers', k: 0.55, stand: 'modern', trees: 'leafy', x: ['signs', 'fireflies'] },
    CHE: { h: 'towers', k: 1.05, stand: 'classic', trees: '', x: ['lake'], quirk: 'elevated' },
    DET: { h: 'towers', k: 0.7, stand: 'classic', trees: '', x: ['stacks', 'river'] },
    IND: { h: 'plains', stand: 'modern', trees: 'leafy', x: ['pagoda', 'watertower'] },
    MI: { h: 'hills', stand: 'open', trees: 'orchard', fruit: '#9e1b32', bloom: true, x: ['fireflies', 'petals'] },
    WI: { h: 'plains', stand: 'roof', trees: 'leafy', x: ['silos'] },
    LA4: { h: 'hills', k2: 'towers', k: 0.7, stand: 'modern', trees: 'palms', x: ['freeway'] },
    SF: { h: 'hills', k2: 'towers', k: 0.65, stand: 'modern', trees: '', x: ['bridge', 'fog', 'gulls'] },
    PHX: { h: 'desert', stand: 'roof', trees: 'saguaro', x: ['shimmer'] },
    SEA: { h: 'forest', stand: 'roof', trees: 'pines', x: ['volcano', 'mist', 'gulls'] },
    MTL: { h: 'hills', k2: 'towers', k: 0.6, stand: 'classic', trees: 'leafy', x: ['harbor'] },
    NYC: { h: 'towers', k: 1.35, stand: 'modern', trees: '', x: ['cabs'] },
    TOR: { h: 'towers', k: 0.9, stand: 'modern', trees: 'pines', x: ['lake'], quirk: 'ravine' },
    BOS: { h: 'towers', k: 0.65, stand: 'classic', trees: '', x: ['rowhouses', 'harbor'] },
    VA: { h: 'ridges', stand: 'classic', trees: 'leafy', x: ['smokehouse', 'fireflies'] },
    PA: { h: 'hills', k2: 'towers', k: 0.7, stand: 'modern', trees: '', x: ['truss', 'river'], quirk: 'incline' },
    CHD: { h: 'towers', k: 1.0, stand: 'classic', trees: '', x: ['lake', 'oven'] },
    AUS: { h: 'hills', k2: 'towers', k: 0.6, stand: 'modern', trees: 'leafy', x: ['archbridge', 'bats'] },
    OH: { h: 'plains', stand: 'modern', trees: 'leafy', x: ['coaster'] },
    OKC: { h: 'plains', stand: 'modern', trees: '', x: ['storm', 'turbines'] },
    DAK: { h: 'plains', stand: 'bleachers', trees: '', x: ['turbines', 'pheasants'], quirk: 'prairie' },
    LAT: { h: 'hills', stand: 'open', trees: 'palms', x: ['stringlights'] },
    SD: { h: 'hills', stand: 'modern', trees: 'palms', x: ['harbor', 'gulls'] },
    SLC: { h: 'mountains', stand: 'modern', trees: 'pines', x: [] },
    LV: { h: 'desert', k2: 'neon', k: 0.9, stand: 'modern', trees: 'palms', x: [] },
    NM: { h: 'mesas', stand: 'open', trees: '', x: ['balloons'] }
  };

  // ---------------------------------------------------------------- the day clock
  // Sunrise and sunset by date on one curve for 40 degrees north (local daylight time). The sun's height (degrees) is
  // a sine across the day, flattened near the horizon; after sunset it sinks 0.2 degrees a minute (twilight ends at
  // about -18, 90 minutes after). Morning skies are cooler and pinker than evening ones at the same height.
  var DAY0 = Date.UTC(2027, 2, 25);
  // Each home city's latitude, longitude (degrees west) and its time zone's meridian; Phoenix keeps standard time
  // all year. The sun's height comes from these by the usual formula (declination, hour angle), so 8:50 PM in June
  // is deep night in Phoenix, twilight in Orlando and still sunset in Seattle and Detroit.
  var GEO = { NYB: [40.7, 74.0, 75], NYC: [40.7, 74.0, 75], ORL: [28.5, 81.4, 75], ATL: [33.7, 84.4, 75], PHI: [39.95, 75.2, 75], NSH: [36.2, 86.8, 90],
    CHE: [41.9, 87.6, 90], CHD: [41.9, 87.6, 90], DET: [42.3, 83.0, 75], IND: [39.8, 86.2, 75], MI: [43.0, 85.7, 75], WI: [43.0, 87.9, 90],
    LA4: [34.05, 118.2, 120], LAT: [34.05, 118.2, 120], SF: [37.8, 122.4, 120], PHX: [33.45, 112.1, 105, 'noDST'], SEA: [47.6, 122.3, 120], MTL: [45.5, 73.6, 75],
    TOR: [43.65, 79.4, 75], BOS: [42.35, 71.1, 75], VA: [37.5, 77.4, 75], PA: [40.44, 80.0, 75], AUS: [30.27, 97.7, 90], OH: [39.96, 83.0, 75],
    OKC: [35.47, 97.5, 90], DAK: [43.55, 96.7, 90], SD: [32.7, 117.2, 120], SLC: [40.76, 111.9, 105], LV: [36.17, 115.1, 120], NM: [35.08, 106.65, 105] };
  SKS.GEO = GEO;
  var RAD = Math.PI / 180;
  function solar(day, team) {
    var g = GEO[team] || [40, 75, 75], doy = 84 + day, decl = 23.44 * Math.sin(2 * Math.PI * (284 + doy) / 365) * RAD, lat = g[0] * RAD;
    var noon = 12 * 60 + (g[1] - g[2]) * 4 + (g[3] ? 0 : 60), h0 = Math.acos(Math.max(-1, Math.min(1, (Math.sin(-0.83 * RAD) - Math.sin(lat) * Math.sin(decl)) / (Math.cos(lat) * Math.cos(decl))))) / RAD;
    return { lat: lat, decl: decl, noon: noon, rise: noon - h0 * 4, set: noon + h0 * 4 };
  }
  SKS.sunset = function (day, team) { return solar(day, team).set; };
  SKS.sunrise = function (day, team) { return solar(day, team).rise; };
  function elevation(min, day, team) {
    var s0 = solar(day, team), ha = (min - s0.noon) / 4 * RAD;
    return Math.asin(Math.sin(s0.lat) * Math.sin(s0.decl) + Math.cos(s0.lat) * Math.cos(s0.decl) * Math.cos(ha)) / RAD;
  }
  var EVE = [[-30, ['#04060f', '#0a1028', '#141a38', '#1e2244']], [-14, ['#060914', '#0d1430', '#1a2246', '#2a2f55']], [-6, ['#18214b', '#4b3a6e', '#a85a48', '#d9894e']],
    [-1, ['#2b3f7c', '#8a5784', '#e27f3f', '#f3b064']], [12, ['#3f6fb0', '#8fa6c9', '#e9c08a', '#f6d9a4']], [30, ['#3a78c4', '#6aa3db', '#a9cde9', '#d8e9f2']], [60, ['#2f6fc4', '#5d9de0', '#9fcbee', '#cfe6f5']]];
  var MORN = [[-30, EVE[0][1]], [-14, ['#080c22', '#161c44', '#2c2f5c', '#3c3a66']], [-6, ['#1f2d5c', '#4f4f86', '#a7708f', '#d9909a']],
    [-1, ['#3a5b95', '#9b88b5', '#f0a58e', '#f8cf9e']], [12, ['#4a7cc0', '#97b6da', '#f1d0b0', '#f8e2c4']], [30, ['#4581c8', '#79addf', '#b6d6ee', '#dcebf4']], [60, EVE[6][1]]];
  function stops(e, morning) {
    var K = morning ? MORN : EVE, a = K[0], b = K[K.length - 1];
    for (var i = 0; i < K.length - 1; i++) if (e >= K[i][0] && e <= K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
    if (e < K[0][0]) b = a; if (e > b[0]) a = b;
    var t = a === b ? 0 : (e - a[0]) / (b[0] - a[0]);
    return a[1].map(function (c, k) { return mix(c, b[1][k], clamp(t, 0, 1)); });
  }
  var PHASES = [[-18, 'night'], [-6, 'twilight'], [-1, 'dusk'], [3, 'sunset'], [14, 'golden hour'], [35, 'afternoon'], [99, 'midday']];
  // env: everything the scene needs to know about a moment. pitch: today's first pitch (minutes), or null on a day
  // with no game; the stadium's lights burn from 90 minutes before it to 200 after, when the sun is low.
  SKS.env = function (min, day, pitch, team) {
    min = ((min % 1440) + 1440) % 1440;
    var e = elevation(min, day, team), morning = min < solar(day, team).noon, game = pitch != null && min >= pitch - 90 && min <= pitch + 200;
    var x = dayDate(day), name = 'midday';
    for (var i = 0; i < PHASES.length; i++) if (e <= PHASES[i][0]) { name = PHASES[i][1]; break; }
    if (morning && e < 3 && e > -18) name = e > -1 ? 'sunrise' : 'dawn';
    return { team: team, min: min, day: day, e: e, morning: morning, phase: name, lit: game && e < 25, game: game,
      city: e < 2, late: min > 23 * 60 + 30 || min < 5 * 60 + 30, month: x.getUTCMonth(), date: x.getUTCDate(), weekday: x.getUTCDay(),
      stars: clamp((-e - 4) / 10, 0, 1), moon: clamp((-e - 2) / 8, 0, 1), sunUp: e > -2 && e < 32 };
  };
  function dayDate(d) { return new Date(DAY0 + d * 86400000); }
  SKS.dayDate = dayDate;
  SKS.fmtMin = function (m) { m = Math.round(m) % 1440; var h = Math.floor(m / 60), mm = m % 60; return ((h + 11) % 12 + 1) + ':' + (mm < 10 ? '0' : '') + mm + (h < 12 ? ' AM' : ' PM'); };
  // The sky's tokens for a moment, set on an element (the page's root, or one card in a grid).
  SKS.applySky = function (env, target) {
    var st = stops(env.e, env.morning), R2 = (target || document.documentElement).style;
    st.forEach(function (c, i) { R2.setProperty('--sky-' + i, c); });
    var dark = env.e < -6;
    R2.setProperty('--loss', rgba(mix(st[3], '#ffffff', 0.15), dark ? 0.42 : 0.36));
    R2.setProperty('--stars', String(env.stars)); R2.setProperty('--moon', String(env.moon));
    var far = mix(mix(st[3], st[1], 0.35), NIGHT, 0.3);
    R2.setProperty('--far', far); R2.setProperty('--far-2', mix(far, st[3], 0.4));
    R2.setProperty('--mid', mix(st[2], NIGHT, 0.64)); R2.setProperty('--mid-2', mix(st[2], NIGHT, 0.5));
    R2.setProperty('--snow', mix(st[3], '#ffffff', dark ? 0.15 : 0.6));
    R2.setProperty('--water', mix(st[2], st[1], 0.35)); R2.setProperty('--water-2', mix(st[3], '#ffffff', 0.2));
    R2.setProperty('--cloud', env.e > 14 ? '#ffffff' : env.e > -4 ? mix(st[3], '#ffffff', 0.25) : mix(st[1], '#ffffff', 0.06));
    R2.setProperty('--cloud-lit', env.e > 14 ? '#ffffff' : mix(st[2], '#ffd9a0', 0.4));
    R2.setProperty('--cloud-a', String(env.e > 14 ? 0.85 : env.e > -4 ? 0.62 : env.stars > 0.5 ? 0.25 : 0.4));
    R2.setProperty('--sun', env.e > 14 ? '#fffbe8' : mix('#ffd27a', '#ff8a3d', clamp((14 - env.e) / 14, 0, 1)));
    R2.setProperty('--rim', mix(st[3], '#ffe2b0', 0.5));
    R2.setProperty('--bird', env.e > 8 ? mix(st[1], NIGHT, 0.55) : NIGHT);
    return env.lit;
  };

  // ---------------------------------------------------------------- the moon and the clouds (the whole sky's layer)
  SKS.moonPhase = function (day) { var p = ((DAY0 + day * 86400000 + 2 * 3600000 - Date.UTC(2000, 0, 6, 18, 14)) / 86400000) % 29.530588; return p / 29.530588; };
  SKS.skySVG = function (env, id) {
    var r = rng(77), rc = rng(1000 + env.day * 7 + (env.team ? env.team.charCodeAt(0) * 13 + env.team.length * 97 : 0)), s = '<svg class="stars" aria-hidden="true" width="100%" height="100%">', c, k;
    s += '<defs><filter id="cb' + id + '" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="' + (env.e > 14 ? 2.2 : 4) + '"/></filter></defs>';
    s += '<g filter="url(#cb' + id + ')" style="opacity:var(--cloud-a)">';
    if (env.e > 14) for (c = 0; c < 4; c++) { // cumulus: heaps of puffs on a flat base, lit from above
      var cx = 4 + rc() * 92, cy = 40 + rc() * 16, n = 4 + Math.floor(rc() * 4), w0 = 10 + rc() * 10;
      s += '<g><svg x="' + cx + '%" y="' + cy + '%" overflow="visible">';
      for (k = 0; k < n; k++) { var px = (k - n / 2) * w0 * 0.9, pr = w0 * (0.7 + rc() * 0.7) * (1 - Math.abs(k - n / 2) / n); s += '<circle cx="' + f1(px) + '" cy="' + f1(-pr * 0.5) + '" r="' + f1(pr) + '" style="fill:var(--cloud)"/>'; }
      s += '<rect x="' + f1(-n * w0 * 0.55) + '" y="-2" width="' + f1(n * w0 * 1.1) + '" height="5" rx="2.5" style="fill:var(--cloud)" opacity=".9"/></svg></g>';
    } else for (c = 0; c < 5; c++) { // streaks at sunset and at night, lit underneath by the low sun
      var sx = (rc() * 100).toFixed(1), sy = (34 + rc() * 24).toFixed(1), rx = 40 + rc() * 110, ry = 2.5 + rc() * 4;
      s += '<svg x="' + sx + '%" y="' + sy + '%" overflow="visible"><ellipse rx="' + f1(rx) + '" ry="' + f1(ry) + '" style="fill:var(--cloud)"/><ellipse cy="3" rx="' + f1(rx * 0.8) + '" ry="' + f1(ry * 0.5) + '" style="fill:var(--cloud-lit)" opacity=".7"/></svg>';
    }
    s += '</g><g style="opacity:var(--stars)">';
    for (var i = 0; i < 56; i++) {
      var tw = r() < 0.25 ? '<animate attributeName="opacity" values="1;.25;1" dur="' + (2 + r() * 3).toFixed(1) + 's" repeatCount="indefinite"/>' : '';
      s += '<circle cx="' + (r() * 100).toFixed(1) + '%" cy="' + (r() * 62).toFixed(1) + '%" r="' + (0.5 + r() * 0.9).toFixed(2) + '" fill="#fff" opacity="' + (0.4 + r() * 0.6).toFixed(2) + '">' + tw + '</circle>';
    }
    // the moon: only its lit part is drawn (the bright limb plus the terminator's half-ellipse), so the dark side is
    // the night itself; waxing lit on the right, waning on the left
    var ph = SKS.moonPhase(env.day), illum = (1 - Math.cos(2 * Math.PI * ph)) / 2, mr = 10, rx = Math.abs(Math.cos(2 * Math.PI * ph)) * mr, cres = ph < 0.25 || ph > 0.75;
    var lit = 'M0,' + -mr + ' A' + mr + ',' + mr + ' 0 0 1 0,' + mr + ' A' + f1(rx) + ',' + mr + ' 0 0 ' + (cres ? 0 : 1) + ' 0,' + -mr + ' Z';
    return s + '</g><svg x="88%" y="37%" overflow="visible" style="opacity:var(--moon)"><defs><radialGradient id="mg' + id + '"><stop offset=".4" stop-color="#f3efe0" stop-opacity="' + (0.12 + 0.24 * illum).toFixed(2) + '"/><stop offset="1" stop-color="#f3efe0" stop-opacity="0"/></radialGradient></defs>' +
      '<circle cx="' + f1((ph < 0.5 ? 1 : -1) * (1 - illum) * 7) + '" r="' + f1(12 + 14 * illum) + '" fill="url(#mg' + id + ')"/><path d="' + lit + '" fill="#f3efe0"' + (ph >= 0.5 ? ' transform="scale(-1,1)"' : '') + '/></svg></svg>';
  };

  // ---------------------------------------------------------------- the scene behind the deck (static)
  // G: geometry from the deck's drawing { W, H, roof, deck, sc, lossZ }. Returns SVG drawn before the deck.
  SKS.back = function (G, team, env, o) {
    var sp = S[team.id] || S.NYB, sc = G.sc, W = G.W, roof = G.roof, fb = roof - (STANDH[sp.stand][0] - 3) * sc - (sp.quirk === 'prairie' ? 0 : 0), r = rng(team.id.charCodeAt(0) * 31 + team.id.length), s = '';
    var uid = (o.uid || 'x');
    s += '<defs><radialGradient id="sun' + uid + '"><stop offset=".25" stop-color="var(--sun)" stop-opacity=".9"/><stop offset=".6" stop-color="var(--sun)" stop-opacity=".25"/><stop offset="1" stop-color="var(--sun)" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="dome' + uid + '"><stop offset="0" stop-color="var(--lamp)" stop-opacity=".32"/><stop offset="1" stop-color="var(--lamp)" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="wat' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--water-2)"/><stop offset="1" stop-color="var(--water)"/></linearGradient></defs>';
    // the sun, low over the horizon: rising on the left (east), setting on the right
    if (env.sunUp) {
      var sr = SKS.sunrise(env.day, env.team), ss = SKS.sunset(env.day, env.team), fr = clamp((env.min - sr) / (ss - sr), 0, 1);
      var sx = W * (0.5 - 0.44 * Math.cos(Math.PI * fr)), sy = fb - env.e * (fb - 14) / 30, rr = 13 * sc;
      s += '<circle cx="' + f1(sx) + '" cy="' + f1(sy) + '" r="' + f1(rr * 4) + '" fill="url(#sun' + uid + ')"/><circle cx="' + f1(sx) + '" cy="' + f1(sy) + '" r="' + f1(rr * 0.62) + '" fill="var(--sun)"/>';
    }
    // the glow of the lights over the park at night
    if (env.lit && env.e < 0) s += '<ellipse cx="' + W / 2 + '" cy="' + f1(roof - 20 * sc) + '" rx="' + f1(W * 0.6) + '" ry="' + f1(70 * sc) + '" fill="url(#dome' + uid + ')"/>';
    s += SKS.far(G, sp, env, r, fb, uid);
    s += SKS.stand(G, sp, env, o, team);
    s += SKS.trees(G, sp, env, r);
    return s;
  };

  SKS.far = function (G, sp, env, r, fb, uid) {
    var W = G.W, sc = G.sc, s = '', x, y, d, k;
    function towers(kk, neon) {
      var out = '', xx = 0;
      while (xx < W) {
        var w = (5 + r() * 12) * sc, core = Math.exp(-Math.pow((xx / W - 0.32) / 0.15, 2)) + 0.5 * Math.exp(-Math.pow((xx / W - 0.78) / 0.08, 2));
        var h = Math.min(80, (6 + r() * 14 + core * (18 + r() * 40))) * sc * kk;
        out += R(xx, fb - h, w - 0.8, h, 'var(--far)');
        if (h > 46 * sc && r() < 0.5) out += R(xx + w / 2 - 0.6, fb - h - 8 * sc, 1.2, 8 * sc, 'var(--far)');
        if (neon && env.city && r() < 0.5) out += R(xx, fb - h, w - 0.8, 2, r() < 0.6 ? 'var(--team-1)' : 'var(--lamp)', ' opacity=".9"');
        else if (env.city && h > 18 * sc) for (var q = 0; q < 4; q++) if (r() < (env.late ? 0.2 : 0.65)) out += R(xx + 1 + r() * (w - 4), fb - h + 4 + r() * (h - 8), 1.2, 1.2, 'var(--lamp)', ' opacity=".5"');
        xx += w;
      }
      return out;
    }
    function ridge(lo, hi, stepLo, stepHi, fill, smooth) {
      var xx = -10, out = 'M-10,' + fb, pts = [];
      while (xx < W + 10) { pts.push([xx, fb - (lo + r() * (hi - lo)) * sc]); xx += (stepLo + r() * (stepHi - stepLo)) * sc; }
      pts.push([W + 10, fb - lo * sc]);
      if (smooth) { out += ' L' + f1(pts[0][0]) + ',' + f1(pts[0][1]); for (var i = 1; i < pts.length; i++) { var mx = (pts[i - 1][0] + pts[i][0]) / 2; out += ' Q' + f1(pts[i - 1][0]) + ',' + f1(pts[i - 1][1]) + ' ' + f1(mx) + ',' + f1((pts[i - 1][1] + pts[i][1]) / 2); } out += ' L' + f1(W + 10) + ',' + f1(pts[pts.length - 1][1]); }
      else pts.forEach(function (p) { out += ' L' + f1(p[0]) + ',' + f1(p[1]); });
      return { d: out + ' L' + (W + 10) + ',' + fb + ' Z', pts: pts, fill: fill };
    }
    var h = sp.h;
    if ((sp.x || []).indexOf('volcano') >= 0) s += X.volcano(G, env, r, fb);
    if (h === 'mountains' || h === 'desert') {
      var hi = h === 'mountains' ? 1 : 0.55, back = ridge(20 * hi, 74 * hi, 10, 34, 'var(--far-2)'), front = ridge(10 * hi, 46 * hi, 9, 26, 'var(--far)');
      s += P(back.d, back.fill);
      if (h === 'mountains') back.pts.forEach(function (p) { if (fb - p[1] > 52 * sc) s += P('M' + f1(p[0] - 7 * sc) + ',' + f1(p[1] + 7 * sc) + ' L' + f1(p[0]) + ',' + f1(p[1]) + ' L' + f1(p[0] + 7 * sc) + ',' + f1(p[1] + 7 * sc) + ' l-3,-1.5 l-2.5,2 l-2,-1.6 Z', 'var(--snow)'); });
      s += P(front.d, front.fill);
    } else if (h === 'mesas') {
      [[0.9, 'var(--far-2)'], [0.6, 'var(--far)']].forEach(function (L) {
        x = -20;
        while (x < W) { var mw = (30 + r() * 70) * sc, mh = (14 + r() * 34) * sc * L[0], sl = (6 + r() * 6) * sc; s += P('M' + f1(x) + ',' + fb + ' L' + f1(x + sl) + ',' + f1(fb - mh) + ' L' + f1(x + mw - sl) + ',' + f1(fb - mh) + ' L' + f1(x + mw) + ',' + fb + ' Z', L[1]); x += mw + r() * 30 * sc; }
      });
    } else if (h === 'ridges') { // the Blue Ridge: layer after layer, bluer with distance
      [[46, 'var(--far-2)'], [34, 'var(--far)'], [22, 'var(--mid-2)']].forEach(function (L) { var rr2 = ridge(L[0] * 0.5, L[0], 30, 60, L[1], true); s += P(rr2.d, rr2.fill); });
    } else if (h === 'forest') {
      for (x = 0; x < W; x += 5 * sc) { var th = (10 + r() * 14) * sc; s += P('M' + f1(x - 4 * sc) + ',' + fb + ' L' + f1(x) + ',' + f1(fb - th) + ' L' + f1(x + 4 * sc) + ',' + fb + ' Z', 'var(--far)'); }
    } else if (h === 'hills') {
      var hl = ridge(12, 40, 40, 80, 'var(--far-2)', true); s += P(hl.d, hl.fill);
    } else if (h === 'plains') {
      d = 'M0,' + fb; for (x = 0; x <= W; x += 6) d += ' L' + x + ',' + f1(fb - (5 + Math.sin(x / 23) * 1.5 + (r() < 0.25 ? 3 + r() * 3 : 0)) * sc);
      s += P(d + ' L' + W + ',' + fb + ' Z', 'var(--far)');
    }
    if (h === 'towers') s += towers(sp.k || 1, false);
    if (sp.k2 === 'towers') s += towers(sp.k || 0.6, false);
    if (sp.k2 === 'neon') s += towers(sp.k || 0.9, true);
    s += R(0, fb, W, G.roof - fb, 'var(--far)');
    // the landmark-type elements
    (sp.x || []).forEach(function (el) { if (el !== 'volcano') s += (X[el] || noop)(G, env, r, fb, uid, sp); });
    if (sp.quirk && Q[sp.quirk] && Q[sp.quirk].far) s += Q[sp.quirk].far(G, env, r, fb);
    return s;
  };
  function noop() { return ''; }

  // Elements by name (static parts; moving parts are in LIFE below).
  var X = {
    lake: function (G, env, r, fb, uid) { // open water in front of the city, reflecting the sky, with glints
      var W = G.W, sc = G.sc, y = fb + 2 * sc, s = R(0, y, W, 14 * sc, 'url(#wat' + uid + ')');
      for (var i = 0; i < 24; i++) s += R(r() * W, y + 2 + r() * 10 * sc, 6 + r() * 16, 0.8, env.city ? 'var(--lamp)' : 'var(--water-2)', ' opacity="' + (env.city ? 0.35 : 0.6) + '"');
      return s;
    },
    river: function (G, env, r, fb, uid) { return X.lake(G, env, r, fb, uid); },
    harbor: function (G, env, r, fb, uid) { // water, ships' masts and a container crane
      var W = G.W, sc = G.sc, s = X.lake(G, env, r, fb, uid), x = W * 0.62;
      for (var i = 0; i < 5; i++) { var mx = x + i * 9 * sc + r() * 4; s += R(mx, fb - 22 * sc, 1, 24 * sc, 'var(--far)') + P('M' + f1(mx + 1) + ',' + f1(fb - 20 * sc) + ' l' + f1(7 * sc) + ',' + f1(16 * sc) + ' h' + f1(-7 * sc) + ' Z', 'var(--far)'); if (env.city) s += R(mx - 0.5, fb - 23 * sc, 2, 2, '#ff6b5a'); }
      var cx2 = W * 0.9; s += R(cx2, fb - 40 * sc, 2.5 * sc, 40 * sc, 'var(--far)') + R(cx2 + 12 * sc, fb - 40 * sc, 2.5 * sc, 40 * sc, 'var(--far)') + R(cx2 - 14 * sc, fb - 42 * sc, 40 * sc, 3 * sc, 'var(--far)');
      return s;
    },
    watertowers: noop, // the Corner Lot's quirk draws them
    watertower: function (G, env, r, fb) { var x = G.W * 0.18, sc = G.sc; return '<rect x="' + f1(x - 7 * sc) + '" y="' + f1(fb - 34 * sc) + '" width="' + f1(14 * sc) + '" height="' + f1(9 * sc) + '" rx="' + f1(4 * sc) + '" fill="var(--far)"/>' + P('M' + f1(x - 5 * sc) + ',' + f1(fb - 26 * sc) + ' L' + f1(x - 7 * sc) + ',' + fb + ' M' + f1(x + 5 * sc) + ',' + f1(fb - 26 * sc) + ' L' + f1(x + 7 * sc) + ',' + fb, 'none', ' stroke="var(--far)" stroke-width="1.4"'); },
    pagoda: function (G, env, r, fb) { // a race track's timing tower, stacked roofs, with the checkered flag
      var x = G.W * 0.6, sc = G.sc, s = '';
      for (var i = 0; i < 4; i++) { var yy = fb - (14 + i * 9) * sc, w = (26 - i * 5) * sc; s += R(x - w / 2, yy, w, 9 * sc, 'var(--far)') + R(x - w / 2 - 3 * sc, yy - 1.5 * sc, w + 6 * sc, 2 * sc, 'var(--far)'); }
      s += R(x - 0.5, fb - 62 * sc, 1, 12 * sc, 'var(--far)');
      for (var a = 0; a < 3; a++) for (var b = 0; b < 2; b++) s += R(x + 0.5 + a * 2.4 * sc, fb - 62 * sc + b * 2.4 * sc, 2.4 * sc, 2.4 * sc, (a + b) % 2 ? 'var(--far)' : 'var(--snow)');
      return s + X.watertower(G, env, r, fb);
    },
    rowhouses: function (G, env, r, fb) { // a row of narrow houses with chimneys and stoops
      var W = G.W, sc = G.sc, s = '', x = W * 0.02;
      while (x < W * 0.3) { var w = 9 * sc, h = (16 + r() * 4) * sc; s += R(x, fb - h, w - 0.6, h, 'var(--far)') + R(x + w * 0.6, fb - h - 4 * sc, 2 * sc, 4 * sc, 'var(--far)'); if (env.city && r() < 0.6) s += R(x + 2 * sc, fb - h + 4 * sc, 2 * sc, 2.5 * sc, 'var(--lamp)', ' opacity=".55"'); x += w; }
      return s;
    },
    signs: function (G, env, r, fb) { // Broadway's honky-tonk signs, glowing at night
      var W = G.W, sc = G.sc, s = '', cols = ['#ff5a5a', '#ffd34d', '#5ad1ff', '#ff7ad9', '#7dff8a'];
      for (var i = 0; i < 7; i++) { var x = W * (0.12 + i * 0.045), h = (14 + r() * 12) * sc; s += R(x, fb - h, 3 * sc, h, 'var(--far)'); s += R(x - 1, fb - h, 3 * sc + 2, 8 * sc, env.city ? cols[i % 5] : 'var(--far)', env.city ? ' opacity=".85"' : ''); }
      return s;
    },
    stacks: function (G, env, r, fb) { var s = '', sc = G.sc; for (var i = 0; i < 4; i++) { var x = G.W * (0.64 + i * 0.05), h = (40 + r() * 16) * sc; s += R(x, fb - h, 4 * sc, h, 'var(--far)') + R(x - 1, fb - h, 4 * sc + 2, 2, 'var(--far)'); if (env.city) s += R(x, fb - h + 4, 4 * sc, 1.2, '#ff6b5a', ' opacity=".8"'); } return s + R(G.W * 0.6, fb - 18 * sc, G.W * 0.26, 18 * sc, 'var(--far)'); },
    smokehouse: function (G, env, r, fb) { var x = G.W * 0.7, sc = G.sc; return R(x, fb - 16 * sc, 22 * sc, 16 * sc, 'var(--far)') + P('M' + f1(x - 2 * sc) + ',' + f1(fb - 16 * sc) + ' l' + f1(13 * sc) + ',' + f1(-8 * sc) + ' l' + f1(13 * sc) + ',' + f1(8 * sc) + ' Z', 'var(--far)') + R(x + 16 * sc, fb - 30 * sc, 4 * sc, 14 * sc, 'var(--far)'); },
    oven: function (G, env, r, fb) { var x = G.W * 0.72, sc = G.sc; return R(x, fb - 50 * sc, 7 * sc, 50 * sc, 'var(--far)') + R(x - 1, fb - 50 * sc, 7 * sc + 2, 3, 'var(--far)') + (env.city ? R(x, fb - 47 * sc, 7 * sc, 2, '#ff8a3d', ' opacity=".9"') : ''); },
    silos: function (G, env, r, fb) { // a red barn's roofline, silos with domes
      var s = '', sc = G.sc, x = G.W * 0.64;
      s += P('M' + f1(x) + ',' + fb + ' v' + f1(-14 * sc) + ' l' + f1(8 * sc) + ',' + f1(-8 * sc) + ' h' + f1(14 * sc) + ' l' + f1(8 * sc) + ',' + f1(8 * sc) + ' v' + f1(14 * sc) + ' Z', 'var(--far)');
      for (var i = 0; i < 3; i++) { var sx = x + (34 + i * 10) * sc, h = (30 + i * 4) * sc; s += R(sx, fb - h, 8 * sc, h, 'var(--far)') + '<circle cx="' + f1(sx + 4 * sc) + '" cy="' + f1(fb - h) + '" r="' + f1(4 * sc) + '" fill="var(--far)"/>'; }
      return s;
    },
    bridge: function (G, env, r, fb) { // a suspension bridge: two towers, the main cable's curve, the deck
      var W = G.W, sc = G.sc, a = W * 0.58, b = W * 0.86, th = 58 * sc, s = '';
      s += R(W * 0.5, fb - 12 * sc, W * 0.46, 2.5 * sc, 'var(--far)');
      [a, b].forEach(function (x) { s += R(x - 2 * sc, fb - th, 4 * sc, th, 'var(--far)') + R(x - 3 * sc, fb - th * 0.7, 6 * sc, 1.6 * sc, 'var(--far)') + R(x - 3 * sc, fb - th * 0.4, 6 * sc, 1.6 * sc, 'var(--far)'); });
      var c = 'M' + f1(W * 0.5) + ',' + f1(fb - 12 * sc) + ' Q' + f1((W * 0.5 + a) / 2) + ',' + f1(fb - th * 0.6) + ' ' + f1(a) + ',' + f1(fb - th) + ' Q' + f1((a + b) / 2) + ',' + f1(fb - 12 * sc) + ' ' + f1(b) + ',' + f1(fb - th) + ' Q' + f1((b + W) / 2) + ',' + f1(fb - th * 0.6) + ' ' + f1(W * 0.98) + ',' + f1(fb - 12 * sc);
      s += P(c, 'none', ' stroke="var(--far)" stroke-width="1.4"');
      if (env.city) for (var i = 0; i < 14; i++) s += R(W * 0.5 + i * W * 0.034, fb - 13 * sc, 1.4, 1.4, 'var(--lamp)', ' opacity=".7"');
      return s;
    },
    truss: function (G, env, r, fb) { // a steel truss bridge over the river
      var W = G.W, sc = G.sc, x0 = W * 0.05, x1 = W * 0.4, y = fb - 6 * sc, h = 14 * sc, s = R(x0, y, x1 - x0, 2 * sc, 'var(--far)'), d = '';
      for (var x = x0; x < x1; x += 10 * sc) d += ' M' + f1(x) + ',' + f1(y) + ' L' + f1(x + 5 * sc) + ',' + f1(y - h) + ' L' + f1(x + 10 * sc) + ',' + f1(y);
      return s + P(d + ' M' + f1(x0 + 5 * sc) + ',' + f1(y - h) + ' H' + f1(x1 - 5 * sc), 'none', ' stroke="var(--far)" stroke-width="1.3"');
    },
    archbridge: function (G, env, r, fb) { // a low bridge of arches over the river, where the bats live
      var W = G.W, sc = G.sc, x0 = W * 0.54, x1 = W * 0.84, y = fb - 10 * sc, s = R(x0, y, x1 - x0, 3 * sc, 'var(--far)'), aw = 14 * sc;
      for (var x = x0; x < x1; x += aw) s += P('M' + f1(x) + ',' + f1(y + 3 * sc) + ' v' + f1(7 * sc) + ' h' + f1(2 * sc) + ' a' + f1(aw / 2 - 2 * sc) + ',' + f1(5 * sc) + ' 0 0 1 ' + f1(aw - 4 * sc) + ',0 h' + f1(2 * sc) + ' v' + f1(-7 * sc) + ' Z', 'var(--far)');
      return s + X.lake(G, env, r, fb, 'x').replace(/url\(#watx\)/, 'var(--water)');
    },
    freeway: function (G, env, r, fb) { // an interchange's ramps on pillars
      var W = G.W, sc = G.sc, s = '', y = fb - 14 * sc;
      s += R(W * 0.45, y, W * 0.55, 2.5 * sc, 'var(--far)');
      s += P('M' + f1(W * 0.55) + ',' + f1(fb) + ' Q' + f1(W * 0.7) + ',' + f1(fb - 34 * sc) + ' ' + f1(W * 0.9) + ',' + f1(fb - 22 * sc), 'none', ' stroke="var(--far)" stroke-width="' + f1(2.5 * sc) + '"');
      for (var x = W * 0.47; x < W; x += 22 * sc) s += R(x, y, 2 * sc, fb - y, 'var(--far)');
      return s;
    },
    cabs: noop,
    stringlights: function (G, env, r, fb) { // food-truck string lights swagging between poles
      if (!env.city) return '';
      var W = G.W, sc = G.sc, s = '', cols = ['#ffd34d', '#ff7a5a', '#7dd3ff', '#9dff7a'];
      for (var p = 0; p < 4; p++) { var x0 = W * (0.1 + p * 0.07), x1 = x0 + W * 0.07, y0 = fb - 18 * sc; for (var i = 0; i <= 8; i++) { var t = i / 8, x = x0 + (x1 - x0) * t, y = y0 + Math.sin(Math.PI * t) * 6 * sc; s += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="1.2" fill="' + cols[(i + p) % 4] + '"/>'; } }
      return s;
    },
    volcano: function (G, env, r, fb) { // a lone snow-capped volcano far beyond the city
      var W = G.W, sc = G.sc, x = W * 0.7, h = 70 * sc, w = 90 * sc;
      return P('M' + f1(x - w) + ',' + fb + ' Q' + f1(x - w * 0.35) + ',' + f1(fb - h * 0.6) + ' ' + f1(x - 7 * sc) + ',' + f1(fb - h) + ' h' + f1(14 * sc) + ' Q' + f1(x + w * 0.35) + ',' + f1(fb - h * 0.6) + ' ' + f1(x + w) + ',' + fb + ' Z', 'var(--far-2)') +
        P('M' + f1(x - 20 * sc) + ',' + f1(fb - h * 0.74) + ' L' + f1(x - 7 * sc) + ',' + f1(fb - h) + ' h' + f1(14 * sc) + ' L' + f1(x + 20 * sc) + ',' + f1(fb - h * 0.74) + ' l-6,3 l-5,-3 l-5,4 l-5,-4 l-5,3 l-5,-3 Z', 'var(--snow)');
    },
    coaster: function (G, env, r, fb) { // a roller coaster's lift hill, drop and loop, bulbs lit at night
      var W = G.W, sc = G.sc, x0 = W * 0.6, d = COASTER(W, sc, fb), s = P(d, 'none', ' stroke="var(--far)" stroke-width="1.6"');
      for (var x = x0; x < x0 + W * 0.3; x += 8 * sc) s += R(x, fb - 30 * sc, 1, 30 * sc, 'var(--far)', ' opacity=".8"');
      if (env.city) s += P(d, 'none', ' stroke="var(--lamp)" stroke-width="1.4" stroke-dasharray="0.5 5" stroke-linecap="round" opacity=".75"');
      return s;
    },
    storm: function (G, env, r, fb) { // a supercell's anvil far over the plains
      var W = G.W, sc = G.sc, x = W * 0.78, b = fb - 30 * sc;
      return P('M' + f1(x - 40 * sc) + ',' + f1(b) + ' Q' + f1(x - 34 * sc) + ',' + f1(b - 50 * sc) + ' ' + f1(x - 10 * sc) + ',' + f1(b - 72 * sc) + ' Q' + f1(x - 60 * sc) + ',' + f1(b - 80 * sc) + ' ' + f1(x - 70 * sc) + ',' + f1(b - 86 * sc) + ' H' + f1(x + 80 * sc) + ' Q' + f1(x + 50 * sc) + ',' + f1(b - 78 * sc) + ' ' + f1(x + 20 * sc) + ',' + f1(b - 70 * sc) + ' Q' + f1(x + 42 * sc) + ',' + f1(b - 40 * sc) + ' ' + f1(x + 40 * sc) + ',' + f1(b) + ' Z', 'var(--far-2)', ' opacity=".9"') +
        R(x - 40 * sc, b, 80 * sc, fb - b, 'var(--far-2)', ' opacity=".35"');
    },
    turbines: noop, pheasants: noop, gulls: noop, herons: noop, fog: noop, mist: noop, bats: noop, balloons: noop, fireflies: noop, petals: noop, shimmer: noop
  };
  function COASTER(W, sc, fb) {
    var x0 = W * 0.6;
    return 'M' + f1(x0) + ',' + f1(fb - 4 * sc) + ' L' + f1(x0 + 28 * sc) + ',' + f1(fb - 62 * sc) + ' Q' + f1(x0 + 34 * sc) + ',' + f1(fb - 66 * sc) + ' ' + f1(x0 + 40 * sc) + ',' + f1(fb - 56 * sc) +
      ' L' + f1(x0 + 60 * sc) + ',' + f1(fb - 8 * sc) + ' Q' + f1(x0 + 70 * sc) + ',' + f1(fb - 2 * sc) + ' ' + f1(x0 + 84 * sc) + ',' + f1(fb - 16 * sc) + ' A' + f1(14 * sc) + ',' + f1(14 * sc) + ' 0 1 1 ' + f1(x0 + 88 * sc) + ',' + f1(fb - 14 * sc) +
      ' Q' + f1(x0 + 100 * sc) + ',' + f1(fb - 2 * sc) + ' ' + f1(x0 + 116 * sc) + ',' + f1(fb - 24 * sc) + ' L' + f1(x0 + W * 0.3) + ',' + f1(fb - 10 * sc);
  }
  SKS.coasterPath = COASTER;

  // ---------------------------------------------------------------- the far grandstand, by style
  // The grandstand's height at its middle and its ends (px at scale 1). The city's horizon starts at the middle's roof.
  var STANDH = { classic: [22, 30], modern: [20, 34], open: [12, 18], roof: [20, 30], bleachers: [10, 14] };
  SKS.stand = function (G, sp, env, o, team) {
    var W = G.W, sc = G.sc, base = G.roof, st = sp.stand, s = '', N = 64, i, x, d, q = sp.quirk;
    var lo = STANDH[st][0], hi = STANDH[st][1];
    function topAt(x) { if (q === 'ravine') return base - (lo + (hi - lo) * Math.abs(x / W - 0.5) * 2) * sc; var u = Math.abs(x / W - 0.5) * 2; return base - (lo + (hi - lo) * u * u) * sc; }
    if (st === 'bleachers') { d = 'M0,' + base; for (x = 0; x <= W; x += 8 * sc) { d += ' L' + f1(x) + ',' + f1(topAt(x)) + ' L' + f1(x + 8 * sc) + ',' + f1(topAt(x)); } }
    else { d = 'M0,' + base; for (i = 0; i <= N; i++) { x = W * i / N; d += ' L' + f1(x) + ',' + f1(topAt(x)); } }
    s += P(d + ' L' + W + ',' + base + ' Z', 'var(--mid)');
    s += P(d + ' L' + W + ',' + base + ' Z', 'var(--team-1)', ' opacity="' + (env.lit ? 0.22 : 0.14) + '"'); // the seats, in the team's color
    if (st === 'classic') { // an arcade of arches along the top, glowing from the concourse at night
      for (x = 6; x < W - 6; x += 11 * sc) { var ty = topAt(x) + 4 * sc; s += P('M' + f1(x) + ',' + f1(ty + 9 * sc) + ' v' + f1(-6 * sc) + ' a' + f1(3 * sc) + ',' + f1(3 * sc) + ' 0 0 1 ' + f1(6 * sc) + ',0 v' + f1(6 * sc) + ' Z', env.lit ? 'var(--lamp)' : 'var(--mid-2)', env.lit ? ' opacity=".42"' : ''); }
      d = ''; for (i = 0; i <= N; i++) { x = W * i / N; d += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - 1.5 * sc); } s += P(d, 'none', ' stroke="var(--mid)" stroke-width="' + f1(3 * sc) + '"');
    } else if (st === 'modern' || st === 'roof') { // a roof canopy floating on struts
      var d2 = '', d3 = ''; for (i = 0; i <= N; i++) { x = W * i / N; var swell = st === 'modern' ? 1 + 0.6 * Math.sin(Math.PI * i / N) : 1; d2 += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - 8 * sc * swell); d3 = ' L' + f1(x) + ',' + f1(topAt(x) - 5.5 * sc) + d3; }
      s += P(d2 + d3 + ' Z', 'var(--mid)');
      for (x = 4; x < W; x += 24 * sc) s += R(x, topAt(x) - 6, 1.2, 7, 'var(--mid)');
      if (env.lit) { d = ''; for (i = 0; i <= N; i++) { x = W * i / N; d += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - 5 * sc); } s += P(d, 'none', ' stroke="var(--lamp)" stroke-width="1" opacity=".55"'); }
      if (st === 'roof') { // the retractable roof's arch, panels open
        var ax0 = W * 0.08, ax1 = W * 0.92, ay = base - (hi + 34) * sc, ad = 'M' + f1(ax0) + ',' + f1(topAt(ax0) - 8 * sc) + ' Q' + f1(W / 2) + ',' + f1(ay - 30 * sc) + ' ' + f1(ax1) + ',' + f1(topAt(ax1) - 8 * sc);
        s += P(ad, 'none', ' stroke="var(--mid)" stroke-width="' + f1(4 * sc) + '"');
        for (var k = 1; k < 8; k++) { var t = k / 8, bx = (1 - t) * (1 - t) * ax0 + 2 * (1 - t) * t * W / 2 + t * t * ax1, by = (1 - t) * (1 - t) * (topAt(ax0) - 8 * sc) + 2 * (1 - t) * t * (ay - 30 * sc) + t * t * (topAt(ax1) - 8 * sc); s += R(bx - 0.6, by, 1.2, topAt(bx) - by - 6 * sc, 'var(--mid)', ' opacity=".7"'); }
      }
    }
    if (env.lit) for (var row = 0; row < 2; row++) for (x = 2 + row * 3; x < W; x += 6) s += R(x, topAt(x) + (st === 'classic' ? 15 + row * 5 : 5 + row * 6) * sc, 1.6, 1, 'var(--lamp)', ' opacity="' + (0.3 - row * 0.1) + '"');
    // dressing for Opening Day and the Fourth of July: bunting along the grandstand's front
    if (o.bunting) for (x = 6; x < W - 10; x += 16 * sc) { var by2 = topAt(x) + 2 * sc; s += P('M' + f1(x) + ',' + f1(by2) + ' a' + f1(8 * sc) + ',' + f1(5 * sc) + ' 0 0 0 ' + f1(16 * sc) + ',0 Z', 'var(--team-1)') + P('M' + f1(x + 3 * sc) + ',' + f1(by2) + ' a' + f1(5 * sc) + ',' + f1(3 * sc) + ' 0 0 0 ' + f1(10 * sc) + ',0 Z', 'var(--team-2)'); }
    if (q && Q[q] && Q[q].mid) s += Q[q].mid(G, env, topAt, o);
    // the division's standings flags on the roof: one pole a team, the leader's tallest
    if (o.flags) {
      var fx0 = W * 0.06, step = 11 * sc;
      o.flags.forEach(function (f, k2) {
        var fx = fx0 + k2 * step, ft = topAt(fx) - 8 * sc, ph = (25 - k2 * 3.2) * sc, py = ft - ph;
        s += R(fx - 0.5, py, 1, ph, 'var(--mid)');
        s += '<path d="M' + f1(fx + 0.5) + ',' + f1(py) + ' l' + f1(9 * sc) + ',' + f1(2.6 * sc) + ' l' + f1(-9 * sc) + ',' + f1(2.6 * sc) + ' Z" fill="' + f[0] + '"><animateTransform attributeName="transform" type="skewY" values="0;-4;0;3;0" dur="' + (3 + k2 * 0.4) + 's" repeatCount="indefinite"/></path>';
        s += R(fx + 0.5, py + 4.2 * sc, 3 * sc, 1 * sc, f[1]);
      });
    }
    G.topAt = topAt;
    return s;
  };

  // ---------------------------------------------------------------- trees at the grandstand's ends
  SKS.trees = function (G, sp, env, r) {
    var W = G.W, sc = G.sc, base = G.roof, s = '', t = sp.trees, spots = [];
    if (!t) return '';
    for (var i = 0; i < 7; i++) spots.push(r() < 0.5 ? r() * W * 0.18 : W - r() * W * 0.18);
    var spring = env.month === 3 || (env.month === 4 && env.date < 20), summer = env.month >= 5 && env.month <= 7;
    spots.forEach(function (x, k) {
      var h = (22 + r() * 18) * sc;
      if (t === 'palms') {
        var lean = (r() - 0.5) * 10 * sc, tx = x + lean, ty = base - h * 1.4;
        s += P('M' + f1(x) + ',' + base + ' Q' + f1(x + lean * 0.3) + ',' + f1(base - h * 0.7) + ' ' + f1(tx) + ',' + f1(ty), 'none', ' stroke="var(--mid)" stroke-width="' + f1(1.8 * sc) + '"');
        for (var a = 0; a < 7; a++) { var ang = -Math.PI * (0.1 + a * 0.13), len = 11 * sc; s += P('M' + f1(tx) + ',' + f1(ty) + ' q' + f1(Math.cos(ang) * len * 0.6) + ',' + f1(Math.sin(ang) * len * 0.6 - 3) + ' ' + f1(Math.cos(ang) * len) + ',' + f1(Math.sin(ang) * len * 0.5 + 4), 'none', ' stroke="var(--mid)" stroke-width="' + f1(1.6 * sc) + '" stroke-linecap="round"'); }
      } else if (t === 'pines') {
        for (var l = 0; l < 4; l++) { var w = (9 - l * 1.8) * sc, yy = base - l * h * 0.24; s += P('M' + f1(x - w) + ',' + f1(yy) + ' L' + f1(x) + ',' + f1(yy - h * 0.42) + ' L' + f1(x + w) + ',' + f1(yy) + ' Z', 'var(--mid)'); }
      } else if (t === 'saguaro') {
        var cw = 3.4 * sc; s += R(x - cw / 2, base - h * 1.2, cw, h * 1.2, 'var(--mid)', ' rx="' + f1(cw / 2) + '"');
        s += P('M' + f1(x - cw / 2) + ',' + f1(base - h * 0.5) + ' h' + f1(-5 * sc) + ' v' + f1(-h * 0.35), 'none', ' stroke="var(--mid)" stroke-width="' + f1(cw * 0.85) + '" stroke-linecap="round" stroke-linejoin="round"');
        s += P('M' + f1(x + cw / 2) + ',' + f1(base - h * 0.7) + ' h' + f1(5 * sc) + ' v' + f1(-h * 0.3), 'none', ' stroke="var(--mid)" stroke-width="' + f1(cw * 0.85) + '" stroke-linecap="round" stroke-linejoin="round"');
      } else { // leafy and orchard: round crowns; an orchard blossoms in spring and bears fruit in summer
        var cr = (7 + r() * 5) * sc; s += R(x - 0.8, base - h * 0.55, 1.6, h * 0.55, 'var(--mid)');
        s += '<circle cx="' + f1(x) + '" cy="' + f1(base - h * 0.55 - cr * 0.6) + '" r="' + f1(cr) + '" fill="var(--mid)"/><circle cx="' + f1(x - cr * 0.6) + '" cy="' + f1(base - h * 0.5) + '" r="' + f1(cr * 0.7) + '" fill="var(--mid)"/><circle cx="' + f1(x + cr * 0.6) + '" cy="' + f1(base - h * 0.5) + '" r="' + f1(cr * 0.7) + '" fill="var(--mid)"/>';
        if (t === 'orchard' && ((sp.bloom && spring) || (!sp.bloom && summer) || (sp.bloom && summer))) for (var b = 0; b < 9; b++) s += '<circle cx="' + f1(x + (r() - 0.5) * cr * 2) + '" cy="' + f1(base - h * 0.55 - cr * 0.6 + (r() - 0.5) * cr * 1.4) + '" r="' + f1(spring && sp.bloom ? 1.3 : 1.1) + '" fill="' + (spring && sp.bloom ? '#ffc4d6' : sp.fruit) + '" opacity="' + (env.e > -4 ? 0.9 : 0.35) + '"/>';
      }
    });
    return s;
  };

  // ---------------------------------------------------------------- the odd five parks' quirks
  var Q = {
    cornerlot: { mid: function (G, env, topAt) { // the city block over the tall right-field wall, rooftop water towers
      var W = G.W, sc = G.sc, base = G.roof, s = '', bx = W * 0.8, rb = rng(5);
      while (bx < W) {
        var bw = (12 + rb() * 14) * sc, bh = (44 + rb() * 20) * sc, by = base - bh;
        s += R(bx, by, bw - 1, bh, 'var(--mid)');
        if (env.city) for (var wy = by + 4; wy < topAt(bx) - 2; wy += 5 * sc) for (var wx = bx + 2; wx < bx + bw - 3; wx += 4 * sc) if (rb() < (env.late ? 0.15 : 0.4)) s += R(wx, wy, 1.5, 1.6, 'var(--lamp)', ' opacity=".5"');
        if (rb() < 0.7) { var tx = bx + bw * 0.5, ty = by - 12 * sc;
          s += P('M' + f1(tx - 3.5 * sc) + ',' + f1(by) + ' L' + f1(tx - 3 * sc) + ',' + f1(ty + 7 * sc) + ' M' + f1(tx + 3.5 * sc) + ',' + f1(by) + ' L' + f1(tx + 3 * sc) + ',' + f1(ty + 7 * sc), 'none', ' stroke="var(--mid)" stroke-width="1.2"');
          s += R(tx - 4.5 * sc, ty, 9 * sc, 7.5 * sc, 'var(--mid)') + P('M' + f1(tx - 5 * sc) + ',' + f1(ty) + ' L' + f1(tx) + ',' + f1(ty - 4.5 * sc) + ' L' + f1(tx + 5 * sc) + ',' + f1(ty) + ' Z', 'var(--mid)'); }
        bx += bw;
      }
      return s;
    } },
    elevated: { mid: function (G, env) { // the El's girder track across right-center, on steel legs
      var W = G.W, sc = G.sc, y = G.roof - 50 * sc, s = R(W * 0.45, y, W * 0.55, 4 * sc, 'var(--mid)');
      for (var x = W * 0.47; x < W; x += 16 * sc) s += R(x, y, 2 * sc, G.roof - y, 'var(--mid)') + P('M' + f1(x) + ',' + f1(y + 4 * sc) + ' l' + f1(8 * sc) + ',' + f1(10 * sc) + ' l' + f1(8 * sc) + ',' + f1(-10 * sc), 'none', ' stroke="var(--mid)" stroke-width="1"');
      G.elY = y; return s;
    } },
    incline: { far: function (G, env, r, fb) { // a steep hillside with the incline railway's two tracks
      var W = G.W, sc = G.sc, x0 = W * 0.62, s = P('M' + f1(x0) + ',' + fb + ' L' + f1(W * 0.86) + ',' + f1(fb - 70 * sc) + ' L' + f1(W) + ',' + f1(fb - 74 * sc) + ' L' + f1(W) + ',' + fb + ' Z', 'var(--far-2)');
      s += P('M' + f1(x0 + 10 * sc) + ',' + f1(fb - 2 * sc) + ' L' + f1(W * 0.86 + 4 * sc) + ',' + f1(fb - 68 * sc) + ' M' + f1(x0 + 16 * sc) + ',' + f1(fb - 2 * sc) + ' L' + f1(W * 0.86 + 10 * sc) + ',' + f1(fb - 68 * sc), 'none', ' stroke="var(--far)" stroke-width="1"');
      G.incline = [x0 + 13 * sc, fb - 4 * sc, W * 0.86 + 7 * sc, fb - 66 * sc]; return s;
    } },
    ravine: { mid: function (G, env, topAt) { // the triangle park's walls run straight to a deep point; the ravine's trees close in
      var W = G.W, sc = G.sc, s = '', r = rng(9);
      for (var i = 0; i < 26; i++) { var x = r() < 0.5 ? r() * W * 0.22 : W - r() * W * 0.22, h = (16 + r() * 20) * sc, w = 7 * sc; s += P('M' + f1(x - w) + ',' + G.roof + ' L' + f1(x) + ',' + f1(G.roof - h) + ' L' + f1(x + w) + ',' + G.roof + ' Z', 'var(--mid-2)'); }
      return s;
    } },
    prairie: { far: function (G, env, r, fb) { // the biggest outfield, the flattest land: a grain elevator stands alone
      var W = G.W, sc = G.sc, x = W * 0.74;
      return R(x, fb - 54 * sc, 14 * sc, 54 * sc, 'var(--far)') + R(x + 14 * sc, fb - 30 * sc, 18 * sc, 30 * sc, 'var(--far)') + R(x + 3 * sc, fb - 62 * sc, 8 * sc, 8 * sc, 'var(--far)') + P('M' + f1(x + 14 * sc) + ',' + f1(fb - 48 * sc) + ' l' + f1(26 * sc) + ',' + f1(18 * sc), 'none', ' stroke="var(--far)" stroke-width="1.2"');
    } }
  };

  // ---------------------------------------------------------------- the life: what moves, by place and hour
  // Two layers: back (behind the skyline: in the sky only) and front (over everything, kept small). SMIL animations
  // (they run from file://, with nothing to load). With reduced motion the layers are drawn still or left out.
  SKS.life = function (G, team, env, opts) {
    var sp = S[team.id] || S.NYB, W = G.W, sc = G.sc, fb = G.roof - 16 * sc, r = rng(env.day * 13 + 7), back = '', front = '', calm = opts && opts.calm;
    function anim(attr, from, to, dur, begin, extra) { return calm ? '' : '<animateTransform attributeName="transform" type="' + attr + '" from="' + from + '" to="' + to + '" dur="' + dur + 's" begin="' + (begin || 0) + 's" repeatCount="indefinite"' + (extra || '') + '/>'; }
    function bird(x, y, s2, color, dur, begin, dx) {
      var flap = calm ? '' : '<animateTransform attributeName="transform" type="scale" values="1 1;1 .35;1 1" dur="' + (0.5 + r() * 0.4).toFixed(2) + 's" repeatCount="indefinite"/>';
      return '<g transform="translate(' + f1(x + (calm ? dx * r() : 0)) + ' ' + f1(y) + ')">' + anim('translate', x + ' ' + y, (x + dx) + ' ' + (y - 10 * r()), dur, begin) + '<g>' + flap + '<path d="M' + -3 * s2 + ',0 q' + 1.5 * s2 + ',-' + 2 * s2 + ' ' + 3 * s2 + ',0 q' + 1.5 * s2 + ',-' + 2 * s2 + ' ' + 3 * s2 + ',0" fill="none" stroke="' + color + '" stroke-width="' + (1 * s2).toFixed(2) + '" stroke-linecap="round"/></g></g>';
    }
    var x = sp.x || [], has = function (k) { return x.indexOf(k) >= 0; };
    // day: birds (gulls by the water, herons in Orlando, pheasants over the prairie); more in the morning
    if (env.e > 3) {
      var n = env.morning ? 6 : 3, col = has('gulls') ? '#f4f2ea' : 'var(--bird)';
      for (var i = 0; i < n; i++) back += bird(-20 - r() * W * 0.5, 20 + r() * (fb - 70), (has('herons') || has('pheasants') ? 1.5 : 1) * sc, col, 50 + r() * 40, -r() * 50, W * 1.4);
    }
    // dusk: bats come out (Austin's bridge sends up a whole river of them)
    if (env.e < 2 && env.e > -14 && !env.morning) {
      if (has('bats')) {
        var bx = W * 0.69, by = fb - 10 * sc, path = 'M' + bx + ',' + by + ' C' + (bx - 30) + ',' + (by - 50) + ' ' + (bx + 60) + ',' + (by - 90) + ' ' + (W * 0.25) + ',' + (by - 140 * sc);
        for (i = 0; i < 70; i++) front += '<g opacity=".85"><path d="M-2,0 l1,-1 l1,1 l1,-1 l1,1" fill="none" stroke="var(--night)" stroke-width="1.1">' + (calm ? '' : '<animateTransform attributeName="transform" type="scale" values="1 1;1 -.6;1 1" dur=".22s" repeatCount="indefinite"/>') + '</path>' +
          (calm ? '' : '<animateMotion path="' + path + '" dur="' + (6 + r() * 3).toFixed(1) + 's" begin="' + (-r() * 9).toFixed(1) + 's" repeatCount="indefinite"/>') + '</g>';
      } else for (i = 0; i < 5; i++) front += bird(r() * W, fb - 60 * sc - r() * 40, 0.8, 'var(--night)', 7 + r() * 5, -r() * 6, (r() - 0.5) * 120);
    }
    // summer nights: fireflies over the grandstand's ends
    if (has('fireflies') && env.e < -3 && env.month >= 5 && env.month <= 7) for (i = 0; i < 26; i++) {
      var fx = r() < 0.5 ? r() * W * 0.3 : W - r() * W * 0.3, fy = G.roof - 6 - r() * 30 * sc;
      front += '<circle cx="' + f1(fx) + '" cy="' + f1(fy) + '" r="1.3" fill="#e8ff8a"' + (calm ? ' opacity=".7"/>' : ' opacity="0"><animate attributeName="opacity" values="0;0;1;0" dur="' + (2 + r() * 3).toFixed(1) + 's" begin="' + (-r() * 4).toFixed(1) + 's" repeatCount="indefinite"/></circle>');
    }
    // nights: a plane's lights cross high; late at night a shooting star now and then
    if (env.e < -6) back += '<g transform="translate(' + f1(W * 0.3) + ' 30)">' + anim('translate', (-40) + ' ' + (24 + r() * 30), (W + 40) + ' ' + (14 + r() * 30), 70, -r() * 70) + '<circle r="1.1" fill="#fff"/><circle cx="-4" r="1" fill="#ff4d4d">' + (calm ? '' : '<animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/>') + '</circle></g>';
    if (env.e < -14 && !calm) back += '<line x1="0" y1="0" x2="34" y2="-12" stroke="#fff" stroke-width="1.2" stroke-linecap="round" opacity="0"><animate attributeName="opacity" values="0;0;0;0;0;0;0;0;1;0" dur="11s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="' + (W * 0.7) + ' 20;' + (W * 0.7) + ' 20;' + (W * 0.55) + ' 40" keyTimes="0;.8;1" dur="11s" repeatCount="indefinite"/></line>';
    // the morning: hot-air balloons rise over the mesas
    if (has('balloons') && env.morning && env.e > -2 && env.e < 30) {
      var bc = ['#ff5a5a', '#ffd34d', '#4dc3ff', 'var(--team-1)', 'var(--team-2)', '#ff8ad8'];
      for (i = 0; i < 7; i++) { var x0 = W * (0.1 + r() * 0.8), y0 = fb - 10 - r() * 60, rr = (4 + r() * 4) * sc;
        back += '<g transform="translate(' + f1(x0) + ' ' + f1(y0) + ')">' + anim('translate', x0 + ' ' + y0, (x0 + 30) + ' ' + (y0 - 60), 90 + r() * 40, -r() * 60) + '<path d="M0,' + f1(rr * 1.8) + ' C' + f1(-rr * 1.4) + ',' + f1(rr * 0.6) + ' ' + f1(-rr) + ',' + f1(-rr) + ' 0,' + f1(-rr) + ' C' + f1(rr) + ',' + f1(-rr) + ' ' + f1(rr * 1.4) + ',' + f1(rr * 0.6) + ' 0,' + f1(rr * 1.8) + ' Z" fill="' + bc[i % 6] + '"/><rect x="-1.2" y="' + f1(rr * 1.9) + '" width="2.4" height="2" fill="var(--far)"/></g>'; }
    }
    // fog rolls in off the bay in the evening and morning; mist in Seattle's mornings
    if ((has('fog') && (env.min > 17 * 60 || env.min < 10 * 60)) || (has('mist') && env.morning)) {
      back += '<defs><filter id="fg' + (opts.uid || 'x') + '" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="9"/></filter></defs><g filter="url(#fg' + (opts.uid || 'x') + ')" opacity="' + (env.e < -6 ? 0.35 : 0.6) + '">';
      for (i = 0; i < 4; i++) back += '<ellipse cx="' + f1(W * (i * 0.33)) + '" cy="' + f1(fb - 18 * sc) + '" rx="' + f1(W * 0.25) + '" ry="' + f1(16 * sc) + '" fill="' + (env.e < -6 ? '#9aa3c0' : '#f3efe9') + '">' + (calm ? '' : '<animateTransform attributeName="transform" type="translate" values="0 0;' + f1(W * 0.12) + ' 0;0 0" dur="' + (30 + i * 6) + 's" repeatCount="indefinite"/>') + '</ellipse>';
      back += '</g>';
    }
    // a hot afternoon: the air over the desert shimmers
    if (has('shimmer') && env.e > 25) back += '<rect x="0" y="' + f1(fb - 24 * sc) + '" width="' + W + '" height="' + f1(24 * sc) + '" fill="#fff6dc" opacity=".12">' + (calm ? '' : '<animate attributeName="opacity" values=".06;.16;.06" dur="3s" repeatCount="indefinite"/>') + '</rect>';
    // the storm far over the plains flashes at night
    if (has('storm') && env.e < 0) back += '<path d="M' + f1(W * 0.78) + ',' + f1(fb - 34 * sc) + ' l-6,14 l5,0 l-7,16" fill="none" stroke="#f4f0ff" stroke-width="1.4" opacity="0">' + (calm ? '' : '<animate attributeName="opacity" values="0;0;0;0;0;1;0;.8;0;0" dur="6.5s" repeatCount="indefinite"/>') + '</path>';
    // wind turbines on the plains turn all day and night
    if (has('turbines')) for (i = 0; i < 4; i++) { var tx = W * (0.08 + i * 0.09), ty = fb - 34 * sc;
      back += '<rect x="' + f1(tx - 0.6) + '" y="' + f1(ty) + '" width="1.2" height="' + f1(34 * sc) + '" fill="var(--far)"/><g transform="translate(' + f1(tx) + ' ' + f1(ty) + ')"><g>' + (calm ? '' : '<animateTransform attributeName="transform" type="rotate" from="' + i * 40 + '" to="' + (i * 40 + 360) + '" dur="' + (5 + i) + 's" repeatCount="indefinite"/>') +
        [0, 120, 240].map(function (a) { return '<rect x="-0.6" y="' + f1(-12 * sc) + '" width="1.2" height="' + f1(12 * sc) + '" fill="var(--far)" transform="rotate(' + a + ')"/>'; }).join('') + '</g></g>'; }
    // smoke drifts from the stacks, the smokehouse and the oven
    if (has('stacks') || has('smokehouse') || has('oven')) {
      var sx = has('stacks') ? [0.65, 0.7, 0.75, 0.8] : has('oven') ? [0.725] : [0.72], top = has('stacks') ? 52 : has('oven') ? 52 : 32;
      back += '<defs><filter id="sm' + (opts.uid || 'x') + '"><feGaussianBlur stdDeviation="2.5"/></filter></defs><g filter="url(#sm' + (opts.uid || 'x') + ')">';
      sx.forEach(function (f) { for (var j = 0; j < 4; j++) back += '<circle r="' + f1(4 * sc) + '" fill="' + (env.e > -6 ? 'var(--cloud)' : '#5a5f78') + '" opacity="0">' + (calm ? '' : '<animate attributeName="opacity" values="0;.55;0" dur="5s" begin="' + (-j * 1.25) + 's" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="' + f1(W * f + 2) + ' ' + f1(fb - top * sc) + ';' + f1(W * f + 22) + ' ' + f1(fb - (top + 30) * sc) + '" dur="5s" begin="' + (-j * 1.25) + 's" repeatCount="indefinite"/>') + '</circle>'; });
      back += '</g>';
    }
    // the El: a train crosses on the girders, its windows lit at night
    if (sp.quirk === 'elevated' && G.elY) {
      var car = ''; for (i = 0; i < 4; i++) { car += R(i * 15 * sc, -7 * sc, 14 * sc, 7 * sc, 'var(--mid)', ' rx="1"'); if (env.city) for (var w2 = 0; w2 < 4; w2++) car += R(i * 15 * sc + 1.5 + w2 * 3.2 * sc, -5.5 * sc, 2 * sc, 2 * sc, 'var(--lamp)', ' opacity=".75"'); }
      front += '<g transform="translate(' + f1(W * 0.6) + ' ' + f1(G.elY) + ')">' + anim('translate', (W + 10) + ' ' + G.elY, (W * 0.2) + ' ' + G.elY, 14, -r() * 14) + car + '</g>';
    }
    // the incline's car climbs and comes back down
    if (sp.quirk === 'incline' && G.incline && !calm) { var I = G.incline; front += '<rect x="-4" y="-3" width="8" height="5" rx="1" fill="var(--far)"><animateTransform attributeName="transform" type="translate" values="' + I[0] + ' ' + I[1] + ';' + I[2] + ' ' + I[3] + ';' + I[0] + ' ' + I[1] + '" dur="24s" repeatCount="indefinite"/></rect>'; }
    // the coaster's train runs the track
    if (has('coaster') && !calm) front += '<rect x="-5" y="-2.5" width="10" height="4" rx="1.5" fill="var(--team-1)"><animateMotion path="' + COASTER(W, sc, fb) + '" dur="7s" rotate="auto" repeatCount="indefinite"/></rect>';
    // traffic: headlights one way and taillights the other on the freeway; yellow cabs in New York
    if ((has('freeway') || has('cabs')) && env.city && !calm) {
      var ly = has('freeway') ? fb - 15 * sc : fb - 2 * sc;
      back += '<line x1="0" y1="' + f1(ly) + '" x2="' + W + '" y2="' + f1(ly) + '" stroke="' + (has('cabs') ? '#ffd34d' : '#fff4d0') + '" stroke-width="1.4" stroke-dasharray="2 9"><animate attributeName="stroke-dashoffset" from="0" to="-110" dur="4s" repeatCount="indefinite"/></line>';
      back += '<line x1="0" y1="' + f1(ly + 1.6) + '" x2="' + W + '" y2="' + f1(ly + 1.6) + '" stroke="#ff4d4d" stroke-width="1.2" stroke-dasharray="2 11"><animate attributeName="stroke-dashoffset" from="0" to="130" dur="5s" repeatCount="indefinite"/></line>';
    }
    // spring in Grand Rapids: cherry petals drift down
    if (has('petals') && env.e > -2 && (env.month === 3 || (env.month === 4 && env.date < 20)) && !calm) for (i = 0; i < 18; i++) {
      var px = r() * W; front += '<circle r="1.2" fill="#ffc4d6" opacity=".9"><animateTransform attributeName="transform" type="translate" values="' + f1(px) + ' ' + f1(fb - 60) + ';' + f1(px + 40) + ' ' + f1(G.roof) + '" dur="' + (6 + r() * 4).toFixed(1) + 's" begin="' + (-r() * 9).toFixed(1) + 's" repeatCount="indefinite"/></circle>';
    }
    // the Ravine at night: a raccoon's eyes in the trees, blinking
    if (sp.quirk === 'ravine' && env.e < -6) front += '<g transform="translate(' + f1(W * 0.12) + ' ' + f1(G.roof - 14 * sc) + ')"><circle r="1.1" fill="#d8ff7a"/><circle cx="3.2" r="1.1" fill="#d8ff7a"/>' + (calm ? '' : '<animate attributeName="opacity" values="1;1;1;0;1;1;1;1;1;1" dur="4s" repeatCount="indefinite"/>') + '</g>';
    return { back: back, front: front };
  };

  // ---------------------------------------------------------------- fireworks
  // Bursts in the team's colors and the lamps' gold, over the grandstand: after a home win on a Friday night, on the
  // Fourth of July, on Opening Day night and when the season ends in first place.
  SKS.fireworks = function (svg, W, H, n, colors) {
    if (!svg || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var NS = 'http://www.w3.org/2000/svg', r = rng(Math.floor(Math.random() * 1e6));
    for (var b = 0; b < n; b++) (function (b) {
      setTimeout(function () {
        var g = document.createElementNS(NS, 'g'), cx = W * (0.15 + r() * 0.7), cy = 20 + r() * H * 0.35, col = colors[b % colors.length], parts = [];
        svg.appendChild(g);
        for (var i = 0; i < 34; i++) { var c = document.createElementNS(NS, 'circle'), a = Math.PI * 2 * i / 34, v = 34 + r() * 22; c.setAttribute('r', '1.4'); c.setAttribute('fill', col); g.appendChild(c); parts.push([c, Math.cos(a) * v, Math.sin(a) * v]); }
        var t0 = performance.now();
        (function step(now) {
          var t = Math.max(0, (now - t0) / 1000);
          parts.forEach(function (p) { p[0].setAttribute('cx', (cx + p[1] * t).toFixed(1)); p[0].setAttribute('cy', (cy + p[2] * t + 30 * t * t).toFixed(1)); });
          g.setAttribute('opacity', String(Math.max(0, 1 - t / 1.6)));
          if (t < 1.6) requestAnimationFrame(step); else g.remove();
        })(t0);
      }, b * 380);
    })(b);
  };
})();
