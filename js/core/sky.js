// The skyline style's day clock and sky (M3 step 3.1 task 8, Session 47; the design: docs/look/skyline/notes.md decisions
// 1-8, 49-52, rewritten for the game from the proposal's scene.js). Logic file: no DOM, so Node tests it.
//
//   B3.sky.solar(day, geo)            the sun for a season day at a city (B3.teams' t.geo): { noon, rise, set } in local clock
//                                     minutes (daylight time where the city keeps it), from the city's latitude, longitude and
//                                     time zone by the usual declination, hour-angle and equation-of-time formulas
//   B3.sky.elevation(min, day, geo)   the sun's height in degrees at a local minute of a day
//   B3.sky.env(min, day, pitch, geo)  everything the drawing needs about a moment: { min, day, e (the sun's height), morning,
//                                     phase ('night', 'twilight', 'dawn', 'sunrise', 'dusk', 'sunset', 'golden hour',
//                                     'afternoon', 'midday'), game (the stadium's hours: 90 minutes before the first pitch
//                                     `pitch` to 200 after; pitch null on a day with no game), lit (the lights: the game's
//                                     hours with the sun under 25 degrees), city (the city's windows: the sun under 2 degrees),
//                                     late (after 11:30 PM or before 5:30 AM), m, d (the date, month 1-12), wd (0 Monday),
//                                     stars, moon (0-1: how far they have come out), sunUp (the sun drawn: -2 to 32 degrees) }
//   B3.sky.stops(e, morning)          the sky's four colors (top to the horizon) for the sun's height
//   B3.sky.tokens(env)                the sky's CSS tokens: --sky-0 ... --sky-3, --sky-0t and --sky-1t (the top two moved toward
//                                     the night until the sky's text reads 4.5:1 on them: the hero and the header bands sit
//                                     there), --sky-bar (the top bar), and the layers' colors from the sky (--far, --mid, ...)
//   B3.sky.moonPhase(day)             0 (new) .. 0.5 (full) .. 1
//   B3.sky.team(colors)               the team's tokens on the night: --sk-c0, --sk-c1 (the fascia; softened, Session 48), --sk-fill
//                                     (the Sim button, the crane's load, the active lamp: the first color that stands 3:1 on the
//                                     night, else the second, else the first lightened; moved as far as its text needs),
//                                     --sk-fill-ink, --sk-fill-ring (a ring when the fill sinks under 3:1), --sk-accent-ink
//                                     (text in the team's color: 4.5:1 on the night and its raised surface)
//   B3.sky.checks(colors)             every contrast pair the skyline relies on for a team: [{ what, fg, bg, ratio, need }]
//   B3.sky.skyChecks(env)             the sky's text pairs at a moment (the same form)
//   B3.sky.clockLabel(min)            '7:05 PM'
//   B3.sky.NIGHT, NIGHT2, INK, INK2, INK3, SKY_INK, SKY_SOFT   the style's fixed colors
//
// Every value here is Claude's default (the proposal's, Session 42a, unless marked Session 47). Session 47: the sky's top two
// colors move toward the night only as far as the text over them needs (the proposal relied on a text shadow, notes.md "Not
// verified"); the date comes from B3.calendar; the equation of time added (about 7 minutes in late March); daylight time by the U.S. rule (the second Sunday of March to the first of
// November).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const C = () => B3.color;

  const NIGHT = '#0b0d14';     // the ballpark and the page under the deck
  const NIGHT2 = '#131722';    // a raised surface on the night
  const INK = '#eef0f6', INK2 = '#b4bbcd', INK3 = '#80879d';  // text on the night: main, secondary, labels
  const SKY_INK = '#ffffff', SKY_SOFT = '#e3e6ee';            // text in the sky
  const DEEP = '#04060f';      // where the sky's text-safe colors move toward
  const RAD = Math.PI / 180;

  function fail(msg) { throw new Error('B3.sky: ' + msg); }
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const hex = (c) => C().hex(c);
  const mix = (a, b, t) => hex(C().mix(a, b, t));
  const rgba = (c, a) => C().rgba(c, a);

  // ---- The day clock ----
  function dayOfYear(x) { return Math.round((Date.UTC(x.y, x.m - 1, x.d) - Date.UTC(x.y, 0, 0)) / 86400000); }
  // U.S. daylight time: from the second Sunday of March to the first Sunday of November.
  function nthSunday(y, m, n) { const first = new Date(Date.UTC(y, m - 1, 1)).getUTCDay(); return 1 + (7 - first) % 7 + 7 * (n - 1); }
  function daylight(x) {
    const t = Date.UTC(x.y, x.m - 1, x.d);
    return t >= Date.UTC(x.y, 2, nthSunday(x.y, 3, 2)) && t < Date.UTC(x.y, 10, nthSunday(x.y, 11, 1));
  }
  function solar(day, geo) {
    if (!geo) fail('a city needs its geo');
    const x = B3.calendar.date(day), doy = dayOfYear(x);
    const decl = 23.44 * Math.sin(2 * Math.PI * (284 + doy) / 365) * RAD, lat = geo.lat * RAD;
    const meridian = -geo.utc * 15, west = -geo.lon;
    // The equation of time (minutes the sun runs ahead of the clock).
    const B = 2 * Math.PI * (doy - 81) / 365, eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B);
    const noon = 12 * 60 + (west - meridian) * 4 - eot + (geo.dst !== false && daylight(x) ? 60 : 0);
    const cosH = (Math.sin(-0.83 * RAD) - Math.sin(lat) * Math.sin(decl)) / (Math.cos(lat) * Math.cos(decl));
    const h0 = Math.acos(clamp(cosH, -1, 1)) / RAD;
    return { noon: noon, rise: noon - h0 * 4, set: noon + h0 * 4, lat: lat, decl: decl };
  }
  function elevation(min, day, geo) {
    const s = solar(day, geo), ha = (min - s.noon) / 4 * RAD;
    return Math.asin(Math.sin(s.lat) * Math.sin(s.decl) + Math.cos(s.lat) * Math.cos(s.decl) * Math.cos(ha)) / RAD;
  }

  // The sky's colors by the sun's height (top, upper, lower, the horizon); mornings are cooler and pinker.
  const EVE = [[-30, ['#04060f', '#0a1028', '#141a38', '#1e2244']], [-14, ['#060914', '#0d1430', '#1a2246', '#2a2f55']],
    [-6, ['#18214b', '#4b3a6e', '#a85a48', '#d9894e']], [-1, ['#2b3f7c', '#8a5784', '#e27f3f', '#f3b064']],
    [12, ['#3f6fb0', '#8fa6c9', '#e9c08a', '#f6d9a4']], [30, ['#3a78c4', '#6aa3db', '#a9cde9', '#d8e9f2']],
    [60, ['#2f6fc4', '#5d9de0', '#9fcbee', '#cfe6f5']]];
  const MORN = [[-30, EVE[0][1]], [-14, ['#080c22', '#161c44', '#2c2f5c', '#3c3a66']], [-6, ['#1f2d5c', '#4f4f86', '#a7708f', '#d9909a']],
    [-1, ['#3a5b95', '#9b88b5', '#f0a58e', '#f8cf9e']], [12, ['#4a7cc0', '#97b6da', '#f1d0b0', '#f8e2c4']],
    [30, ['#4581c8', '#79addf', '#b6d6ee', '#dcebf4']], [60, EVE[6][1]]];
  function stops(e, morning) {
    const K = morning ? MORN : EVE;
    if (e <= K[0][0]) return K[0][1].slice();
    if (e >= K[K.length - 1][0]) return K[K.length - 1][1].slice();
    let i = 0;
    while (e > K[i + 1][0]) i++;
    const a = K[i], b = K[i + 1], t = (e - a[0]) / (b[0] - a[0]);
    return a[1].map((c, k) => mix(c, b[1][k], t));
  }
  const PHASES = [[-18, 'night'], [-6, 'twilight'], [-1, 'dusk'], [3, 'sunset'], [14, 'golden hour'], [35, 'afternoon'], [99, 'midday']];

  function env(min, day, pitch, geo) {
    min = ((Math.round(min * 10) / 10 % 1440) + 1440) % 1440;
    const s = solar(day, geo), e = elevation(min, day, geo), morning = min < s.noon;
    const game = pitch !== null && pitch !== undefined && min >= pitch - 90 && min <= pitch + 200;
    let phase = 'midday';
    for (const p of PHASES) if (e <= p[0]) { phase = p[1]; break; }
    if (morning && e < 3 && e > -18) phase = e > -1 ? 'sunrise' : 'dawn';
    const x = B3.calendar.date(day);
    return { min: min, day: day, e: e, morning: morning, phase: phase, game: game, lit: game && e < 25, city: e < 2,
      late: min > 23 * 60 + 30 || min < 5 * 60 + 30, m: x.m, d: x.d, wd: x.wd, rise: s.rise, set: s.set,
      stars: clamp((-e - 4) / 10, 0, 1), moon: clamp((-e - 2) / 8, 0, 1), sunUp: e > -2 && e < 32 };
  }

  // The sky's tokens. The top two colors carry the hero's and the header bands' text: moved toward the deep night only as far
  // as SKY_INK and SKY_SOFT need for 4.5:1 (Session 47).
  // (toward the top color deepened, so a day sky stays blue).
  function safe(c, top) { return hex(C().toward(c, mix(top, DEEP, 0.6), [SKY_INK, SKY_SOFT], C().NEED_TEXT).c); }
  function tokens(v) {
    const st = stops(v.e, v.morning), dark = v.e < -6;
    const s0 = safe(st[0], st[0]), s1 = safe(st[1], st[0]);
    const far = mix(mix(st[3], st[1], 0.35), NIGHT, 0.3);
    return {
      '--sky-0': st[0], '--sky-1': st[1], '--sky-2': st[2], '--sky-3': st[3], '--sky-0t': s0, '--sky-1t': s1, '--sky-bar': s0,
      '--loss': rgba(mix(st[3], '#ffffff', 0.15), dark ? 0.42 : 0.36),
      '--stars': String(Math.round(v.stars * 100) / 100), '--moon': String(Math.round(v.moon * 100) / 100),
      '--far': far, '--far-2': mix(far, st[3], 0.4), '--mid': mix(st[2], NIGHT, 0.64), '--mid-2': mix(st[2], NIGHT, 0.5),
      '--snow': mix(st[3], '#ffffff', dark ? 0.15 : 0.6), '--water': mix(st[2], st[1], 0.35), '--water-2': mix(st[3], '#ffffff', 0.2),
      '--cloud': v.e > 14 ? '#ffffff' : v.e > -4 ? mix(st[3], '#ffffff', 0.25) : mix(st[1], '#ffffff', 0.06),
      '--cloud-lit': v.e > 14 ? '#ffffff' : mix(st[2], '#ffd9a0', 0.4),
      '--cloud-a': String(v.e > 14 ? 0.85 : v.e > -4 ? 0.62 : v.stars > 0.5 ? 0.25 : 0.4),
      '--sun': v.e > 14 ? '#fffbe8' : mix('#ffd27a', '#ff8a3d', clamp((14 - v.e) / 14, 0, 1)),
      '--rim': mix(st[3], '#ffe2b0', 0.5),
      '--bird': v.e > 8 ? mix(st[1], NIGHT, 0.55) : NIGHT
    };
  }

  // The moon's phase from a known new moon (January 6, 2000, 18:14 UTC) and the 29.53-day month, at about 10 PM Eastern.
  function moonPhase(day) {
    const x = B3.calendar.date(day), t = Date.UTC(x.y, x.m - 1, x.d, 2);
    const p = ((t - Date.UTC(2000, 0, 6, 18, 14)) / 86400000) % 29.530588;
    return p / 29.530588;
  }

  // ---- The team on the night ----
  // Session 48 (the owner's note, "more natural"): the team's colors are worn softened (B3.color.soft: less saturated, their
  // lightness nearer the middle; a very light one dimmed as on the paper pages at night, B3.color.dim), like painted steel and
  // dyed cloth at dusk, everywhere on the skyline: the fascia, the seats, the bunting, the fill. Claude's default.
  function team(colors) {
    if (!colors || colors.length < 2) fail('a team needs two colors');
    const K = C(), c0 = hex(K.dim(K.soft(colors[0]), 'dark')), c1 = hex(K.dim(K.soft(colors[1]), 'dark'));
    const accent = K.contrast(c0, NIGHT) >= K.NEED_UI ? c0 : K.contrast(c1, NIGHT) >= K.NEED_UI ? c1 : hex(K.toward(c0, '#ffffff', [NIGHT], K.NEED_UI).c);
    const F = K.readable(accent);
    const ink = hex(K.toward(accent, '#ffffff', [NIGHT, NIGHT2], K.NEED_TEXT).c);
    return { '--sk-c0': c0, '--sk-c1': c1, '--sk-fill': hex(F.bg), '--sk-fill-ink': hex(F.ink),
      '--sk-fill-ring': K.contrast(F.bg, NIGHT) >= K.NEED_UI ? 'transparent' : ink, '--sk-accent-ink': ink };
  }
  function checks(colors) {
    const K = C(), t = team(colors), out = [];
    const add = (what, fg, bg, need) => out.push({ what: what, fg: fg, bg: bg, ratio: K.contrast(fg, bg), need: need });
    add('text on the fill', t['--sk-fill-ink'], t['--sk-fill'], K.NEED_TEXT);
    add('the fill (or its ring) on the night', t['--sk-fill-ring'] === 'transparent' ? t['--sk-fill'] : t['--sk-fill-ring'], NIGHT, K.NEED_UI);
    for (const [n, bg] of [['the night', NIGHT], ['the raised night', NIGHT2]]) {
      add('team text on ' + n, t['--sk-accent-ink'], bg, K.NEED_TEXT);
      add('text on ' + n, INK, bg, 7);
      add('secondary text on ' + n, INK2, bg, K.NEED_TEXT);
      add('labels on ' + n, INK3, bg, K.NEED_TEXT);
    }
    return out;
  }
  function skyChecks(v) {
    const K = C(), t = tokens(v), out = [];
    for (const k of ['--sky-0t', '--sky-1t']) for (const [n, fg] of [['text', SKY_INK], ['soft text', SKY_SOFT]]) {
      out.push({ what: n + ' on ' + k, fg: fg, bg: t[k], ratio: K.contrast(fg, t[k]), need: K.NEED_TEXT });
    }
    return out;
  }

  function clockLabel(min) {
    min = ((Math.round(min) % 1440) + 1440) % 1440;
    const h = Math.floor(min / 60), m = min % 60;
    return ((h + 11) % 12 + 1) + ':' + (m < 10 ? '0' : '') + m + (h < 12 ? ' AM' : ' PM');
  }

  B3.sky = { solar: solar, elevation: elevation, env: env, stops: stops, tokens: tokens, moonPhase: moonPhase, team: team,
    checks: checks, skyChecks: skyChecks, clockLabel: clockLabel, daylight: daylight,
    NIGHT: NIGHT, NIGHT2: NIGHT2, INK: INK, INK2: INK2, INK3: INK3, SKY_INK: SKY_INK, SKY_SOFT: SKY_SOFT };
})(typeof globalThis !== 'undefined' ? globalThis : this);
