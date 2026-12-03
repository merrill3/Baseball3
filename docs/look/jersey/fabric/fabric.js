// Session 44, jersey B (the fabric): the style's two parts that a Home style owns.
//  1. FABRIC.theme(team, scheme): the tokens (CSS custom properties) from the team's two colors, plus the contrast checks.
//  2. FABRIC.draw(svg, games, o): the fabric, one function taking the 162-game list (rs and ra null for games to come).
// Plus the chest script and the small marks (the swatch chip, the last-ten swatch). Mockup only: not the game's code.
var FABRIC = (function () {
  'use strict';
  var hex = LOOK.hex, css = LOOK.css, mix = LOOK.mix, con = LOOK.contrast, lum = LOOK.lum, WHITE = LOOK.WHITE, T = LOOK.TEAMS;
  var CREAM = [250, 249, 245], NIGHT = [15, 17, 20], INK0 = [20, 20, 22];
  var NS = 'http://www.w3.org/2000/svg';

  function chroma(c) { return Math.max(c[0], c[1], c[2]) - Math.min(c[0], c[1], c[2]); }
  // Move c toward black (on a light bg) or white (on a dark bg) until it stands `min`:1 against bg.
  function pull(c, bg, min) {
    var to = lum(bg) > 0.18 ? [0, 0, 0] : WHITE, t = 0, out = c;
    while (con(out, bg) < min && t < 1) { t += 0.01; out = mix(c, to, t); }
    return out;
  }
  function hx(c) { return '#' + c.map(function (v) { return ('0' + Math.round(Math.max(0, Math.min(255, v))).toString(16)).slice(-2); }).join(''); }

  // ---------- 1. The tokens ----------
  var cache = {};
  function theme(id, scheme) {
    var key = id + scheme; if (cache[key]) return cache[key];
    var dark = scheme === 'dark', t = T[id], c0 = hex(t.colors[0]), c1 = hex(t.colors[1]);
    // The cloth: home whites (a warm cream), or at night the dark alternate, a near-black tinted by the first color.
    var fab = dark ? mix(NIGHT, c0, 0.1) : CREAM;
    var card = dark ? mix(fab, WHITE, 0.075) : WHITE, cardA = dark ? 0.93 : 0.9;
    // Wins are woven in the first color and losses in the second, unless the first can't stand on the cloth at all
    // (contrast under 1.5: Salt Lake's white by day, Indianapolis's asphalt at night): then the two swap.
    var swap = con(c0, fab) < 1.5 && con(c1, fab) > con(c0, fab);
    var cw = swap ? c1 : c0, cl = swap ? c0 : c1;
    // The lettering color: the first color if it reads (3:1), else whichever reads better. The other is the trim.
    var main = con(c0, fab) >= 3 || con(c0, fab) >= con(c1, fab) ? c0 : c1, trim = main === c0 ? c1 : c0;
    // Tonight's stripe takes the brighter thread: the more saturated of the two colors.
    var bright = chroma(c0) >= chroma(c1) ? c0 : c1;
    var win = pull(cw, fab, 3), loss = pull(cl, fab, 3), tonight = pull(bright, fab, 3);
    var cardOn = mix(fab, card, cardA), cardWorst = mix(tonight, card, cardA); // a card over the cloth / over tonight's stripe
    function text(c, min) { return pull(pull(pull(c, cardOn, min), cardWorst, min), fab, min); }
    var ink = text(dark ? mix(main, WHITE, 0.9) : mix(main, [0, 0, 0], 0.84), 7);
    var soft = text(mix(ink, fab, dark ? 0.34 : 0.4), 4.5);
    var accent = text(main, 4.5);
    var goInk = con(main, WHITE) >= con(main, INK0) ? WHITE : INK0, go = pull(main, goInk, 4.5);
    var goRing = con(go, fab) < 3 ? css(accent) : 'transparent';
    var tonightText = pull(tonight, fab, 4.5);
    // The pinstripes and the band's weft: the lettering color mixed into the cloth only until it stands 1.22:1 (and
    // 1.07:1), so every team's cloth is equally faint (Las Vegas's pink would wash the page at a fixed opacity).
    function faint(c, min) { var k = 0, out = fab; while (con(out, fab) < min && k < 1) { k += 0.01; out = mix(fab, c, k); } return out; }
    var pinC = faint(dark ? mix(c0, WHITE, 0.55) : main, dark ? 1.3 : 1.22), weftC = faint(dark ? WHITE : main, 1.06);
    var scriptLine = pull(main, fab, 3), shadow = pull(trim, fab, 1.6);
    var v = {
      '--fabric': css(fab), '--card': css(card, cardA), '--card-solid': css(card),
      '--ink': css(ink), '--soft': css(soft), '--accent': css(accent), '--line': dark ? 'rgba(255,255,255,.14)' : css(main, 0.2),
      '--pin': css(pinC), '--weft': css(weftC),
      '--mid': dark ? 'rgba(255,255,255,.35)' : css(main, 0.45),
      '--win': css(win), '--loss': css(loss), '--tonight': css(tonight), '--tonight-halo': css(tonight, dark ? 0.28 : 0.2), '--tonight-text': css(tonightText),
      '--lit': css(tonight, 0.85),
      '--go': css(go), '--go-ink': css(goInk), '--go-shadow': css(pull(trim, fab, 1.3)), '--go-ring': goRing,
      '--script-fill': dark ? css(mix(fab, WHITE, 0.94)) : '#ffffff', '--script-line': css(scriptLine), '--script-shadow': css(shadow), '--swash': css(scriptLine),
      '--team0': t.colors[0], '--team1': t.colors[1], '--mine-row': css(main, dark ? 0.2 : 0.08),
      '--scrim': dark ? 'rgba(0,0,0,.6)' : css(mix(main, [0, 0, 0], 0.7), 0.42)
    };
    var checks = [
      ['Body text on a card', ink, cardWorst, 4.5], ['Body text on the cloth', ink, fab, 4.5],
      ['Small text (labels, months, tabs)', soft, cardWorst, 4.5], ['Small text on the cloth', soft, fab, 4.5],
      ['Accent text (links, the current tab)', accent, cardWorst, 4.5], ['Accent text on the cloth', accent, fab, 4.5],
      ['Sim today label on its button', goInk, go, 4.5], ['Tonight\'s label', tonightText, fab, 4.5],
      ['Win stripe on the cloth', win, fab, 3], ['Loss stripe on the cloth', loss, fab, 3], ['Tonight\'s stripe on the cloth', tonight, fab, 3],
      ['Chest script outline (large)', scriptLine, fab, 3]
    ].map(function (x) { return { k: x[0], fg: hx(x[1]), bg: hx(x[2]), ratio: con(x[1], x[2]), need: x[3] }; });
    var moved = function (a, b) { return hx(a) !== hx(b); };
    return (cache[key] = { vars: v, checks: checks, swap: swap, main: hx(main), win: hx(win), loss: hx(loss), tonight: hx(tonight),
      movedWin: moved(win, cw), movedLoss: moved(loss, cl), dark: dark });
  }
  function apply(th, el) { el = el || document.documentElement; Object.keys(th.vars).forEach(function (k) { el.style.setProperty(k, th.vars[k]); }); }

  // ---------- 2. The fabric ----------
  // svg: the <svg> to draw in (kept between calls, so a sim only adds what changed and tonight's stripe can slide).
  // games: the 162 games, { n, day, home, opp, rs, ra }, rs null for games to come.
  // o: { W, H: the svg's size; pad: side margin; mid: the band's y; run: px a run; cap: runs; base: px for any game;
  //      months: y of the month names (or 0); lit: [first, last] game index to light (a sim's reach); stop: index of the
  //      game a sim would stop after; grow: index from which bars weave in; busy: a sim is running (the shuttle shows);
  //      label: true to name tonight's stripe; titles: true for each played game's score on hover }
  function draw(svg, games, o) {
    var n = games.length, dx = (o.W - 2 * o.pad) / n, X = function (i) { return o.pad + (i + 0.5) * dx; };
    var played = 0; while (played < n && games[played].rs !== null) played++;
    var tonight = played < n ? played : -1, ext = o.base + o.cap * o.run, barW = Math.max(1.1, Math.min(4.6, dx * 0.6));
    var st = svg._fab;
    svg.setAttribute('width', o.W); svg.setAttribute('height', o.H); svg.setAttribute('viewBox', '0 0 ' + o.W + ' ' + o.H);
    if (!st || st.W !== o.W || st.H !== o.H || st.mid !== o.mid) {
      var s = '<g class="pins">';
      for (var i = 0; i < n; i++) s += '<line x1="' + X(i).toFixed(2) + '" y1="0" x2="' + X(i).toFixed(2) + '" y2="' + o.H + '"/>';
      s += '</g><g class="weft">';
      for (var y = o.mid - ext; y <= o.mid + ext; y += o.weft || 4) if (Math.abs(y - o.mid) > 1) s += '<line x1="' + o.pad + '" y1="' + y.toFixed(1) + '" x2="' + (o.W - o.pad) + '" y2="' + y.toFixed(1) + '"/>';
      s += '</g><line class="mid" x1="' + (o.pad - 4) + '" y1="' + o.mid + '" x2="' + (o.W - o.pad + 4) + '" y2="' + o.mid + '"/>';
      var mo = '';
      if (o.months) {
        mo += '<g class="months">'; var seen = {}, prevX = -99;
        games.forEach(function (g, i) {
          var m = LOOK.fmt(g.day, 'mon'); if (seen[m]) return; seen[m] = 1;
          var cnt = games.filter(function (x) { return LOOK.fmt(x.day, 'mon') === m; }).length;
          if (cnt * dx < 24 || X(i) - prevX < 28) return; prevX = X(i);
          mo += '<text x="' + (X(i) - dx / 2).toFixed(1) + '" y="' + o.months + '">' + m.toUpperCase() + '</text>';
        });
        mo += '</g>';
      }
      s += '<g class="lit"></g><g class="bars"></g><g class="stop"></g><g class="tonight"><line class="halo" y1="0" y2="' + o.H + '" x1="0" x2="0"/>' +
        '<line class="thread" y1="0" y2="' + o.H + '" x1="0" x2="0"/><path class="shuttle" d=""/><text class="tl" y="' + (o.mid - ext - 6) + '"></text></g>' +
        '<text class="endl" y="' + (o.mid - ext - 6) + '"></text>' + mo;
      svg.innerHTML = s;
      st = svg._fab = { W: o.W, H: o.H, mid: o.mid };
    }
    // Woven bars: up for a win, down for a loss, as long as the run margin (capped).
    var b = '';
    for (var k = 0; k < played; k++) {
      var g = games[k], w = g.rs > g.ra, m = Math.min(o.cap, Math.abs(g.rs - g.ra)), a = o.base + m * o.run, x = X(k).toFixed(2);
      b += '<line class="' + (w ? 'w' : 'l') + (o.grow !== undefined && o.grow !== null && k >= o.grow ? ' grow' : '') + '" x1="' + x + '" x2="' + x + '" y1="' + (w ? o.mid - a : o.mid) + '" y2="' + (w ? o.mid : o.mid + a) +
        '" stroke-width="' + barW.toFixed(2) + '">' + (o.titles ? '<title>Game ' + g.n + ' · ' + LOOK.fmt(g.day, 'short') + ' · ' + (w ? 'W ' : 'L ') + Math.max(g.rs, g.ra) + '-' + Math.min(g.rs, g.ra) + (g.home ? ' vs ' : ' at ') + T[g.opp].name + '</title>' : '') + '</line>';
    }
    svg.querySelector('.bars').innerHTML = b;
    // A sim's reach: the games it would play, basted across the band (temporary stitches), and the stripe it stops at.
    var l = '', sp = '';
    if (o.lit && tonight >= 0) {
      for (var j = o.lit[0]; j <= o.lit[1]; j++) l += '<line x1="' + X(j).toFixed(2) + '" x2="' + X(j).toFixed(2) + '" y1="' + (o.mid - ext * 0.42) + '" y2="' + (o.mid + ext * 0.42) + '" stroke-width="' + Math.max(1.2, barW * 0.8).toFixed(2) + '"/>';
    }
    var hasStop = o.stop !== undefined && o.stop !== null && o.stop >= 0, joinStop = false;
    if (hasStop) {
      var xs = X(o.stop), right = xs < o.W - 150;
      joinStop = o.label && tonight >= 0 && xs - X(tonight) < 170; // close to tonight's label: said there instead
      sp = '<line x1="' + xs + '" x2="' + xs + '" y1="0" y2="' + o.H + '"/>' + (joinStop ? '' : '<text class="sl" x="' + (xs + (right ? 5 : -5)) + '" y="' + (o.mid - ext - 6) +
        '" text-anchor="' + (right ? 'start' : 'end') + '">stops after game ' + games[o.stop].n + '</text>');
    }
    svg.querySelector('.lit').innerHTML = l; svg.querySelector('.stop').innerHTML = sp;
    // Tonight's stripe: one bright thread from the top of the page to the bottom. It slides (CSS transition) when the sim moves it.
    var tg = svg.querySelector('.tonight'), tl = svg.querySelector('.tl'), endl = svg.querySelector('.endl');
    if (tonight >= 0) {
      var xt = X(tonight); tg.style.display = ''; tg.style.transform = 'translateX(' + xt.toFixed(2) + 'px)';
      var room = xt < o.W - (joinStop ? 230 : 130);
      tl.setAttribute('x', room ? 5 : -5); tl.setAttribute('text-anchor', room ? 'start' : 'end');
      tl.textContent = o.label ? (played === 0 ? 'Opening Day · game 1' : (o.offday ? 'Next · game ' : 'Tonight · game ') + (played + 1)) + (joinStop ? ' → stops after ' + games[o.stop].n : '') : '';
      svg.querySelector('.shuttle').setAttribute('d', o.busy ? 'M0 ' + (o.mid - 11) + ' C 4 ' + (o.mid - 5) + ', 4 ' + (o.mid + 5) + ', 0 ' + (o.mid + 11) + ' C -4 ' + (o.mid + 5) + ', -4 ' + (o.mid - 5) + ', 0 ' + (o.mid - 11) + ' Z' : '');
      endl.textContent = '';
    } else {
      tg.style.display = 'none';
      endl.setAttribute('x', o.W - o.pad); endl.setAttribute('text-anchor', 'end'); endl.textContent = o.label ? 'All 162 woven' : '';
    }
    svg.classList.toggle('busy', !!o.busy);
  }

  // ---------- The chest script: the team name, italic, white with an outline and a drop shadow, a swash under it ----------
  function script(svg, name, o) {
    svg.setAttribute('viewBox', '0 0 ' + o.W + ' ' + o.H); svg.setAttribute('width', o.W); svg.setAttribute('height', o.H);
    svg.innerHTML = '<path class="swash"/><text class="script-t">' + name + '</text>';
    var t = svg.querySelector('text'), size = o.size; t.setAttribute('font-size', size);
    var len = t.getComputedTextLength(), max = o.W - 2 * o.pad - size * 0.3;
    if (len > max) { size = size * max / len; t.setAttribute('font-size', size.toFixed(1)); len = t.getComputedTextLength(); }
    var x = o.align === 'left' ? o.pad + size * 0.04 : (o.W - len) / 2, y = o.base || o.H * 0.66, s = size / 70;
    t.setAttribute('x', x.toFixed(1)); t.setAttribute('y', y.toFixed(1)); t.setAttribute('stroke-width', (3 * s).toFixed(2));
    var L = x + len * 0.03, R = x + len * 0.97, W = R - L, Y = y + 5 * s;
    svg.querySelector('.swash').setAttribute('d', 'M' + L + ' ' + (Y + 2 * s) + ' C ' + (L + W * 0.3) + ' ' + (Y + 18 * s) + ', ' + (L + W * 0.72) + ' ' + (Y + 15 * s) + ', ' + (R + 8 * s) + ' ' + (Y - 2 * s) +
      ' C ' + (R + 15 * s) + ' ' + (Y - 6 * s) + ', ' + (R + 20 * s) + ' ' + (Y - 1 * s) + ', ' + (R + 12 * s) + ' ' + (Y + 3 * s) +
      ' C ' + (L + W * 0.72) + ' ' + (Y + 25 * s) + ', ' + (L + W * 0.3) + ' ' + (Y + 27 * s) + ', ' + (L - 7 * s) + ' ' + (Y + 8 * s) + ' Z');
  }

  // ---------- Small marks ----------
  // A team is named with a swatch of its jersey: a square in its first color with two pinstripes of its second.
  function chip(id) { var c = T[id].colors; return '<i class="chip" style="--a:' + c[0] + ';--b:' + c[1] + '"></i>'; }
  // A team's last ten games as a swatch of its own fabric (its own inks, up for a win, down for a loss).
  function swatch(id, last, scheme) {
    var th = theme(id, scheme), s = '<svg class="sw" viewBox="0 0 40 18" width="40" height="18" aria-label="Last ten: ' +
      last.filter(function (g) { return g.rs > g.ra; }).length + '-' + last.filter(function (g) { return g.rs < g.ra; }).length + '">';
    last.forEach(function (g, i) {
      var w = g.rs > g.ra, a = 1.5 + Math.min(6, Math.abs(g.rs - g.ra)) * 1.2, x = 2.2 + i * 4;
      s += '<line x1="' + x + '" x2="' + x + '" y1="' + (w ? 9 - a : 9) + '" y2="' + (w ? 9 : 9 + a) + '" stroke="' + (w ? th.win : th.loss) + '" stroke-width="2.2"/>';
    });
    return s + '<line x1="0" x2="40" y1="9" y2="9" class="swm"/></svg>';
  }

  return { theme: theme, apply: apply, draw: draw, script: script, chip: chip, swatch: swatch, pull: pull, hx: hx, NS: NS };
})();
