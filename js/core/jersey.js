// Jersey A, "the back" (M3 step 3.1 task 11, Session 48; the design: docs/look/jersey/back/, Session 44, rewritten for the
// game): the style's colors and its drawn numerals. Logic file: no DOM. The drawing is js/ui/home-jersey.js.
//
//   B3.jersey.theme(colors, scheme)  the style's tokens for a team's two colors in a scheme ('light' | 'dark'):
//                                    { tokens: { '--jy-name': value }, checks: [{ what, fg, bg, ratio, need }], info }
//   B3.jersey.DIGITS                 the ten block athletic numerals on a 60 x 100 grid: { '0': { d, x0, x1 }, ... } (d an
//                                    SVG path of absolute M/H/V/L/Z commands, holes cut even-odd; x0, x1 its left and right)
//   B3.jersey.layout(text)           the digits of text set side by side: { d, w } (the path, the width; 100 tall)
//   B3.jersey.SPACE                  the room between two digits (grid units)
//
// The tokens (every rule Claude's default, Session 48, from the proposal's decisions 5 and 6):
//   fabric      home whites in light (a warm white with pinstripes); in dark the team's dark alternate: the darker team color
//               taken down to night (luminance at most NIGHT), with a mesh
//   num-fill    the first color if it stands 3:1 on the fabric, else whichever color reads better, moved only as far as 3:1
//               (also 3:1 on the paper's card, where the standings' last ten are drawn on desktops)
//   num-trim    the other color: the outline. If it can't stand TRIM_MIN on the fabric (a white on the whites, a black on a
//               dark alternate) it stays as it is and gets a keyline in the fill color outside it (num-key)
//   num-gap     a ring of fabric between fill and outline when the two have one brightness (under ONE_BRIGHT)
//   ink, soft, accent   body, secondary and team-colored text on the fabric, all 4.5:1
//   go          Sim today: a twill patch in the number's color (B3.color.readable), its edge the outline color
//   patch       the sleeve patch (the alert count) and Stop: the outline color as a fill (the number's when the outline is
//               a keyed white or black)
//   band        the phone's hem (the tab bar) and the desktop's top bar: the number's color in light, a darker fabric in dark
//   cord, win, loss, dot, lit, arrow   the piping: the cord in the outline color, a win's stitch in the fill color, a
//               loss's lighter where the color allows but 3:1 on the fabric, the wall (desktops: losses reach out of the
//               jersey) and the card; games to come as dots at 3:1; the lit reach and the arrow in the accent
//   wall        the clubhouse wall behind the desktop's jersey, with month names on it at 4.5:1 (wall-soft)
// In dark, a very light team color is dimmed first (B3.color.dim: the shared rule, Home isn't a flashlight at night).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const NIGHT = 0.022;      // the dark alternate's luminance at most
  const NEED_NUM = 3;       // the number, the stitches: large text and graphics
  const TRIM_MIN = 1.6;     // an outline weaker than this on the fabric gets a keyline
  const ONE_BRIGHT = 1.45;  // fill and outline closer than this get a ring of fabric between them
  const NEED_TEXT = 4.5;
  const LIGHT_FABRIC = [246, 244, 238];
  const LIGHT_WALL = [222, 221, 216];
  const WHITE = [255, 255, 255], BLACK = [0, 0, 0];
  const SPACE = 6;

  // The numerals: block athletic digits, stroke 18, corners cut at 45 degrees (12 units). Drawn for this style.
  const DIGITS = {
    '0': { d: 'M12 0H48L60 12V88L48 100H12L0 88V12ZM18 18V82H42V18Z', x0: 0, x1: 60 },
    '1': { d: 'M10 14L24 0H42V82H52V100H10V82H24V28H10Z', x0: 10, x1: 52 },
    '2': { d: 'M0 24V12L12 0H48L60 12V50L50 60H18V82H60V100H0V54L10 44H42V18H18V24Z', x0: 0, x1: 60 },
    '3': { d: 'M0 24V12L12 0H48L60 12V42L54 50L60 58V88L48 100H12L0 88V76H18V82H42V59H22V41H42V18H18V24Z', x0: 0, x1: 60 },
    '4': { d: 'M32 0H52V62H60V78H52V100H34V78H0V60ZM34 62V30L17 62Z', x0: 0, x1: 60 },
    '5': { d: 'M0 0H60V18H18V38H48L60 50V88L48 100H12L0 88V74H18V82H42V56H0Z', x0: 0, x1: 60 },
    '6': { d: 'M12 0H48L60 12V26H42V18H18V40H48L60 52V88L48 100H12L0 88V12ZM18 58V82H42V58Z', x0: 0, x1: 60 },
    '7': { d: 'M0 0H60V18L41 100H22L41 18H0Z', x0: 0, x1: 60 },
    '8': { d: 'M12 0H48L60 12V42L54 50L60 58V88L48 100H12L0 88V58L6 50L0 42V12ZM18 18V41H42V18ZM18 59V82H42V59Z', x0: 0, x1: 60 },
    '9': { d: 'M48 100H12L0 88V74H18V82H42V60H12L0 48V12L12 0H48L60 12V88ZM18 18V42H42V18Z', x0: 0, x1: 60 }
  };

  // A digit's path moved right by dx (its commands are absolute M, H, V, L, Z).
  function place(d, dx) {
    return d.replace(/([MLHVZ])([^MLHVZ]*)/g, (all, c, a) => {
      const n = a.trim() ? a.trim().split(/[\s,]+/).map(Number) : [];
      if (c === 'H') return 'H' + (n[0] + dx);
      if (c === 'M' || c === 'L') return c + (n[0] + dx) + ' ' + n[1];
      return c + a.trim();
    });
  }
  function layout(text) {
    let x = 0, d = '';
    String(text).split('').forEach((ch) => {
      const g = DIGITS[ch];
      if (!g) return;
      if (d) x += SPACE;
      d += place(g.d, x - g.x0);
      x += g.x1 - g.x0;
    });
    return { d: d, w: x };
  }

  // ---- Colors ----
  function fabricOf(c0, c1, dark) {
    const K = B3.color;
    if (!dark) return LIGHT_FABRIC.slice();
    const base = K.lum(c0) <= 0.25 || K.lum(c0) <= K.lum(c1) ? c0 : c1;
    let k = 0.25, f = K.rgb(K.hex(K.mix(base, BLACK, k)));
    while (K.lum(f) > NIGHT && k < 0.98) { k += 0.02; f = K.rgb(K.hex(K.mix(base, BLACK, k))); }
    return f;
  }

  function theme(colors, scheme) {
    const K = B3.color;
    if (!colors || colors.length < 2) throw new Error('B3.jersey: a team needs two colors');
    colors = colors.map((c) => B3.color.hex(B3.color.soft(c))); // softer colors (the owner's note, Session 48)
    const dark = scheme === 'dark';
    const P = K.PAPER[dark ? 'dark' : 'light'];
    const r = (c) => K.rgb(K.hex(c)); // whole channels: what is measured is what is drawn
    const con = K.contrast, mix = (a, b, t) => r(K.mix(a, b, t));
    const c0 = K.dim(colors[0], dark ? 'dark' : 'light'), c1 = K.dim(colors[1], dark ? 'dark' : 'light');
    const away = dark ? WHITE : BLACK; // the way a color moves to stand out on the fabric
    const F = fabricOf(c0, c1, dark);
    const wall = dark ? mix(F, BLACK, 0.5) : LIGHT_WALL.slice();
    const card = r(P.card);

    // The number.
    const fillRaw = con(c0, F) >= NEED_NUM ? c0 : con(c1, F) > con(c0, F) ? c1 : c0;
    const trim = r(fillRaw === c0 ? c1 : c0);
    const fill = K.toward(fillRaw, away, [F, card], NEED_NUM).c;
    const trimOk = con(trim, F) >= TRIM_MIN;
    const key = trimOk ? null : fill;
    const gap = con(fill, trim) < ONE_BRIGHT;
    const thread = (c) => mix(c, K.lum(c) > 0.3 ? BLACK : WHITE, 0.5);

    // Text on the fabric.
    const ink = mix(F, dark ? WHITE : BLACK, dark ? 0.9 : 0.86);
    const soft = K.toward(mix(ink, F, 0.34), ink, [F], NEED_TEXT + 0.1).c;
    const accent = K.toward(fill, away, [F], NEED_TEXT + 0.1).c;
    const line = mix(ink, F, 0.82);

    // Sim today, the sleeve patch and Stop, the bands.
    const go = K.readable(fill);
    const goEdge = trimOk ? trim : mix(F, away, 0.7);
    const patch = K.readable(trimOk ? trim : fill);
    const patchEdge = trimOk ? fill : mix(F, away, 0.5);
    const band = K.readable(dark ? mix(F, BLACK, 0.45) : fill);
    const bandAccent = dark ? accent : con(trim, band.bg) >= 3 ? trim : band.ink;

    // The piping.
    const cord = trimOk ? trim : mix(fill, F, 0.45);
    const lossOn = [F, wall, card];
    const worst = (c) => Math.min.apply(null, lossOn.map((x) => con(c, x)));
    let lt = 0.36, loss = mix(fill, F, lt);
    while (worst(loss) < NEED_NUM && lt > 0) { lt = Math.max(0, lt - 0.02); loss = mix(fill, F, lt); }
    if (worst(loss) < NEED_NUM) loss = K.toward(loss, away, lossOn, NEED_NUM).c;
    const dot = K.toward(mix(ink, F, 0.55), ink, [F], NEED_NUM).c;
    const wallInk = mix(wall, dark ? WHITE : BLACK, dark ? 0.9 : 0.86);
    const wallSoft = K.toward(mix(wallInk, wall, 0.34), wallInk, [wall], NEED_TEXT + 0.1).c;

    const hx = K.hex, ra = K.rgba;
    const tokens = {
      '--jy-fabric': hx(F), '--jy-stripe': dark ? ra(WHITE, 0.045) : ra(fill, 0.13),
      '--jy-ink': hx(ink), '--jy-soft': hx(soft), '--jy-line': hx(line), '--jy-accent': hx(accent),
      '--jy-wall': hx(wall), '--jy-wall-soft': hx(wallSoft),
      '--jy-num-fill': hx(fill), '--jy-num-fill-st': hx(thread(fill)), '--jy-num-trim': hx(trim), '--jy-num-trim-st': hx(thread(trim)),
      '--jy-num-key': key ? hx(key) : 'transparent', '--jy-num-gap': gap ? hx(F) : 'transparent',
      '--jy-twill-a': ra(WHITE, 0.06), '--jy-twill-b': ra(BLACK, 0.06),
      '--jy-name-fill': hx(fill), '--jy-name-trim': trimOk ? hx(trim) : hx(F),
      '--jy-go': hx(go.bg), '--jy-go-ink': hx(go.ink), '--jy-go-st': ra(go.ink, 0.7), '--jy-go-edge': hx(goEdge), '--jy-go-gap': gap ? hx(F) : hx(goEdge),
      '--jy-patch': hx(patch.bg), '--jy-patch-ink': hx(patch.ink), '--jy-patch-edge': hx(patchEdge), '--jy-patch-st': ra(patch.ink, 0.7),
      '--jy-band': hx(band.bg), '--jy-band-ink': hx(band.ink), '--jy-band-soft': hx(band.soft), '--jy-band-accent': hx(bandAccent),
      '--jy-cord': hx(cord), '--jy-cord-st': ra(thread(cord), 0.9), '--jy-win': hx(fill), '--jy-loss': hx(loss),
      '--jy-dot': hx(dot), '--jy-lit': hx(accent), '--jy-arrow': hx(accent)
    };

    const checks = [];
    const add = (what, fg, bg, need) => checks.push({ what: what, fg: hx(fg), bg: hx(bg), ratio: con(fg, bg), need: need });
    add('text on the fabric', ink, F, NEED_TEXT);
    add('soft text on the fabric', soft, F, NEED_TEXT);
    add('team-colored text on the fabric', accent, F, NEED_TEXT);
    add('Sim today\'s label', go.ink, go.bg, NEED_TEXT);
    add('the sleeve patch\'s count and Stop\'s label', patch.ink, patch.bg, NEED_TEXT);
    add('the hem\'s and top bar\'s labels', band.ink, band.bg, NEED_TEXT);
    add('the hem\'s and top bar\'s soft labels', band.soft, band.bg, NEED_TEXT);
    add('the number on the fabric', fill, F, NEED_NUM);
    add('the number\'s outer edge on the fabric', key || trim, F, TRIM_MIN);
    add('the number\'s fill apart from its outline', fill, gap ? F : trim, gap ? NEED_NUM : ONE_BRIGHT);
    add('a win\'s stitch on the fabric', fill, F, NEED_NUM);
    add('a win\'s stitch on the card (last ten)', fill, card, NEED_NUM);
    add('a loss\'s stitch on the fabric', loss, F, NEED_NUM);
    add('a loss\'s stitch on the wall', loss, wall, NEED_NUM);
    add('a loss\'s stitch on the card (last ten)', loss, card, NEED_NUM);
    add('a game to come (dot)', dot, F, NEED_NUM);
    add('month names on the wall', wallSoft, wall, NEED_TEXT);
    return { tokens: tokens, checks: checks, info: { key: !!key, gap: gap, fillIsFirst: fillRaw === c0 } };
  }

  B3.jersey = { theme: theme, DIGITS: DIGITS, layout: layout, SPACE: SPACE, NIGHT: NIGHT };
})(typeof globalThis !== 'undefined' ? globalThis : this);
