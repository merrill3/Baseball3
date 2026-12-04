// The color helper (M3 step 3.1 task 5, Session 46; docs/plan.md "Step 3.1": the color helper and team tokens are shared, so
// every Home style passes the same contrast check for all 30 teams). Logic file: no DOM. Colors are '#rrggbb' strings or
// [r, g, b] arrays (0-255).
//
//   B3.color.rgb(c)                 [r, g, b] of '#rgb', '#rrggbb' or an array
//   B3.color.hex(c)                 '#rrggbb'
//   B3.color.rgba(c, a)             'rgba(r,g,b,a)'
//   B3.color.lum(c)                 WCAG relative luminance (0 black .. 1 white)
//   B3.color.contrast(a, b)         WCAG contrast ratio (1 .. 21)
//   B3.color.mix(a, b, t)           a moved toward b by t (0 .. 1), as [r, g, b]
//   B3.color.readable(bg, need)     a fill with text on it: { bg, ink, soft, moved } (arrays). The ink is a near-white or a
//                                   near-black tinted by the color, whichever reads better; the fill moves away from its ink
//                                   only as far as body text needs (need, default 4.5); soft (secondary text) reads 4.5:1 too
//   B3.color.toward(c, goal, on, need)  c moved toward goal until it reads `need` against every color in `on` (an array of
//                                   colors): { c, moved }
//   B3.color.PAPER                  the paper pages' colors in each scheme: { light: {...}, dark: {...} } (css/style.css keeps
//                                   the same values; core.test.js checks they match)
//   B3.color.HOUSE                  the game's own two colors, worn when no team is picked (the welcome page)
//   B3.color.dim(c, scheme)         a very light team color dimmed at night (luminance over DIM_LUM: by DIM)
//   B3.color.soft(c)                a team color softened for a large fill (less saturated, its lightness nearer the middle)
//   B3.color.team(colors, scheme)   the shared team tokens for a team's two colors in a scheme ('light' | 'dark'):
//                                   { tokens: { '--name': value }, info: { close, moved: { fill0, fill1, accent } } }
//   B3.color.checks(colors, scheme) every contrast pair the shared look relies on: [{ what, fg, bg, ratio, need }]
//
// The tokens (every value Claude's default, Session 46; the seam's rules, docs/look/seam/notes.md decisions 11 and 12):
//   --team0, --team1         the team's colors as they are (decoration: chips, the tab mark; no text on them)
//   --fill0, --fill1         each color as a fill that carries text, with --fillN-ink, --fillN-soft and --fillN-line
//   --head, --head-ink, --head-soft, --head-line   the top bar and the header band on the paper pages: the first color
//   --accent, --accent-ink   the team color that reads better on paper, moved toward the paper's ink until 4.5:1 (links,
//                            your rows' stripe, the primary button); its ink for text on it
//   --ink, --ink-text, --ink-on   the phone's tab bar: a near-black tinted by the first color, its labels and the current one
//   --edge                   a hairline where the two fills meet when they are close (contrast under CLOSE), else transparent
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const NEED_TEXT = 4.5;   // body text (WCAG AA)
  const NEED_UI = 3;       // large text and graphics
  const CLOSE = 1.5;       // two fills this close get a hairline between them (the seam's decision 11)
  const DIM_LUM = 0.4;     // at night a team color brighter than this is dimmed ...
  const DIM = 0.16;        // ... by this much (the seam's decision 12: Home isn't a flashlight at night)
  const WHITE = [255, 255, 255], BLACK = [0, 0, 0];

  function fail(msg) { throw new Error('B3.color: ' + msg); }
  function rgb(c) {
    if (Array.isArray(c)) return c.slice(0, 3);
    if (typeof c !== 'string' || c[0] !== '#') fail('not a color: ' + c);
    let h = c.slice(1);
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    if (!/^[0-9a-fA-F]{6}$/.test(h)) fail('not a color: ' + c);
    return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
  }
  const clamp = (v) => Math.max(0, Math.min(255, Math.round(v)));
  function hex(c) { return '#' + rgb(c).map((v) => clamp(v).toString(16).padStart(2, '0')).join(''); }
  function rgba(c, a) { return 'rgba(' + rgb(c).map(clamp).join(',') + ',' + a + ')'; }
  function lum(c) {
    const v = rgb(c).map((x) => { x = clamp(x) / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); });
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
  }
  function contrast(a, b) { const A = lum(a), B = lum(b); return (Math.max(A, B) + 0.05) / (Math.min(A, B) + 0.05); }
  function mix(a, b, t) { const x = rgb(a), y = rgb(b); return x.map((v, i) => v + (y[i] - v) * t); }
  // Rounded to whole channels, so what is measured is what is drawn.
  const round = (c) => rgb(c).map(clamp);

  function toward(c, goal, on, need) {
    c = round(c);
    let out = c, t = 0;
    const ok = (x) => on.every((o) => contrast(x, o) >= need);
    while (!ok(out) && t < 1) { t = Math.min(1, t + 0.02); out = round(mix(c, goal, t)); }
    return { c: out, moved: t };
  }

  function readable(bg, need) {
    need = need || NEED_TEXT;
    bg = round(bg);
    const light = round(mix(bg, WHITE, 0.94)), dark = round(mix(bg, BLACK, 0.86));
    const ink = contrast(bg, light) >= contrast(bg, dark) ? light : dark;
    const m = toward(bg, ink === light ? BLACK : WHITE, [ink], need);
    const out = m.c;
    // Secondary text: the ink a little toward the fill, as far as body text allows.
    let soft = ink;
    for (const t of [0.3, 0.24, 0.18, 0.12, 0.06]) {
      const s = round(mix(ink, out, t));
      if (contrast(s, out) >= NEED_TEXT) { soft = s; break; }
    }
    return { bg: out, ink: ink, soft: soft, moved: m.moved };
  }

  const PAPER = {
    light: { paper: '#f5f3ee', paper2: '#ebe8e0', card: '#fcfbf8', ink: '#191b1f', soft: '#585c65', line: '#d9d5cb', danger: '#b3261e', dangerInk: '#ffffff' },
    dark: { paper: '#131518', paper2: '#1f2227', card: '#1a1d21', ink: '#e9e7e2', soft: '#a0a4ab', line: '#30343a', danger: '#f2b8b5', dangerInk: '#3a0b08' }
  };
  const HOUSE = ['#22344F', '#C8643B'];

  // Softer colors (the owner's note, Session 48: "more natural"): a team color used as a large fill keeps its hue but loses
  // some of its saturation (SOFT) and its extremes of lightness (pulled SOFT_L toward the middle), like a dyed cloth rather
  // than a screen's pure color. Claude's defaults: SOFT 0.22, SOFT_L 0.06.
  const SOFT = 0.22, SOFT_L = 0.06;
  function soft(c) {
    const [r, g, b] = rgb(c).map((v) => v / 255);
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn;
    if (d < 1e-6) return round([r * 255, g * 255, b * 255].map((v) => v + (127.5 - v) * SOFT_L));
    const s0 = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn);
    let hh = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4;
    hh /= 6;
    const s1 = s0 * (1 - SOFT), l1 = l + (0.5 - l) * SOFT_L;
    const q = l1 < 0.5 ? l1 * (1 + s1) : l1 + s1 - l1 * s1, p = 2 * l1 - q;
    const f = (t) => { t = (t + 1) % 1; return t < 1 / 6 ? p + (q - p) * 6 * t : t < 0.5 ? q : t < 2 / 3 ? p + (q - p) * (2 / 3 - t) * 6 : p; };
    return round([f(hh + 1 / 3), f(hh), f(hh - 1 / 3)].map((v) => v * 255));
  }

  function dim(c, scheme) { return scheme === 'dark' && lum(c) > DIM_LUM ? round(mix(c, BLACK, DIM)) : round(c); }

  function team(colors, scheme) {
    if (!colors || colors.length < 2) fail('a team needs two colors');
    scheme = scheme === 'dark' ? 'dark' : 'light';
    const P = PAPER[scheme];
    const c0 = rgb(colors[0]), c1 = rgb(colors[1]);
    const F0 = readable(dim(soft(c0), scheme)), F1 = readable(dim(soft(c1), scheme));
    // The accent: the color that reads better on the paper, moved toward the paper's ink until text on every paper surface
    // reads (4.5:1).
    const papers = [P.paper, P.paper2, P.card];
    const worst = (c) => Math.min.apply(null, papers.map((p) => contrast(c, p)));
    const pick = soft(worst(c0) >= worst(c1) ? c0 : c1);
    const A = toward(pick, rgb(P.ink), papers, NEED_TEXT);
    const accentInk = readable(A.c).ink;
    const close = contrast(F0.bg, F1.bg) < CLOSE;
    const ink = round(mix(c0, BLACK, 0.82));
    const tokens = {
      '--team0': hex(c0), '--team1': hex(c1),
      '--fill0': hex(F0.bg), '--fill0-ink': hex(F0.ink), '--fill0-soft': hex(F0.soft), '--fill0-line': rgba(F0.ink, 0.3),
      '--fill1': hex(F1.bg), '--fill1-ink': hex(F1.ink), '--fill1-soft': hex(F1.soft), '--fill1-line': rgba(F1.ink, 0.3),
      '--head': hex(F0.bg), '--head-ink': hex(F0.ink), '--head-soft': hex(F0.soft), '--head-line': rgba(F0.ink, 0.3),
      '--accent': hex(A.c), '--accent-ink': hex(accentInk),
      '--ink': hex(ink), '--ink-text': hex(mix(ink, WHITE, 0.7)), '--ink-on': '#ffffff',
      '--edge': close ? rgba(F0.ink, 0.55) : 'transparent'
    };
    return { tokens: tokens, info: { close: close, moved: { fill0: F0.moved, fill1: F1.moved, accent: A.moved } } };
  }

  function checks(colors, scheme) {
    scheme = scheme === 'dark' ? 'dark' : 'light';
    const t = team(colors, scheme).tokens, P = PAPER[scheme];
    const out = [];
    const add = (what, fg, bg, need) => out.push({ what: what, fg: fg, bg: bg, ratio: contrast(fg, bg), need: need });
    for (const n of ['0', '1']) {
      add('fill' + n + ' text', t['--fill' + n + '-ink'], t['--fill' + n], NEED_TEXT);
      add('fill' + n + ' soft text', t['--fill' + n + '-soft'], t['--fill' + n], NEED_TEXT);
    }
    add('the header band\'s text', t['--head-ink'], t['--head'], NEED_TEXT);
    add('the header band\'s soft text', t['--head-soft'], t['--head'], NEED_TEXT);
    for (const s of ['paper', 'paper2', 'card']) {
      add('accent text on ' + s, t['--accent'], P[s], NEED_TEXT);
      add('text on ' + s, P.ink, P[s], 7);
      add('soft text on ' + s, P.soft, P[s], NEED_TEXT);
      add('danger text on ' + s, P.danger, P[s], NEED_TEXT);
      add('a line on ' + s, P.line, P[s], 1.15);
    }
    add('text on the accent', t['--accent-ink'], t['--accent'], NEED_TEXT);
    add('text on danger', P.dangerInk, P.danger, NEED_TEXT);
    add('the tab bar\'s labels', t['--ink-text'], t['--ink'], NEED_TEXT);
    add('the tab bar\'s current label', t['--ink-on'], t['--ink'], NEED_TEXT);
    return out;
  }

  B3.color = { rgb: rgb, hex: hex, rgba: rgba, lum: lum, contrast: contrast, mix: mix, readable: readable, toward: toward,
    dim: dim, soft: soft, team: team, checks: checks, PAPER: PAPER, HOUSE: HOUSE, NEED_TEXT: NEED_TEXT, NEED_UI: NEED_UI, CLOSE: CLOSE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
