// Home in jersey A's style, "the back" (M3 step 3.1 task 11, Session 48; the design: docs/look/jersey/back/, Session 44,
// rewritten for the game). Home is the back of your team's jersey: the nickname arched across the shoulders and today's game
// as the number, drawn as block athletic numerals and sewn (a fill in one team color over an outline in the other, a running
// stitch inside each edge, a faint twill). The seismograph is the piping down the side seam: one stitch a game, a win's
// reaching into the jersey and a loss's out of it, as long as the run margin. The style changes only tokens, drawings and the
// arrangement; Home's content is B3.home.content's and the sims are B3.homeSim's. The colors: B3.jersey.theme (js/core).
//
//   B3.jersey.number(text, o)        the twill number as an <svg> string: o = { h, w (px at most), done (the stitching
//                                    closed), cls, label, x, y }
//   B3.jersey.piping(games, o)       the side seam as an <svg> string: games = content.games; o = { len, cross, cord (the
//                                    cord's place across), run (px a run), cap (runs), pad, ahead ([fromDay, toDay]: lit),
//                                    grow (the first game index to stitch in), months ('tick' | 'label'), labelGap, left
//                                    (room for the labels), across (true: horizontal, wins up), titles, name(id) }
//   B3.jersey.name(text, o), .alertPatch(count, size), .seasonPatch(content, size), .last10(recent)
//
// Claude's defaults (Session 48): the proposal's 19 decisions are built except those that would change the shared shell or
// popup (listed in the report): its own Sim to a date quick picks and date list, the desktop's tabs in a band of their own
// (the shared top bar wears the band through its tokens instead), tab icons, a light/dark switch. Added for the game: the
// record on a woven label (the left shoulder on phones, the left sleeve on desktops), since the top bar shows the place on
// Home; the sims' small lines are shortened on phones ("22 games") and Sim today names the game it plays. Phones and
// tablets under 900 px wear the phone's layout; desktops from 900 px the hung jersey (the division and news beside it from
// 1180 px, under it below).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const J = B3.jersey;
  const mm = (q) => !!(root.matchMedia && root.matchMedia(q).matches);
  const desk = () => mm('(min-width: 900px)');
  const r1 = (v) => Math.round(v * 10) / 10, r2 = (v) => Math.round(v * 100) / 100;
  const esc = (s) => String(s).replace(/[&<>"]/g, (ch) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[ch]);
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's');
  const YEAR = B3.calendar.OPENING.y;
  let uid = 0;

  // ---- The style's tokens (cached per team and scheme) ----
  let themed = null;
  function setTheme(colors) {
    const sc = B3.look.scheme(), key = colors.join(',') + sc;
    if (!themed || themed.key !== key) themed = { key: key, t: J.theme(colors, sc) };
    B3.look.setTokens(themed.t.tokens);
  }

  // ---- The twill number ----
  const OL = 5.4, KEY = 2.4, GAP = 2;
  function number(text, o) {
    o = o || {};
    const lay = J.layout(text), pad = OL + KEY + 1;
    const W = lay.w + 2 * pad, H = 100 + 2 * pad;
    const s = Math.min((o.h || 200) / H, (o.w || 1e4) / W);
    const id = 'jyn' + (++uid);
    const i = 1.8 / s, b = 1.15 / s, tw = r2(2.6 / s);       // the stitch's inset and width, the weave, in screen px
    const dash = o.done ? '' : ' stroke-dasharray="' + r2(2.7 / s) + ' ' + r2(1.8 / s) + '"';
    const use = (cls, w, extra) => '<use href="#' + id + '" class="' + cls + '"' + (w ? ' stroke-width="' + r2(w) + '"' : '') + (extra || '') + '/>';
    return '<svg class="jy-twill' + (o.cls ? ' ' + o.cls : '') + '"' + (o.x !== undefined ? ' x="' + r1(o.x) + '" y="' + r1(o.y) + '"' : '') +
      ' viewBox="' + r2(-pad) + ' ' + r2(-pad) + ' ' + r2(W) + ' ' + r2(H) + '" width="' + Math.round(W * s) + '" height="' + Math.round(H * s) + '"' +
      (o.label === '' ? ' aria-hidden="true"' : ' role="img" aria-label="' + esc(o.label || 'Number ' + text) + '"') + '>' +
      '<defs><path id="' + id + '" d="' + lay.d + '" fill-rule="evenodd" clip-rule="evenodd"/>' +
      '<clipPath id="' + id + 'c"><use href="#' + id + '"/></clipPath>' +
      '<pattern id="' + id + 'p" width="' + tw + '" height="' + tw + '" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
      '<rect class="tn-twa" width="' + r2(tw / 2) + '" height="' + tw + '"/><rect class="tn-twb" x="' + r2(tw / 2) + '" width="' + r2(tw / 2) + '" height="' + tw + '"/></pattern></defs>' +
      use('tn-key', 2 * (OL + KEY)) + use('tn-trim', 2 * OL) + use('tn-st tn-trim-st', 2 * (OL - i), dash) + use('tn-trim', 2 * (OL - i - b)) +
      use('tn-gap', 2 * GAP) + use('tn-fill') + '<use href="#' + id + '" class="tn-tw" fill="url(#' + id + 'p)"/>' +
      '<g clip-path="url(#' + id + 'c)">' + use('tn-st tn-fill-st', 2 * (i + b), dash) + use('tn-fill-cv', 2 * i) + '</g></svg>';
  }

  // ---- The name across the shoulders: the nickname in capitals, arched, shrunk to fit long names ----
  function name(text, o) {
    const W = o.w, H = o.h, lift = o.lift, id = 'jym' + (++uid), up = String(text).toUpperCase();
    const size = Math.min(o.size, W * 0.92 * 0.92 / (up.length * 0.84 + 0.6)), y0 = H - 6;
    return '<svg class="jy-name" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" aria-hidden="true"><defs><path id="' + id + '" d="M' + r1(W * 0.04) + ' ' + y0 +
      ' Q' + W / 2 + ' ' + (y0 - 2 * lift) + ' ' + r1(W * 0.96) + ' ' + y0 + '"/></defs><text class="jy-name-t" style="font-size:' + r1(size) + 'px">' +
      '<textPath href="#' + id + '" startOffset="50%" text-anchor="middle">' + esc(up) + '</textPath></text></svg>';
  }
  function collar(w) {
    const d = 'M3 2Q' + w / 2 + ' 20 ' + (w - 3) + ' 2';
    return '<svg class="jy-collar" width="' + w + '" height="16" viewBox="0 0 ' + w + ' 16" aria-hidden="true"><path class="jy-trimband" d="' + d + '" style="stroke-width:6"/><path class="jy-trimst" d="' + d + '"/></svg>';
  }

  // ---- The piping: the seismograph as the side seam ----
  function piping(games, o) {
    const N = games.length, len = o.len, pad = o.pad || 6, run = o.run || 1.5, cap = o.cap || 10, cx = o.cord, across = !!o.across;
    const lv = B3.look.graph() === 'over' ? B3.look.level(games) : null;
    const step = (len - 2 * pad) / Math.max(1, N - 1), at = (i) => pad + i * step;
    const xy = (a, b) => across ? [r1(a), r1(cx - b)] : [r1(cx + b), r1(a)];
    const line = (cls, a1, b1, a2, b2, extra, inner) => {
      const p = xy(a1, b1), q = xy(a2, b2);
      return '<line class="' + cls + '" x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '"' + (extra || '') + (inner ? '>' + inner + '</line>' : '/>');
    };
    let next = -1, w = 0, l = 0;
    for (let i = 0; i < N; i++) { const g = games[i]; if (g.rs === null || g.rs === undefined) { if (next < 0) next = i; } else if (g.rs > g.ra) w++; else l++; }
    const left = o.left || 0;
    const vw = across ? len : o.cross + left, vh = across ? o.cross : len;
    let s = '<svg class="jy-piping ' + (across ? 'pp-h' : 'pp-v') + (o.cls ? ' ' + o.cls : '') + '" viewBox="' + (across ? 0 : -left) + ' 0 ' + r1(vw) + ' ' + r1(vh) + '" width="' + r1(vw) +
      '" height="' + r1(vh) + '" role="img" aria-label="Your season: ' + plural(w, 'win') + ' and ' + plural(l, 'loss', 'losses') + ', one stitch a game">';
    s += line('pp-cord', 0, 0, len, 0) + line('pp-cord-st', 0, 0, len, 0);
    let last = 0;
    for (let i = 0; i < N; i++) {
      const m = B3.calendar.date(games[i].day).m;
      if (i > 0 && m !== last) {
        s += line('pp-mt', at(i - 0.5), -5, at(i - 0.5), 5);
        if (o.months === 'label') {
          const y = Math.max(at(i), o.labelMin || 0) + 4;
          s += '<text class="pp-ml" x="' + r1(cx - o.labelGap) + '" y="' + r1(y) + '">' + B3.calendar.MONTHS[m - 1].slice(0, 3) + '</text>';
        }
      }
      last = m;
    }
    const ah = o.ahead;
    let litA = -1, litB = -1;
    for (let i = 0; i < N; i++) {
      const g = games[i], a = at(i);
      if (g.rs !== null && g.rs !== undefined) {
        const win = g.rs > g.ra, d = lv ? lv.v[i] : 0; // games over .500 (Session 48b): the stitch is the record after it
        const reach = 1.6 + (lv ? Math.abs(d) / lv.top * cap : Math.min(cap, B3.look.runs(g))) * run, sg = (lv ? d > 0 || (d === 0 && win) : win) ? 1 : -1;
        const nw = o.grow !== undefined && o.grow !== null && i >= o.grow;
        const tip = o.titles ? '<title>Game ' + g.n + ', ' + B3.calendar.label(g.day) + ': ' + (win ? 'won ' : 'lost ') + g.rs + '-' + g.ra + (g.home ? ' vs ' : ' at ') + esc(o.name ? o.name(g.opp) : g.opp) + '</title>' : '';
        s += line((sg > 0 ? 'pp-w' : 'pp-l') + (nw ? ' pp-new' : ''), a, sg * 1.4, a, sg * (1.4 + reach), '', tip);
      } else {
        const lit = ah && g.day >= ah[0] && g.day <= ah[1];
        if (lit) { if (litA < 0) litA = i; litB = i; }
        const p = xy(a, lit ? 4 : 3);
        s += '<circle class="' + (lit ? 'pp-lit' : 'pp-dot') + '" cx="' + p[0] + '" cy="' + p[1] + '" r="' + (lit ? 1.5 : 0.95) + '"/>';
      }
    }
    if (litA >= 0) {
      s += line('pp-band', at(litA), 9, at(litB), 9) + line('pp-band', at(litA), 6, at(litA), 12) + line('pp-band', at(litB), 6, at(litB), 12);
    }
    if (next >= 0 && o.arrow !== false) {
      const a = at(next), p = xy(a, 3), q = xy(a - 5, 11), r = xy(a + 5, 11);
      s += '<path class="pp-arrow" d="M' + p[0] + ' ' + p[1] + 'L' + q[0] + ' ' + q[1] + 'L' + r[0] + ' ' + r[1] + 'Z"/>';
    } else if (next < 0) s += line('pp-end', at(N - 1) + 5, -6, at(N - 1) + 5, 6);
    return s + '</svg>';
  }

  // A team's last ten as a tiny piping (the standings): wins up, losses down.
  function last10(recent) {
    let s = '<svg class="jy-l10" viewBox="0 0 52 18" width="52" height="18" aria-hidden="true"><line class="pp-cord" x1="0" y1="9" x2="52" y2="9" style="stroke-width:1.4"/>';
    recent.forEach((g, i) => {
      const win = g.rs > g.ra, a = 2 + Math.min(6, B3.look.runs(g)) * 0.95, x = r1(3 + (i + 10 - recent.length) * 5.1);
      s += '<line class="' + (win ? 'pp-w' : 'pp-l') + '" x1="' + x + '" y1="' + (win ? 8 : 10) + '" x2="' + x + '" y2="' + r1(win ? 8 - a : 10 + a) + '"/>';
    });
    return s + '</svg>';
  }

  // ---- Patches ----
  // The round sleeve patch: the alert count (words around the rim when it is big enough); no alerts: an unsewn check.
  function alertPatch(count, size) {
    const r = size / 2, id = 'jya' + (++uid), fs = Math.max(8.5, size * 0.115), rim = size >= 70;
    const rt = r - fs * 0.95 - 3, rb = rt + fs * 0.72;
    const top = count ? (count === 1 ? 'ALERT' : 'ALERTS') : 'NO ALERTS';
    let s = '<svg class="jy-apatch' + (count ? '' : ' clear') + '" viewBox="0 0 ' + size + ' ' + size + '" width="' + size + '" height="' + size + '" aria-hidden="true">';
    if (rim) s += '<defs><path id="' + id + 't" d="M' + r1(r - rt) + ' ' + r + 'A' + r1(rt) + ' ' + r1(rt) + ' 0 0 1 ' + r1(r + rt) + ' ' + r + '"/>' +
      '<path id="' + id + 'b" d="M' + r1(r - rb) + ' ' + r + 'A' + r1(rb) + ' ' + r1(rb) + ' 0 0 0 ' + r1(r + rb) + ' ' + r + '"/></defs>';
    s += '<circle class="ap-edge" cx="' + r + '" cy="' + r + '" r="' + (r - 1) + '"/><circle class="ap-body" cx="' + r + '" cy="' + r + '" r="' + r1(r - size * 0.075) + '"/>' +
      '<circle class="ap-st" cx="' + r + '" cy="' + r + '" r="' + r1(r - size * 0.075 - 2.4) + '"/>';
    if (rim) s += '<text class="ap-rim" style="font-size:' + r1(fs) + 'px"><textPath href="#' + id + 't" startOffset="50%" text-anchor="middle">' + top + '</textPath></text>' +
      '<text class="ap-rim" style="font-size:' + r1(fs) + 'px"><textPath href="#' + id + 'b" startOffset="50%" text-anchor="middle">MANAGE TEAM</textPath></text>';
    const big = count > 99 ? 0.3 : count > 9 ? 0.36 : 0.44;
    s += '<text class="ap-n" x="' + r + '" y="' + r1(r + size * (rim ? 0.14 : 0.16)) + '" style="font-size:' + r1(size * (rim ? big * 0.9 : big)) + 'px">' + (count ? count : '✓') + '</text>';
    return s + '</svg>';
  }
  // The season's patch: a shield for a division title, a pennant-cut patch for a wild card, a plain woven label otherwise.
  function shortDiv(div) {
    const w = div.split(' ');
    return w.slice(0, -1).map((x) => x[0]).join('') + ' ' + w[w.length - 1];
  }
  function seasonPatch(c, size) {
    const v = c.verdict || { kind: 'missed' };
    let w = size, h = size * 1.12, shape, lines;
    if (v.kind === 'division') {
      shape = 'M' + w / 2 + ' 2L' + (w - 3) + ' ' + r1(h * 0.14) + 'V' + r1(h * 0.52) + 'Q' + (w - 3) + ' ' + r1(h * 0.84) + ' ' + w / 2 + ' ' + r1(h - 2) + 'Q3 ' + r1(h * 0.84) + ' 3 ' + r1(h * 0.52) + 'V' + r1(h * 0.14) + 'Z';
      lines = [shortDiv(c.place.division).toUpperCase(), 'CHAMPIONS', String(YEAR)];
    } else if (v.kind === 'wild') {
      shape = 'M3 3H' + (w - 3) + 'V' + r1(h * 0.7) + 'L' + w / 2 + ' ' + r1(h - 3) + 'L3 ' + r1(h * 0.7) + 'Z';
      lines = [B3.home.ord(v.seed || 1).toUpperCase(), 'WILD CARD', String(YEAR)];
    } else {
      h = size * 0.76;
      shape = 'M3 3H' + (w - 3) + 'V' + r1(h - 3) + 'H3Z';
      lines = [String(YEAR), c.record.W + '–' + c.record.L, c.place.ord.toUpperCase()];
    }
    const fs = size * 0.12, y0 = v.kind === 'missed' ? h * 0.33 : h * 0.3;
    return '<svg class="jy-spatch k-' + v.kind + '" viewBox="0 0 ' + w + ' ' + r1(h) + '" width="' + w + '" height="' + Math.round(h) + '" aria-hidden="true">' +
      '<path class="sp-edge" d="' + shape + '"/><path class="sp-body" d="' + shape + '" transform="translate(' + r1(w * 0.07) + ' ' + r1(h * 0.07) + ') scale(.86)"/>' +
      '<path class="sp-st" d="' + shape + '" transform="translate(' + r1(w * 0.1) + ' ' + r1(h * 0.1) + ') scale(.8)"/>' +
      lines.map((t, i) => {
        const want = i === 1 ? fs * 1.12 : fs * 0.86, f = Math.min(want, w * 0.7 / (t.length * 0.74 + 0.4));
        return '<text class="sp-t' + (i === 1 ? ' big' : '') + '" x="' + w / 2 + '" y="' + r1(y0 + i * fs * 1.45 + (i === 1 ? 2 : 0)) + '" style="font-size:' + r1(f) + 'px">' + esc(t) + '</text>';
      }).join('') + '</svg>';
  }

  // ---- Home ----
  const chip = (colors) => '<i class="jy-chip" aria-hidden="true" style="--c0:' + colors[0] + ';--c1:' + colors[1] + '"></i>';
  // The desktop's jersey: the back of a short-sleeved jersey on the clubhouse wall (740 x 716), the piping down its left seam.
  const JW = 740, JH = 716, SEAM = 112, ARM = 176, HEM = 686;
  const BODY = 'M292 12Q370 36 448 12L622 38L728 112L674 196L628 ' + ARM + 'V' + HEM + 'Q370 712 ' + SEAM + ' ' + HEM + 'V' + ARM + 'L66 196L12 112L118 38Z';
  function cutTrim() {
    return '<svg class="jy-trim" width="' + JW + '" height="' + JH + '" viewBox="0 0 ' + JW + ' ' + JH + '" aria-hidden="true">' +
      '<path class="jy-trimband" d="M292 12Q370 36 448 12"/><path class="jy-trimst" d="M292 12Q370 36 448 12"/>' +
      '<path class="jy-seam" d="M622 38Q610 108 628 ' + ARM + '"/><path class="jy-seam" d="M118 38Q130 108 ' + SEAM + ' ' + ARM + '"/>' +
      '<path class="jy-trimband" d="M728 112L674 196" style="stroke-width:9"/><path class="jy-trimst" d="M725 118L677 192"/>' +
      '<path class="jy-trimband" d="M12 112L66 196" style="stroke-width:9"/><path class="jy-trimst" d="M15 118L63 192"/>' +
      '<line class="jy-trimband" x1="628" y1="' + ARM + '" x2="628" y2="' + HEM + '" style="stroke-width:3.2"/><line class="jy-trimst" x1="628" y1="' + ARM + '" x2="628" y2="' + HEM + '"/>' +
      '<path class="jy-seam" d="M' + SEAM + ' ' + (HEM - 12) + 'Q370 ' + (JH - 12) + ' 628 ' + (HEM - 12) + '"/></svg>';
  }

  let H = null;        // the Home on screen: { root, c, wide, lane, reach, games, opts }
  let lastNum = null;  // the number last drawn (a sim presses each new one)

  function home(view, ctx) {
    const c = ctx.content, sim = ctx.sim || {}, L = ctx.league;
    const wide = desk();
    setTheme(c.team.colors);
    const teamOf = (id) => L.byId(id);
    const me = teamOf(c.team.id);
    const g = c.today.game, kind = c.today.kind, over = kind === 'over', done = c.left === 0;
    const running = !!sim.running;
    const press = running && lastNum !== null && lastNum !== c.number;
    lastNum = c.number;

    // The number and what it means.
    const numSvg = number(c.number, { h: wide ? 290 : 212, w: wide ? 430 : Math.min(340, (root.innerWidth || 390) - 70), done: done,
      cls: (ctx.fresh ? 'jy-sewing' : '') + (press ? ' jy-press' : ''),
      label: over || done ? 'Game ' + c.number + ' of 162: the season\'s games are done' : 'Game ' + c.number + ' of 162' + (kind === 'game' ? ', today' : ', the next') });
    let today;
    if (over) {
      const lastG = c.games[c.games.length - 1];
      today = '<p class="jy-cap">Final · game 162 was ' + B3.calendar.label(lastG.day) + '</p><div class="jy-final">' + seasonPatch(c, wide ? 104 : 84) +
        '<div class="jy-final-t"><p class="jy-verdict">' + esc(c.verdict ? c.verdict.text : 'The regular season is over') + '</p>' +
        '<p class="jy-sub">' + c.record.W + '–' + c.record.L + ', ' + esc(c.place.text) + '. The postseason comes in M5.</p></div></div>';
    } else if (g) {
      const opp = teamOf(g.opp);
      const cap = running ? 'Simulating · ' + c.dateShort
        : kind === 'game' ? (c.day === 0 ? 'Opening Day · ' : g.n === 162 ? 'The last day · ' : '') + 'Game ' + g.n + (wide || (c.day !== 0 && g.n !== 162) ? ' of 162' : '') + ' · ' + (wide ? c.date : c.dateShort) + ' · ' + g.time
          : (kind === 'break' ? 'All-Star break' : 'Off today') + ' · game ' + g.n + ' is ' + g.dateLabel + ', ' + g.time;
      const match = g.home ? chip(opp.colors) + esc(opp.name) + ' at ' + chip(me.colors) + esc(me.name) : chip(me.colors) + esc(me.name) + ' at ' + chip(opp.colors) + esc(opp.name);
      const sub = running ? sim.done + ' of ' + plural(sim.total || 0, 'game') + (sim.stopping ? ' · stopping after this day' : '')
        : esc(g.park) + ' · game ' + g.series.game + ' of ' + g.series.of + ' · ' + esc(opp.name) + ' ' + g.oppRecord;
      today = '<p class="jy-cap">' + esc(cap) + '</p><h2 class="jy-match">' + match + '</h2><p class="jy-sub">' + sub + '</p>' + (wide ? '<p class="jy-reach"></p>' : '');
    } else {
      today = '<p class="jy-cap">' + esc(running ? 'Simulating · ' + c.dateShort : c.dateShort) + '</p><h2 class="jy-match">' + esc(c.today.text) + '</h2><p class="jy-sub">' + esc(c.place.text) + '</p>';
    }

    // The sleeve patch, the record's label, the name.
    const al = c.alerts;
    const patch = '<a class="jy-sleeve" href="#/manage" data-act="alerts" aria-label="' + (al ? plural(al, 'alert') : 'No alerts') + ': Manage Team">' + alertPatch(al, wide ? 92 : 54) +
      (wide ? '' : '<span class="jy-sleeve-lbl">' + (al ? plural(al, 'alert') : 'No alerts') + ' ›</span>') + '</a>';
    const tag = '<div class="jy-tag"><span class="jy-tag-k">Record</span><span class="jy-rec">' + c.record.W + '-' + c.record.L + '</span></div>';
    const nm = name(c.team.name, wide ? { w: 400, h: 74, lift: 24, size: 44 } : { w: 220, h: 56, lift: 15, size: 30 });

    // News and the division.
    const news = c.news.slice(0, wide ? 4 : 3);
    const newsHtml = '<section class="jy-panel jy-news"><h2 class="jy-h">Around the league</h2>' + (news.length ? '<ul>' + news.map((n) => {
      const t = n.team && teamOf(n.team);
      return '<li' + (ctx.fresh ? ' class="fresh"' : '') + '>' + (t ? chip(t.colors) : '<i class="jy-chip jy-chip-none" aria-hidden="true"></i>') + '<span>' + (B3.lib.newsHref(n) ? '<a class="news-a" href="' + esc(B3.lib.newsHref(n)) + '">' + esc(n.text) + '</a>' : esc(n.text)) + '</span></li>';
    }).join('') + '</ul>' : '<p class="jy-quiet">Quiet around the league.</p>') + '</section>';
    const standHtml = '<section class="jy-panel jy-stand"><h2 class="jy-h">' + esc(c.place.division) + '<a class="jy-more" href="#/library/standings">Full standings ›</a></h2>' +
      '<table><thead><tr><th scope="col">Team</th><th scope="col">W-L</th><th scope="col">GB</th><th scope="col" class="l10">Last 10</th></tr></thead><tbody>' +
      c.division.map((r) => '<tr' + (r.me ? ' class="me"' : '') + '><th scope="row">' + chip(teamOf(r.id).colors) + esc(r.name) + '</th><td>' + r.W + '-' + r.L + '</td><td>' + r.gb +
        '</td><td class="l10" title="' + r.last10 + '">' + last10(r.recent) + '</td></tr>').join('') + '</tbody></table></section>';

    const back = '<div class="jy-back">' + (wide ? '' : collar(150)) + '<div class="jy-shoulders">' + nm + (wide ? '' : tag + patch) + '</div>' +
      '<div class="jy-num">' + numSvg + '</div>' + today + '<div class="jy-sims-slot"></div></div>';
    let html;
    if (wide) {
      const key = '<section class="jy-panel jy-key"><h2 class="jy-h">The side seam</h2><div class="jy-key-row">' +
        '<svg width="64" height="52" viewBox="6 -2 44 44" aria-hidden="true" class="jy-piping-key"><line class="pp-cord" x1="24" y1="0" x2="24" y2="40"/><line class="pp-cord-st" x1="24" y1="0" x2="24" y2="40"/>' +
        '<line class="pp-w" x1="25.4" y1="6" x2="44" y2="6"/><line class="pp-w" x1="25.4" y1="11" x2="31" y2="11"/><line class="pp-l" x1="22.6" y1="16" x2="10" y2="16"/>' +
        '<line class="pp-w" x1="25.4" y1="21" x2="36" y2="21"/><path class="pp-arrow" d="M27 28L35 23V33Z"/><circle class="pp-dot" cx="27" cy="34" r="1"/><circle class="pp-dot" cx="27" cy="38" r="1"/></svg>' +
        '<p>One stitch a game, game 1 at the top. A win reaches into the jersey, a loss out of it, as long as the run margin. ' +
        (done ? 'All ' + c.played + ' are sewn.' : c.played + ' sewn, ' + c.left + ' to come; the arrow is ' + (kind === 'game' ? 'tonight' : 'the next game') + '.') + '</p></div></section>';
      html = '<div class="jy-home jy-desk"><div class="jy-jersey"><svg class="jy-cut" width="' + JW + '" height="' + JH + '" viewBox="0 0 ' + JW + ' ' + JH + '" aria-hidden="true"><path d="' + BODY + '"/></svg>' +
        '<div class="jy-cloth" style="clip-path:path(\'' + BODY + '\')">' + back + tag + patch + '</div>' + cutTrim() + '<div class="jy-lane"></div></div>' +
        '<div class="jy-side">' + standHtml + newsHtml + key + '</div></div>';
    } else {
      html = '<div class="jy-home jy-phone"><div class="jy-lane"></div>' + back + newsHtml + standHtml + '</div>';
    }
    view.innerHTML = html;
    const rootEl = view.firstChild;
    rootEl.dataset.number = String(c.number);

    // The shared sims, their small lines in this style's words.
    const sims = ctx.sims('jy-sims');
    const R = c.reach;
    for (const b of sims.querySelectorAll('[data-sim]')) {
      const k = b.dataset.sim, r = R[k], sm = b.querySelector('small');
      if (!sm || !r) continue;
      if (k === 'today') sm.textContent = kind === 'game' ? 'game ' + c.number : g ? 'through game ' + g.n : plural(r.games, 'game');
      else sm.textContent = (wide && r.lastLabel ? 'through ' + r.lastLabel + ' · ' : '') + plural(r.games, 'game');
    }
    rootEl.querySelector('.jy-sims-slot').replaceWith(sims);

    // The piping.
    const lane = rootEl.querySelector('.jy-lane');
    const opts = wide
      ? { len: HEM - ARM - 4, cross: 40, cord: 60, left: 0, run: 2, cap: 10, pad: 7, months: 'label', labelGap: 30, labelMin: 40 }
      : { len: Math.max(200, lane.clientHeight), cross: 40, cord: 19, run: 1.5, cap: 10, pad: 8, months: 'tick' };
    Object.assign(opts, { grow: ctx.grow, titles: !running, name: (id) => teamOf(id).name });
    H = { root: rootEl, c: c, wide: wide, lane: lane, opts: opts, reach: rootEl.querySelector('.jy-reach') };
    drawLane(null);
    return { preview: (ahead) => { if (H && H.root === rootEl) { drawLane(ahead); reachLine(ahead); } } };
  }

  function drawLane(ahead) {
    const o = Object.assign({}, H.opts, { ahead: ahead });
    if (ahead) o.grow = undefined;
    H.lane.innerHTML = piping(H.c.games, o);
  }
  // Desktops: what the lit sim plays, and the number you'd wear after it (room kept, so nothing moves).
  function reachLine(ahead) {
    if (!H.reach) return;
    if (!ahead) { H.reach.textContent = ''; return; }
    const gs = H.c.games.filter((g) => g.rs === null && g.day >= ahead[0] && g.day <= ahead[1]);
    if (!gs.length) { H.reach.textContent = 'No games: off days only'; return; }
    const a = gs[0].n, b = gs[gs.length - 1].n, after = b < H.c.games.length ? b + 1 : null;
    H.reach.textContent = (a === b ? 'Game ' + a : 'Games ' + a + '–' + b) + ', through ' + B3.calendar.label(gs[gs.length - 1].day) + ' · ' +
      (after ? 'then you wear ' + after : 'then 162 is final');
  }

  // ---- The header band on the paper pages: the team color, the piping cord along its bottom, today's number as a tag ----
  function band(box, c) {
    setTheme(c.team.colors);
    const wide = mm('(min-width: 760px)');
    const W = Math.max(200, Math.round(box.clientWidth || 390)), Hh = wide ? 46 : 38;
    const pad = Math.max(wide ? 24 : 16, (W - 1120) / 2 + (W >= 1100 ? 32 : 24)); // lined up with the page's body (--measure)
    const word = c.today.kind === 'over' ? 'final' : c.today.kind === 'game' ? 'today' : 'next';
    const nh = Hh - 16, lay = J.layout(c.number), nw = Math.round((lay.w + 17.6) / 117.6 * nh);
    const tx = W - pad - nw - 10;
    box.innerHTML = '<svg class="jy-band" viewBox="0 0 ' + W + ' ' + Hh + '" width="' + W + '" height="' + Hh + '" role="img" aria-label="' + (word === 'final' ? 'The season is over' : 'Game ' + c.number + ' ' + word) + '">' +
      '<rect class="jb-bg" width="' + W + '" height="' + (Hh - 4) + '"/><rect class="jb-cord" y="' + (Hh - 4) + '" width="' + W + '" height="4"/>' +
      '<line class="jb-st" x1="0" y1="' + (Hh - 7.5) + '" x2="' + W + '" y2="' + (Hh - 7.5) + '"/>' +
      '<rect class="jb-tag" x="' + tx + '" y="2" width="' + (nw + 10) + '" height="' + (nh + 6) + '" rx="5"/>' +
      number(c.number, { h: nh, x: tx + 5, y: 5, done: c.left === 0, label: '' }) +
      '<text class="jb-word" x="' + (tx - 8) + '" y="' + r1(5 + nh / 2 + 4) + '">' + word + '</text></svg>';
  }

  // ---- Sim to a date's picture: the number you wear today, the one you'll wear after, a strip of piping with the stretch lit ----
  function preview(box, c, from, to) {
    setTheme(c.team.colors);
    const wide = mm('(min-width: 760px)'), nh = wide ? 64 : 54;
    const gs = c.games.filter((g) => g.rs === null && g.day >= from && g.day <= to);
    const lastN = gs.length ? gs[gs.length - 1].n : null;
    const after = lastN === null ? c.number : lastN < c.games.length ? lastN + 1 : c.games.length;
    const fin = lastN !== null && lastN >= c.games.length;
    box.innerHTML = '<div class="jy-pick"><div class="jy-wear"><figure>' + number(c.number, { h: nh, done: c.left === 0, label: 'Game ' + c.number }) +
      '<figcaption>' + (c.today.kind === 'game' ? 'today' : 'next') + '</figcaption></figure><span class="jy-arrow" aria-hidden="true">→</span><figure>' +
      number(after, { h: nh, done: fin, label: (fin ? 'Final: game ' : 'Then game ') + after }) + '<figcaption>' + (fin ? 'final' : 'you\'ll wear') + '</figcaption></figure></div>' +
      '<div class="jy-pick-pp"></div></div>';
    const strip = box.querySelector('.jy-pick-pp');
    const w = Math.max(200, (strip.clientWidth || box.clientWidth || 360));
    strip.innerHTML = piping(c.games, { len: w, cross: 34, cord: 18, run: 1.2, cap: 10, pad: 4, across: true, months: 'tick', ahead: [from, to], arrow: true });
  }

  Object.assign(J, { number: number, name: name, piping: piping, last10: last10, alertPatch: alertPatch, seasonPatch: seasonPatch });
  B3.look.addStyle('jersey', { label: 'The jersey', note: 'The back of your jersey, today\'s game as the number', home: home, band: band, preview: preview });
})(typeof globalThis !== 'undefined' ? globalThis : this);
