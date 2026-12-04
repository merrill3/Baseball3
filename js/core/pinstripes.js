// The pinstripes style's colors (M3 step 3.1 task 10, Session 48; the design: docs/look/jersey/fabric/, jersey B "the fabric
// is the season", Session 44, rewritten for the game). Home is the pinstriped home white: 162 pinstripes, one a game. This
// part is pure color math on B3.color (no DOM, so Node tests every team); the drawing is js/ui/home-pinstripes.js.
//
//   B3.pinstripes.theme(colors, scheme)  the style's tokens for a team's two colors in a scheme ('light' | 'dark'):
//     { tokens: { '--ps-cloth': '#faf9f5', ... }, checks: [{ what, fg, bg, ratio, need }], swap, win, loss, tonight, main }
//     (cached by colors and scheme). Tokens:
//       --ps-cloth            the cloth: home whites by day, a near-black tinted 10% by the first color at night
//       --ps-card, --ps-card-solid   the panels: 90% (93% at night) over the cloth, and the same color opaque (buttons)
//       --ps-ink, --ps-soft, --ps-accent, --ps-line   text, secondary text, links and the lettering color's text
//       --ps-pin, --ps-weft, --ps-mid   a game to come (a plain pinstripe), the band's cross threads, its center line
//       --ps-win, --ps-loss, --ps-tonight, --ps-halo, --ps-tonight-text, --ps-lit   the weave, tonight's thread, its glow and
//                             label, a sim's reach (basted)
//       --ps-go, --ps-go-ink, --ps-go-shadow, --ps-go-ring   Sim today and the alert patch
//       --ps-script-fill, --ps-script-line, --ps-script-shadow   the chest script
//       --ps-bar              the top bar on the cloth with two lines of piping under it (a gradient for the shared --bar-bg)
//       --ps-tabs             the phone's tab bar on the cloth with the piping over it (for the shared --ink)
//   B3.pinstripes.lastTen(recent, colors, scheme)  the bars of a team's last ten in its own inks: [{ win, len, color }]
//
// Every rule is Claude's default (Session 48), from the proposal's decisions 5-9 and 21 (docs/look/jersey/fabric/notes.md):
// - The cloth: a warm cream (#faf9f5) by day; at night the first color mixed 10% into a near-black.
// - Wins in the first color, losses in the second, each moved toward dark (day) or light (night) only until it stands 3:1 on
//   the cloth (WCAG's rule for graphics). When the first color can't stand on the cloth at all (under 1.5:1) the two swap, so
//   wins are never the faint ones.
// - The lettering color: the first color if it reads 3:1 on the cloth, else whichever reads better; the other is the trim.
// - Tonight's thread: the more saturated of the two colors, moved to 3:1 on the cloth; its label to 4.5:1.
// - Every text color is checked on a card with tonight's thread under it (the worst spot), on a card over the cloth, on the
//   solid card (the sim buttons) and on the cloth itself; the body ink aims for 7:1.
// - The pinstripes: the lettering color mixed into the cloth only until it stands 1.22:1 (1.3:1 at night); the weft 1.06:1,
//   so every team's cloth is equally faint.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const C = () => B3.color;

  const CREAM = [250, 249, 245], NIGHT = [15, 17, 20], INK0 = [20, 20, 22], WHITE = [255, 255, 255], BLACK = [0, 0, 0];
  const CARD_A = { light: 0.9, dark: 0.93 };

  const round = (c) => C().rgb(c).map((v) => Math.max(0, Math.min(255, Math.round(v))));
  const chroma = (c) => Math.max(c[0], c[1], c[2]) - Math.min(c[0], c[1], c[2]);
  // c moved toward black (on a light background) or white (on a dark one) until it stands `need`:1 on every color of `on`.
  function pull(c, on, need) {
    const goal = C().lum(on[0]) > 0.18 ? BLACK : WHITE;
    return C().toward(c, goal, on, need).c;
  }
  // The cloth's color moved toward c only until it stands `need`:1 against the cloth (a faint thread).
  function faint(fab, c, need) {
    let k = 0, out = round(fab);
    while (C().contrast(out, fab) < need && k < 1) { k = Math.min(1, k + 0.01); out = round(C().mix(fab, c, k)); }
    return out;
  }

  const cache = {};
  function theme(colors, scheme) {
    if (!colors || colors.length < 2) throw new Error('B3.pinstripes: a team needs two colors');
    scheme = scheme === 'dark' ? 'dark' : 'light';
    const key = colors[0] + colors[1] + scheme;
    if (cache[key]) return cache[key];
    colors = colors.map((c) => B3.color.hex(B3.color.soft(c))); // softer colors (the owner's note, Session 48)
    const B = C(), con = B.contrast, hex = B.hex, rgba = B.rgba, mix = B.mix;
    const dark = scheme === 'dark';
    const c0 = round(colors[0]), c1 = round(colors[1]);
    const fab = dark ? round(mix(NIGHT, c0, 0.1)) : CREAM.slice();
    const card = dark ? round(mix(fab, WHITE, 0.075)) : WHITE.slice(), cardA = CARD_A[scheme];
    const swap = con(c0, fab) < 1.5 && con(c1, fab) > con(c0, fab);
    const cw = swap ? c1 : c0, cl = swap ? c0 : c1;
    const main = con(c0, fab) >= 3 || con(c0, fab) >= con(c1, fab) ? c0 : c1, trim = main === c0 ? c1 : c0;
    const bright = chroma(c0) >= chroma(c1) ? c0 : c1;
    const win = pull(cw, [fab], 3), loss = pull(cl, [fab], 3), tonight = pull(bright, [fab], 3);
    // A card over the cloth, over tonight's thread (the worst spot for its text), and the solid card (the sim buttons).
    const cardOn = round(mix(fab, card, cardA)), cardWorst = round(mix(tonight, card, cardA));
    const pin = faint(fab, dark ? mix(c0, WHITE, 0.55) : main, dark ? 1.3 : 1.22);
    const weft = faint(fab, dark ? WHITE : main, 1.06);
    const surfaces = [cardOn, cardWorst, card, fab, pin];
    const text = (c, need) => pull(c, surfaces, need);
    const ink = text(dark ? mix(main, WHITE, 0.9) : mix(main, BLACK, 0.84), 7);
    const soft = text(mix(ink, fab, dark ? 0.34 : 0.4), 4.5);
    const accent = text(main, 4.5);
    const goInk = con(main, WHITE) >= con(main, INK0) ? WHITE.slice() : INK0.slice();
    const go = pull(main, [goInk], 4.5);
    const goEdge = Math.min(con(go, fab), con(go, cardOn));
    const tonightText = pull(tonight, [fab, pin], 4.5);
    const scriptLine = pull(main, [fab], 3), shadow = pull(trim, [fab], 1.6), goShadow = pull(trim, [fab], 1.3);
    const scriptFill = dark ? round(mix(fab, WHITE, 0.94)) : WHITE.slice();
    const line = dark ? 'rgba(255,255,255,0.14)' : rgba(main, 0.2);
    const tokens = {
      '--ps-cloth': hex(fab), '--ps-card': rgba(card, cardA), '--ps-card-solid': hex(card),
      '--ps-ink': hex(ink), '--ps-soft': hex(soft), '--ps-accent': hex(accent), '--ps-line': line,
      '--ps-pin': hex(pin), '--ps-weft': hex(weft), '--ps-mid': dark ? 'rgba(255,255,255,0.35)' : rgba(main, 0.45),
      '--ps-win': hex(win), '--ps-loss': hex(loss), '--ps-tonight': hex(tonight), '--ps-halo': rgba(tonight, dark ? 0.28 : 0.2),
      '--ps-tonight-text': hex(tonightText), '--ps-lit': rgba(tonight, 0.85),
      '--ps-go': hex(go), '--ps-go-ink': hex(goInk), '--ps-go-shadow': hex(goShadow), '--ps-go-ring': goEdge < 3 ? hex(accent) : 'transparent',
      '--ps-script-fill': hex(scriptFill), '--ps-script-line': hex(scriptLine), '--ps-script-shadow': hex(shadow),
      '--ps-bar': 'linear-gradient(to top, ' + hex(goShadow) + ' 0 1.5px, ' + hex(scriptLine) + ' 1.5px 3.5px, ' + hex(fab) + ' 3.5px)',
      '--ps-tabs': 'linear-gradient(to bottom, ' + hex(goShadow) + ' 0 1.5px, ' + hex(scriptLine) + ' 1.5px 3.5px, ' + hex(fab) + ' 3.5px)'
    };
    const checks = [];
    const add = (what, fg, bg, need) => checks.push({ what: what, fg: hex(fg), bg: hex(bg), ratio: con(fg, bg), need: need });
    const on = [['a card over tonight\'s thread', cardWorst], ['a card over the cloth', cardOn], ['the solid card', card], ['the cloth', fab], ['a pinstripe', pin]];
    for (const [where, bg] of on) {
      add('body text on ' + where, ink, bg, 4.5);
      add('small text on ' + where, soft, bg, 4.5);
      add('accent text on ' + where, accent, bg, 4.5);
    }
    add('Sim today\'s label and the alert patch', goInk, go, 4.5);
    add('Sim today\'s edge on the card (its fill, or its ring)', goEdge < 3 ? accent : go, cardOn, 3);
    add('tonight\'s label on the cloth', tonightText, fab, 4.5);
    add('tonight\'s label on a pinstripe', tonightText, pin, 4.5);
    add('a win\'s stripe on the cloth', win, fab, 3);
    add('a loss\'s stripe on the cloth', loss, fab, 3);
    add('tonight\'s thread on the cloth', tonight, fab, 3);
    add('the chest script\'s outline (large)', scriptLine, fab, 3);
    add('the top bar\'s and tabs\' text on the cloth', ink, fab, 4.5);
    add('the piping on the cloth', scriptLine, fab, 3);
    return (cache[key] = { tokens: tokens, checks: checks, swap: swap, win: hex(win), loss: hex(loss), tonight: hex(tonight), main: hex(main), scheme: scheme });
  }

  // A team's last ten in its own inks (the standings' swatch): each { win, len (runs, capped at 6), color }.
  function lastTen(recent, colors, scheme) {
    const th = theme(colors, scheme);
    return (recent || []).map((g) => {
      const win = g.rs > g.ra;
      return { win: win, len: Math.min(6, B3.look && B3.look.runs ? B3.look.runs(g) : Math.abs(g.rs - g.ra)), color: win ? th.win : th.loss };
    });
  }

  B3.pinstripes = Object.assign(B3.pinstripes || {}, { theme: theme, lastTen: lastTen });
})(typeof globalThis !== 'undefined' ? globalThis : this);
