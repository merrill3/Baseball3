// Jersey A, "the back" (Session 44): the style's own code. Not the game's code: a design mockup.
// It reads LOOK (../model.js, the shared content model over ../data.js, the game's own simmed seasons) and adds:
//   JB.theme(team, scheme)       the style's tokens (CSS custom properties) from the team's two colors, plus their contrast checks
//   JB.number(text, opts)        today's game as a twill number: drawn block numerals (no font), outline, stitched edges
//   JB.name(text, opts)          the team name arched across the shoulders
//   JB.piping(games, opts)       the seismograph as the side-seam piping: one function taking the 162-game list
//   JB.patch(...)                the round sleeve patch (the alert count) and the season-over patches
// Every choice here is Claude's default (notes.md lists them).
var JB = (function () {
  'use strict';
  var L = LOOK, T = L.TEAMS, hex = L.hex, css = L.css, mix = L.mix, con = L.contrast, lum = L.lum, WHITE = L.WHITE, BLACK = L.BLACK;
  var uid = 0;

  // ---------------------------------------------------------------- color
  // A color with readable text on it (the seam's rule, shared in 3.1): near-white or near-black ink tinted by the color,
  // whichever reads better; if text still fails `min`, the color moves only as far as it must.
  function readable(bg, min) {
    min = min || 4.5;
    var light = mix(bg, WHITE, 0.94), dark = mix(bg, BLACK, 0.86);
    var ink = con(bg, light) >= con(bg, dark) ? light : dark, out = bg, t = 0;
    while (con(out, ink) < min && t < 0.6) { t += 0.02; out = mix(bg, ink === light ? BLACK : WHITE, t); }
    return { bg: out, ink: ink, moved: t };
  }
  function thread(c) { return mix(c, lum(c) > 0.3 ? BLACK : WHITE, 0.5); } // a stitch: the layer's own thread, lighter or darker

  // The fabric: home whites in light, the team's dark alternate in dark (the darker team color, taken down to night).
  function fabricOf(c0, c1, dark) {
    if (!dark) return [246, 244, 238];
    var base = lum(c0) <= 0.25 || lum(c0) <= lum(c1) ? c0 : c1, k = 0.25, f = mix(base, BLACK, k);
    while (lum(f) > 0.022 && k < 0.96) { k += 0.02; f = mix(base, BLACK, k); }
    return f;
  }

  // The tokens. Rules (all teams, both schemes):
  //  - the number's fill is the first color if it stands 3:1 on the fabric, else whichever reads better (moved to 3:1);
  //  - the other color is the outline; if it can't stand 1.6:1 on the fabric (a white on whites, a black on the dark
  //    alternate) it stays, and gains an outer keyline in the fill color, the way real jerseys do it;
  //  - if fill and outline are one brightness (under 1.45:1, Detroit), a fabric-colored ring separates them;
  //  - text: ink and soft ink on the fabric at 4.5:1; the accent (team-colored text) at 4.5:1; Sim today's label 4.5:1.
  function theme(id, scheme) {
    var t = T[id], c0 = hex(t.colors[0]), c1 = hex(t.colors[1]), dark = scheme === 'dark';
    var F = fabricOf(c0, c1, dark);
    var fillRaw = con(c0, F) >= 3 ? c0 : (con(c1, F) > con(c0, F) ? c1 : c0), trim = fillRaw === c0 ? c1 : c0;
    var fill = L.against(fillRaw, F, 3);
    var trimOk = con(trim, F) >= 1.6, key = trimOk ? null : fill;
    var gap = con(fill, trim) < 1.45 ? F : null;
    var ink = dark ? mix(F, WHITE, 0.9) : mix(F, BLACK, 0.86);
    var soft = mix(ink, F, 0.34); if (con(soft, F) < 4.6) soft = mix(ink, F, 0.2);
    var accent = L.against(fill, F, 4.6);
    var go = readable(fill);                                   // Sim today: a twill patch in the number's color
    var goEdge = trimOk ? trim : (dark ? mix(F, WHITE, 0.75) : mix(F, BLACK, 0.7));
    var patchBase = trimOk ? trim : fill, patch = readable(patchBase);  // the sleeve patch: the other color
    var patchEdge = patchBase === trim ? fill : (key ? mix(F, dark ? WHITE : BLACK, 0.5) : trim);
    var band = dark ? readable(mix(F, BLACK, 0.45)) : readable(fill);    // the hem band (phone tabs) and the pages' header band
    var bandAccent = dark ? accent : (con(trim, band.bg) >= 3 ? trim : band.ink);
    var cord = trimOk ? trim : mix(fill, F, 0.45);
    var lt = 0.36, loss = mix(fill, F, lt);                       // losses: lighter than wins, but kept at 3:1 (the side says win or loss)
    while (con(loss, F) < 3 && lt > 0) { lt = Math.max(0, lt - 0.02); loss = mix(fill, F, lt); }
    var paper = dark ? [24, 25, 28] : [251, 250, 247], paperInk = dark ? [232, 231, 227] : [28, 29, 31];
    var paperSoft = mix(paperInk, paper, 0.36), paperAccent = L.against(con(c0, paper) >= con(c1, paper) ? c0 : c1, paper, 4.6);
    var wall = dark ? mix(F, BLACK, 0.5) : [222, 221, 216];

    var tok = {
      '--team0': css(c0), '--team1': css(c1),
      '--fabric': css(F), '--fabric-a': css(F, 0.9), '--stripe': dark ? css(WHITE, 0.035) : css(fill, 0.12),
      '--ink': css(ink), '--soft': css(soft), '--line': css(mix(ink, F, 0.82)), '--accent': css(accent),
      '--num-fill': css(fill), '--num-fill-st': css(thread(fill)), '--num-trim': css(trim), '--num-trim-st': css(thread(trim)),
      '--num-key': key ? css(key) : 'transparent', '--num-gap': gap ? css(gap) : 'transparent',
      '--num-twill-a': css(WHITE, 0.045), '--num-twill-b': css(BLACK, 0.045),
      '--name-fill': css(fill), '--name-trim': trimOk ? css(trim) : css(F),
      '--go': css(go.bg), '--go-ink': css(go.ink), '--go-st': css(go.ink, 0.7), '--go-edge': css(goEdge), '--go-gap': gap ? css(F) : css(goEdge),
      '--patch': css(patch.bg), '--patch-ink': css(patch.ink), '--patch-edge': css(patchEdge), '--patch-st': css(patch.ink, 0.7),
      '--band': css(band.bg), '--band-ink': css(band.ink), '--band-soft': css(mix(band.ink, band.bg, 0.25)), '--band-accent': css(bandAccent),
      '--pipe-cord': css(cord), '--pipe-cord-st': css(thread(cord), 0.9), '--pipe-win': css(fill), '--pipe-loss': css(loss),
      '--pipe-dot': css(mix(ink, F, 0.55)), '--pipe-lit': css(accent), '--pipe-arrow': css(accent),
      '--paper': css(paper), '--paper-2': css(mix(paper, paperInk, 0.05)), '--paper-ink': css(paperInk), '--paper-soft': css(paperSoft),
      '--paper-line': css(mix(paperInk, paper, 0.86)), '--paper-accent': css(paperAccent), '--wall': css(wall),
      '--scrim': dark ? 'rgba(0,0,0,.6)' : 'rgba(20,20,24,.42)'
    };
    var checks = [
      ['body text on the fabric', con(ink, F), 4.5], ['soft text on the fabric', con(soft, F), 4.5],
      ['team-colored text on the fabric', con(accent, F), 4.5], ['Sim today label', con(go.ink, go.bg), 4.5],
      ['tab and band labels', con(band.ink, band.bg), 4.5], ['sleeve patch count (large)', con(patch.ink, patch.bg), 3],
      ['the number on the fabric (large)', con(fill, F), 3], ['win marks on the fabric (graphic)', con(fill, F), 3], ['loss marks on the fabric (graphic)', con(loss, F), 3],
      ['paper text', con(paperInk, paper), 4.5], ['paper soft text', con(paperSoft, paper), 4.5], ['paper accent text', con(paperAccent, paper), 4.5]
    ];
    tok.info = { key: !!key, gap: !!gap, fillIsFirst: fillRaw === c0, lossContrast: con(loss, F), cordContrast: con(cord, F),
      checks: checks, minFail: checks.filter(function (c) { return c[1] < c[2]; }) };
    return tok;
  }
  function apply(tok, el) { var s = (el || document.documentElement).style; for (var k in tok) if (k[0] === '-') s.setProperty(k, tok[k]); }

  // ---------------------------------------------------------------- the twill numerals
  // Block athletic numerals drawn on a 60 x 100 grid (outer corners cut at 45 degrees), so the number looks the same on
  // every device with no font. Each entry: outline path (even-odd holes), left and right edges.
  var DIG = {
    '0': ['M10 0H50L60 10V90L50 100H10L0 90V10ZM18 18V82H42V18Z', 0, 60],
    '1': ['M8 10L18 0H40V84H52V100H8V84H22V22H8Z', 8, 52],
    '2': ['M0 28V10L10 0H50L60 10V52L52 60H18V82H60V100H0V52L8 44H42V18H18V28Z', 0, 60],
    '3': ['M0 26V10L10 0H50L60 10V42L55 50L60 58V90L50 100H10L0 90V74H18V82H42V58H22V42H42V18H18V26Z', 0, 60],
    '4': ['M0 0H18V50H36V0H54V50H60V66H54V100H36V66H0Z', 0, 60],
    '5': ['M0 0H60V18H18V40H50L60 50V90L50 100H10L0 90V74H18V82H42V58H0Z', 0, 60],
    '6': ['M10 0H50L60 10V26H42V18H18V40H50L60 50V90L50 100H10L0 90V10ZM18 58V82H42V58Z', 0, 60],
    '7': ['M0 0H60V20L42 100H22L40 18H0Z', 0, 60],
    '8': ['M10 0H50L60 10V42L55 50L60 58V90L50 100H10L0 90V58L5 50L0 42V10ZM18 18V42H42V18ZM18 58V82H42V58Z', 0, 60],
    '9': ['M50 100H10L0 90V74H18V82H42V60H10L0 50V10L10 0H50L60 10V90ZM42 42H18V18H42Z', 0, 60]
  };
  function shift(d, dx) { // move an absolute M/H/V/L path right by dx
    return d.replace(/([MLHVZ])([^MLHVZ]*)/g, function (_, c, a) {
      var n = a.trim() ? a.trim().split(/[\s,]+/).map(Number) : [];
      if (c === 'H') return 'H' + (n[0] + dx);
      if (c === 'V' || c === 'Z') return c + a.trim();
      return c + (n[0] + dx) + ' ' + n[1];
    });
  }
  // opts: h (px tall at most), w (px wide at most), done (the season over: stitches closed), cls, label
  function number(text, o) {
    o = o || {};
    var OL = 5.2, KEY = 2.2, GAPR = 1.9, pad = OL + KEY + 1, sp = 6, x = pad, d = '';
    String(text).split('').forEach(function (ch, i) { var g = DIG[ch]; if (!g) return; if (i) x += sp; d += shift(g[0], x - g[1]); x += g[2] - g[1]; });
    var W = x + pad, H = 100 + 2 * pad, s = Math.min((o.h || 200) / H, (o.w || 1e4) / W);
    var id = 'tn' + (++uid), sw = function (v) { return (Math.round(v * 100) / 100); };
    var i = 1.7 / s, b = 1.15 / s, dash = sw(2.7 / s) + ' ' + sw(1.8 / s), tw = sw(2.6 / s);
    var dashAttr = o.done ? '' : ' stroke-dasharray="' + dash + '"';
    return '<svg class="twill ' + (o.cls || '') + '" viewBox="0 0 ' + sw(W) + ' ' + sw(H) + '" width="' + Math.round(W * s) + '" height="' + Math.round(H * s) + '" role="img" aria-label="' + (o.label || text) + '">' +
      '<defs><path id="' + id + '" d="' + d + '" fill-rule="evenodd" transform="translate(0 ' + pad + ')"/>' +
      '<clipPath id="' + id + 'c"><use href="#' + id + '"/></clipPath>' +
      '<pattern id="' + id + 'p" width="' + tw + '" height="' + tw + '" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<rect class="tn-twa" width="' + sw(tw / 2) + '" height="' + tw + '"/><rect class="tn-twb" x="' + sw(tw / 2) + '" width="' + sw(tw / 2) + '" height="' + tw + '"/></pattern></defs>' +
      '<use href="#' + id + '" class="tn-key" stroke-width="' + sw(2 * (OL + KEY)) + '"/>' +
      '<use href="#' + id + '" class="tn-trim" stroke-width="' + sw(2 * OL) + '"/>' +
      '<use href="#' + id + '" class="tn-st tn-trim-st" stroke-width="' + sw(2 * (OL - i)) + '"' + dashAttr + '/>' +
      '<use href="#' + id + '" class="tn-trim" stroke-width="' + sw(2 * (OL - i - b)) + '"/>' +
      '<use href="#' + id + '" class="tn-gap" stroke-width="' + sw(2 * GAPR) + '"/>' +
      '<use href="#' + id + '" class="tn-fill"/>' +
      '<use href="#' + id + '" class="tn-tw" fill="url(#' + id + 'p)"/>' +
      '<g clip-path="url(#' + id + 'c)"><use href="#' + id + '" class="tn-st tn-fill-st" stroke-width="' + sw(2 * (i + b)) + '"' + dashAttr + '/>' +
      '<use href="#' + id + '" class="tn-fill-cv" stroke-width="' + sw(2 * i) + '"/></g></svg>';
  }

  // ---------------------------------------------------------------- the name across the shoulders
  // opts: w, h (px), lift (how much the arch rises, px)
  function name(text, o) {
    o = o || {};
    var W = o.w || 300, H = o.h || 64, lift = o.lift || 30, id = 'nm' + (++uid), up = text.toUpperCase();
    var arc = W * 0.9, size = Math.min(o.size || 34, arc * 0.9 / (up.length * 0.86 + 0.6));
    var y0 = H - 8;
    return '<svg class="nob" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" aria-label="' + text + '"><defs><path id="' + id + '" d="M' + (W * 0.04) + ' ' + y0 + ' Q' + (W / 2) + ' ' + (y0 - 2 * lift) + ' ' + (W * 0.96) + ' ' + y0 + '"/></defs>' +
      '<text class="nob-t" style="font-size:' + size.toFixed(1) + 'px"><textPath href="#' + id + '" startOffset="50%" text-anchor="middle">' + up + '</textPath></text></svg>';
  }

  // ---------------------------------------------------------------- the seismograph as the piping
  // games: the team's 162 games ({ day, home, opp, rs, ra }, rs/ra null when not played).
  // opts: n (games played; game n+1 is today's), len (px along the seam), lane (px across), cord (x of the cord),
  //   run (px a run), cap (runs), pad (px), ahead ([first, last] game indices a sim would cover), grow (index from which
  //   marks are new: they stitch in), months (true: month ticks; 'label': plus names to the left of the lane at x = labelX),
  //   arrow (true), done (the season over), title (per-game tooltips)
  // Shapes take their colors from tokens through classes (.pp-*), so a recolor needs no redraw.
  function piping(games, o) {
    var len = o.len, lane = o.lane, cx = o.cord, run = o.run || 1.5, cap = o.cap || 10, pad = o.pad || 6, n = o.n;
    var step = (len - 2 * pad) / Math.max(1, games.length - 1), y = function (i) { return +(pad + i * step).toFixed(2); };
    var lx = o.labelX || 0, w = lane + lx;
    var s = '<svg class="piping" viewBox="' + (-lx) + ' 0 ' + w + ' ' + len + '" width="' + w + '" height="' + len + '" role="img" aria-label="The season so far: ' +
      games.slice(0, n).filter(function (g) { return g.rs > g.ra; }).length + ' wins and ' + games.slice(0, n).filter(function (g) { return g.rs < g.ra; }).length + ' losses, one mark a game down the seam">';
    s += '<line class="pp-cord" x1="' + cx + '" y1="0" x2="' + cx + '" y2="' + len + '"/>';
    s += '<line class="pp-cord-st" x1="' + cx + '" y1="0" x2="' + cx + '" y2="' + len + '"/>';
    var last = null;
    games.forEach(function (g, i) {
      var m = L.fmt(g.day, 'mon');
      if (m !== last) {
        if (i > 0) s += '<line class="pp-mt" x1="' + (cx - 5) + '" y1="' + y(i - 0.5) + '" x2="' + (cx + 5) + '" y2="' + y(i - 0.5) + '"/>';
        if (o.months === 'label' && m !== 'Mar') s += '<text class="pp-ml" x="' + (-6) + '" y="' + (Math.max(y(i), 24) + 4) + '">' + m + '</text>';
        last = m;
      }
    });
    var ah = o.ahead;
    games.forEach(function (g, i) {
      var yy = y(i);
      if (i < n && g.rs !== null) {
        var win = g.rs > g.ra, a = 1.6 + Math.min(cap, Math.abs(g.rs - g.ra)) * run;
        var cls = (win ? 'pp-w' : 'pp-l') + (o.grow !== undefined && i >= o.grow ? ' pp-new' : '');
        s += '<line class="' + cls + '" x1="' + (win ? cx + 1.4 : cx - 1.4) + '" y1="' + yy + '" x2="' + (win ? cx + 1.4 + a : cx - 1.4 - a).toFixed(1) + '" y2="' + yy + '"' +
          (o.grow !== undefined && i >= o.grow ? ' style="animation-delay:' + ((i - o.grow) * 40) + 'ms"' : '') + '>' +
          (o.title ? '<title>Game ' + (i + 1) + ', ' + L.fmt(g.day, 'short') + ': ' + (win ? 'won ' : 'lost ') + g.rs + '-' + g.ra + (g.home ? ' vs ' : ' at ') + T[g.opp].name + '</title>' : '') + '</line>';
      } else {
        var lit = ah && i >= ah[0] && i <= ah[1];
        s += '<circle class="' + (lit ? 'pp-lit' : 'pp-dot') + '" cx="' + (cx + (lit ? 4 : 3)) + '" cy="' + yy + '" r="' + (lit ? 1.5 : 0.95) + '"/>';
      }
    });
    if (ah) s += '<line class="pp-band" x1="' + (cx + 9) + '" y1="' + y(ah[0]) + '" x2="' + (cx + 9) + '" y2="' + y(ah[1]) + '"/>' +
      '<line class="pp-band" x1="' + (cx + 6) + '" y1="' + y(ah[1]) + '" x2="' + (cx + 12) + '" y2="' + y(ah[1]) + '"/>';
    if (o.arrow !== false && n < games.length) {
      var ya = y(n);
      s += '<path class="pp-arrow" d="M' + (cx + 3) + ' ' + ya + ' l8 -5 v10 z"/>';
    }
    if (o.done) s += '<path class="pp-arrow" d="M' + (cx - 6) + ' ' + (len - 3) + ' h12" stroke-width="2"/>';
    return s + '</svg>';
  }

  // The last ten as a tiny horizontal piping (the standings): wins up, losses down.
  function last10(list) {
    var s = '<svg class="l10" viewBox="0 0 52 16" width="52" height="16" aria-label="last ten: ' + list.filter(function (g) { return g.rs > g.ra; }).length + ' wins">' +
      '<line class="pp-cord" x1="0" y1="8" x2="52" y2="8" style="stroke-width:1.4"/>';
    list.forEach(function (g, i) { var w = g.rs > g.ra, a = 2 + Math.min(6, Math.abs(g.rs - g.ra)) * 0.85, x = 3 + i * 5.1;
      s += '<line class="' + (w ? 'pp-w' : 'pp-l') + '" x1="' + x + '" y1="' + (w ? 7 : 9) + '" x2="' + x + '" y2="' + (w ? 7 - a : 9 + a) + '" style="stroke-width:2"/>'; });
    return s + '</svg>';
  }

  // ---------------------------------------------------------------- patches
  // The round sleeve patch: the alert count, with its words around the rim.
  function alertPatch(count, size) {
    var r = size / 2, id = 'ap' + (++uid), fs = Math.max(8.5, size * 0.12);
    var top = count ? (count === 1 ? 'ALERT' : 'ALERTS') : 'ALL CLEAR', bottom = 'MANAGE TEAM';
    var rt = r - fs * 0.95 - 3;
    return '<svg class="apatch' + (count ? '' : ' clear') + '" viewBox="0 0 ' + size + ' ' + size + '" width="' + size + '" height="' + size + '">' +
      '<defs><path id="' + id + 't" d="M' + (r - rt) + ' ' + r + ' A' + rt + ' ' + rt + ' 0 0 1 ' + (r + rt) + ' ' + r + '"/>' +
      '<path id="' + id + 'b" d="M' + (r - rt - fs * 0.72) + ' ' + r + ' A' + (rt + fs * 0.72) + ' ' + (rt + fs * 0.72) + ' 0 0 0 ' + (r + rt + fs * 0.72) + ' ' + r + '"/></defs>' +
      '<circle class="ap-edge" cx="' + r + '" cy="' + r + '" r="' + (r - 1) + '"/><circle class="ap-body" cx="' + r + '" cy="' + r + '" r="' + (r - size * 0.075) + '"/>' +
      '<circle class="ap-st" cx="' + r + '" cy="' + r + '" r="' + (r - size * 0.075 - 2.2) + '"/>' +
      (size >= 70 ? '<text class="ap-rim" style="font-size:' + fs.toFixed(1) + 'px"><textPath href="#' + id + 't" startOffset="50%" text-anchor="middle">' + top + '</textPath></text>' +
        '<text class="ap-rim" style="font-size:' + fs.toFixed(1) + 'px"><textPath href="#' + id + 'b" startOffset="50%" text-anchor="middle">' + bottom + '</textPath></text>' : '') +
      '<text class="ap-n" x="' + r + '" y="' + (r + size * (size >= 70 ? 0.15 : 0.16)) + '" style="font-size:' + (size * (size >= 70 ? 0.4 : 0.46)).toFixed(1) + 'px">' + (count ? count : '✓') + '</text></svg>';
  }
  // The season-over patch: a shield for a division title, a pennant-cut patch for a wild card, a plain woven label otherwise.
  function seasonPatch(v, rec, place, size) {
    var w = size, h = size * 1.12, lines, shape;
    if (v.kind === 'division') {
      shape = 'M' + w * 0.5 + ' 2 L' + (w - 3) + ' ' + h * 0.14 + ' V' + h * 0.52 + ' Q' + (w - 3) + ' ' + h * 0.84 + ' ' + w * 0.5 + ' ' + (h - 2) + ' Q3 ' + h * 0.84 + ' 3 ' + h * 0.52 + ' V' + h * 0.14 + ' Z';
      lines = [v.short.replace(' champions', '').toUpperCase(), 'CHAMPIONS', '2027'];
    } else if (v.kind === 'wild') {
      shape = 'M3 3 H' + (w - 3) + ' V' + h * 0.7 + ' L' + w * 0.5 + ' ' + (h - 3) + ' L3 ' + h * 0.7 + ' Z';
      lines = [v.short.replace(' wild card', '').toUpperCase(), 'WILD CARD', '2027'];
    } else {
      h = size * 0.76;
      shape = 'M3 3 H' + (w - 3) + ' V' + (h - 3) + ' H3 Z';
      lines = ['2027', rec[0] + '–' + rec[1], place.split(' ')[0].toUpperCase()];
    }
    var fs = size * 0.12, y0 = v.kind === 'out' ? h * 0.33 : h * 0.3;
    return '<svg class="spatch k-' + v.kind + '" viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h.toFixed(0) + '" role="img" aria-label="' + v.line + '">' +
      '<path class="sp-edge" d="' + shape + '"/><path class="sp-body" d="' + shape + '" transform="translate(' + w * 0.07 + ' ' + h * 0.07 + ') scale(.86)"/>' +
      '<path class="sp-st" d="' + shape + '" transform="translate(' + w * 0.1 + ' ' + h * 0.1 + ') scale(.8)"/>' +
      lines.map(function (l, i) {
        var want = i === 1 ? fs * 1.12 : fs * 0.86, f = Math.min(want, w * 0.7 / (l.length * 0.74 + 0.4));
        return '<text class="sp-t' + (i === 1 ? ' big' : '') + '" x="' + w / 2 + '" y="' + (y0 + i * fs * 1.45 + (i === 1 ? 2 : 0)).toFixed(1) + '" style="font-size:' + f.toFixed(1) + 'px">' + l + '</text>'; }).join('') + '</svg>';
  }

  return { theme: theme, apply: apply, readable: readable, number: number, name: name, piping: piping, last10: last10,
    alertPatch: alertPatch, seasonPatch: seasonPatch, DIG: DIG };
})();
