// Home in the skyline style (M3 step 3.1 task 8, Session 47; the design: docs/look/skyline/, Session 42a, rewritten for the
// game). The top of Home is the sky over your ballpark at this moment; the ballpark is one dark mass under it, and its upper
// deck's roofline is the season's seismograph: a flowing roof, one step a game, swelling over the winning stretches (by the
// run margin, or every game alike: Settings, B3.look.graph) and sinking under the deck in the losing ones (Session 48);
// light towers at each month's start, a crane over the next game, scaffolding for the games to come. Inside the ballpark (the night below): Today and the sims, the alerts, the league's news, your division. The style
// changes only tokens and drawings; Home's content is B3.home.content's and the sims are B3.homeSim's.
//
//   B3.skyline.draw(svg, games, o)   the deck: games = content.games; o = { H, lossZ, labels, scale (sc), towerH, band (the
//                                    deck body's height), fascia, crane, craneH, craneLabel, flag, lit, env, preview: [fromDay,
//                                    toDay], grow (the first game index to rise), pick (a game index) }; returns its geometry
//                                    { W, H, roof, deck, sc, cw }
//   B3.skyline.mode() / setMode(m)   the sky's clock: 'clock' (your own time of day, moving every minute) or 'pitch' (the light
//                                    at today's first pitch); stored in localStorage (baseball3.skylineSky)
//   B3.skyline.at(min)               fixes the clock at a minute of the day (the browser checks; null: the real clock again)
//   B3.skyline.moment(c)             the moment Home shows for content c (B3.sky.env's form)
//
// Claude's defaults (Session 47; the proposal's numbers kept unless said): the sky follows your clock (the proposal's
// decision 58, flagged for the owner; the first pitch's light is the other choice, in Settings under Home style); a sim
// is a time-lapse: the clock runs on to 9:30 PM (0.7 s) and the games are played under the lights, then on to the moment Home
// shows (1.1 s); with reduced motion everything jumps. The life layers (SMIL) pause when the page is hidden and go with Home
// when another page shows; the clock ticks once a minute only while the page is visible.
//
// Session 48 (the owner's notes, "more natural"; Claude's defaults): the season's columns became a smooth roofline: each
// game's signed size (1 + its runs on the graph, B3.look.runs) through a bell-curve moving average (spread 1.25 games, at
// least 6 px on the screen, so a phone's 2.4-px games don't spike), drawn as one curve (quadratics through the points), 6.5 px
// a unit above the roof and 3.4 below the fascia (the hanging stretches fade downward); the games since the last drawing
// rise as their own piece; the roof's edge catches the low sun, the stadium's lights, or the horizon's glow; faint rows of
// seats inside the deck; the light towers are tapering lattice masts with banks of fifteen lamps; the game pointed at
// shows its own margin as a bar against the curve; each game keeps its score as a <title> on a slice (not during a sim;
// cached per game). Shapes are built as single <path>s where they can be, so a day's redraw stays cheap.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const NS = 'http://www.w3.org/2000/svg';
  const { el, h } = B3.dom;
  const SC = () => B3.skylineScene;
  const f1 = (v) => (+v).toFixed(1), f2 = (v) => (+v).toFixed(2);
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's');
  const MODE_KEY = 'baseball3.skylineSky';
  const NIGHT_GAMES = 21 * 60 + 30; // a sim's games are played at 9:30 PM
  const desk = () => !!(root.matchMedia && root.matchMedia('(min-width: 900px)').matches);
  const calm = () => B3.look.calm(); // reduced motion or Less motion (step 3.3 task 8)

  // ---- The sky's clock ----
  let mode = 'clock', fixed = null;
  try { const m = root.localStorage.getItem(MODE_KEY); if (m === 'pitch' || m === 'clock') mode = m; } catch (e) { /* no storage: the default */ }
  function setMode(m) {
    mode = m === 'pitch' ? 'pitch' : 'clock';
    try { root.localStorage.setItem(MODE_KEY, mode); } catch (e) { /* kept for this visit */ }
    refresh(true);
  }
  function clockNow() {
    if (fixed !== null) return fixed;
    const d = new Date();
    return d.getHours() * 60 + d.getMinutes() + d.getSeconds() / 60;
  }
  const geoOf = (c) => (B3.teams.byId(c.team.id) || {}).geo || { lat: 40, lon: -75, utc: -5, dst: true };
  const sceneTeam = (c) => B3.teams.byId(c.team.id) || { id: c.team.id, scene: null };
  const pitchOf = (c) => (c.today.kind === 'game' ? B3.calendar.firstPitch(c.day).min : null);
  function baseMin(c) {
    if (mode === 'clock') return clockNow();
    if (c.today.kind === 'over') return 22 * 60 + 30;
    return c.today.kind === 'game' ? pitchOf(c) : 19 * 60 + 5; // an off day: the evening, the park dark
  }
  function envAt(c, min, running) {
    const v = B3.sky.env(min, c.day, pitchOf(c), geoOf(c));
    if (running) { v.lit = true; v.game = true; } // a sim's games are played under the lights
    else if (c.today.kind === 'over' && v.min > 19 * 60) v.lit = v.e < 25 && v.min < 23 * 60; // the last night's lights
    return v;
  }
  function moment(c) { return envAt(c, baseMin(c), false); }

  // ---- The deck: the seismograph as the upper deck ----
  function svgEl(tag, attrs) {
    const e = root.document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }
  // A smooth line through points (each the control point of a quadratic from one midpoint to the next): ' L' ... segments.
  function smooth(pts) {
    let d = ' L' + f1(pts[0][0]) + ',' + f1(pts[0][1]);
    for (let i = 1; i < pts.length; i++) {
      const a = pts[i - 1], b = pts[i];
      d += ' Q' + f1(a[0]) + ',' + f1(a[1]) + ' ' + f1((a[0] + b[0]) / 2) + ',' + f1((a[1] + b[1]) / 2);
    }
    const z = pts[pts.length - 1];
    return d + ' L' + f1(z[0]) + ',' + f1(z[1]);
  }
  // The season's flowing roofline (Session 48, the owner's note "more natural"): each game's size on the graph (B3.look.runs:
  // its run margin, or the same for every game when Settings says wins and losses; a win counts 1 + it, a loss -(1 + it))
  // through a light moving average (a bell curve over the played neighbors, its spread one game and a quarter, or 6 px on the
  // screen where the games stand closer, as on a phone), so a hot stretch swells the roof, a cold one sinks under the deck,
  // and a game still moves the line one step. Claude's default.
  const kernels = {};
  function smoothed(games, done, cw) {
    const sig = Math.max(1.25, 6 / cw), key = sig.toFixed(2);
    let K = kernels[key];
    if (!K) { K = []; const n = Math.ceil(sig * 2.2); for (let k = -n; k <= n; k++) K.push(Math.exp(-k * k / (2 * sig * sig))); kernels[key] = K; }
    const n = (K.length - 1) / 2, u = new Array(done), out = new Array(done);
    for (let i = 0; i < done; i++) { const g = games[i], m = B3.look.runs(g); u[i] = g.rs > g.ra ? 1 + m : -(1 + m); }
    for (let i = 0; i < done; i++) {
      let a = 0, w = 0;
      for (let k = -n; k <= n; k++) { const j = i + k; if (j >= 0 && j < done) { a += u[j] * K[k + n]; w += K[k + n]; } }
      out[i] = a / w;
    }
    return out;
  }
  const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  function draw(svg, games, o) {
    const W = Math.max(200, o.width || svg.clientWidth || (svg.parentNode && svg.parentNode.clientWidth) || 390), H = o.H, N = games.length;
    svg.setAttribute('width', f1(W)); svg.setAttribute('height', H); svg.setAttribute('viewBox', '0 0 ' + f1(W) + ' ' + H);
    const labZ = o.labels ? 15 : 0, lossZ = o.lossZ, deck = H - labZ - lossZ, sc = o.scale || 1, cw = W / N, band = o.band || 0, roof = deck - band;
    const v = o.env || { e: 10, lit: !!o.lit }, lit = o.lit !== undefined ? o.lit : v.lit, uid = o.uid || 'd', fasc = o.fascia || 3;
    const played = (g) => g.rs !== null && g.rs !== undefined;
    const win = (g) => g.rs > g.ra, marg = (g) => B3.look.runs(g); // the run margin, or every game the same size (Settings)
    const up = (g) => Math.min(roof - 8, (4 + marg(g) * 4.2) * sc), down = (g) => Math.min(lossZ - 3, (2 + marg(g) * 2.4) * sc);
    let next = -1;
    for (let i = 0; i < N; i++) if (!played(games[i])) { next = i; break; }
    const done = next < 0 ? N : next;
    const grow = o.grow !== undefined && o.grow !== null && o.grow < done ? Math.max(0, o.grow) : done;
    // Games over .500 (Session 48b): the roof's height is the record after each game, its farthest point at full height.
    const lv = B3.look.graph() === 'over' ? B3.look.level(games) : null;
    const sm = lv ? lv.v.slice(0, done).map((d) => d >= 0 ? d / lv.top * (roof - 8) / (6.5 * sc) : d / lv.top * (lossZ - 3) / (3.4 * sc))
      : smoothed(games, done, cw);
    const upS = (i) => Math.max(0, Math.min(roof - 8, sm[i] * 6.5 * sc)), dnS = (i) => Math.max(0, Math.min(lossZ - 3, -sm[i] * 3.4 * sc));
    const below = deck + fasc + 2, X = (i) => (i + 0.5) * cw;
    let s = '<defs><radialGradient id="gl' + uid + '"><stop offset="0" stop-color="var(--lamp)" stop-opacity=".55"/><stop offset="1" stop-color="var(--lamp)" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="bm' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--lamp)" stop-opacity=".1"/><stop offset="1" stop-color="var(--lamp)" stop-opacity="0"/></linearGradient>' +
      '<pattern id="rw' + uid + '" width="7" height="' + f1(Math.max(2, 2.6 * sc)) + '" patternUnits="userSpaceOnUse"><rect width="7" height=".7" fill="#fff" opacity=".06"/></pattern>' +
      '<linearGradient id="ls' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--loss)"/><stop offset="1" stop-color="var(--loss)" stop-opacity=".25"/></linearGradient></defs>';
    // Light towers at each month's first game, and at both ends: a tapering lattice mast, a bank of lamps (five by three) on
    // a frame with a catwalk.
    const towers = [0];
    for (let i = 1; i < N; i++) if (B3.calendar.date(games[i].day).m !== B3.calendar.date(games[i - 1].day).m) towers.push(i);
    towers.push(N);
    const TH = o.towerH;
    let mast = '', frame = '', lamps = '';
    towers.forEach((t, k) => {
      const x = Math.min(W - 4, Math.max(4, t * cw)), th = k === 0 || k === towers.length - 1 ? TH * 1.12 : TH, top = deck - th, lw = Math.max(6, TH * 0.11);
      if (lit && v.e < -6) s += '<path d="M' + f1(x - lw / 2) + ',' + f1(top) + ' L' + f1(x - lw * 2.6) + ',' + f1(roof) + ' L' + f1(x + lw * 2.6) + ',' + f1(roof) + ' L' + f1(x + lw / 2) + ',' + f1(top) + ' Z" fill="url(#bm' + uid + ')"/>';
      if (lit) s += '<ellipse cx="' + f1(x) + '" cy="' + f1(top - lw * 0.25) + '" rx="' + f1(lw * 2.2) + '" ry="' + f1(lw * 1.3) + '" fill="url(#gl' + uid + ')"/>';
      const b0 = Math.max(1.4, 2.6 * sc), b1 = Math.max(0.7, 0.9 * sc), st = Math.max(3, 5 * sc);
      mast += 'M' + f1(x - b0) + ',' + f1(deck) + 'L' + f1(x - b1) + ',' + f1(top) + 'M' + f1(x + b0) + ',' + f1(deck) + 'L' + f1(x + b1) + ',' + f1(top);
      if (th > 20) for (let y = deck, j = 0; y - st > top; y -= st, j++) {
        const wa = b1 + (b0 - b1) * (y - top) / th, wb = b1 + (b0 - b1) * (y - st - top) / th;
        mast += 'M' + f1(j % 2 ? x + wa : x - wa) + ',' + f1(y) + 'L' + f1(j % 2 ? x - wb : x + wb) + ',' + f1(y - st);
      }
      const bh = lw * 0.66, cx = lw / 5, cy = bh / 3;
      frame += 'M' + f1(x - lw / 2 - 1) + ',' + f1(top - bh - 1) + 'h' + f1(lw + 2) + 'v' + f1(bh + 2) + 'h' + f1(-lw - 2) + 'Z' + 'M' + f1(x - lw / 2 - 2) + ',' + f1(top + 1.2) + 'h' + f1(lw + 4) + 'v.8h' + f1(-lw - 4) + 'Z';
      for (let a = 0; a < 5; a++) for (let b = 0; b < 3; b++) lamps += 'M' + f2(x - lw / 2 + a * cx + 0.25) + ',' + f2(top - bh + b * cy + 0.25) + 'h' + f2(cx - 0.5) + 'v' + f2(cy - 0.5) + 'h' + f2(0.5 - cx) + 'Z';
    });
    s += '<path d="' + mast + '" fill="none" stroke="var(--night)" stroke-width="' + f2(Math.max(0.7, 0.8 * sc)) + '"/><path d="' + frame + '" fill="var(--night)"/>' +
      '<path d="' + lamps + '" fill="' + (lit ? 'var(--lamp)' : '#2a2e3a') + '"/>';
    // The scaffolding (games to come), lit along a sim's reach.
    for (let i = 0; i < N; i++) {
      const g = games[i];
      if (played(g)) continue;
      const on = o.preview && g.day >= o.preview[0] && g.day <= o.preview[1];
      s += '<rect class="sk-scaf' + (on ? ' on' : '') + '" x="' + f2(i * cw + cw * 0.25) + '" y="' + f1(roof - (on ? 8 : 5)) + '" width="' + f2(Math.max(0.8, cw * 0.5)) + '" height="' + (on ? 8 : 5) + '"/>';
    }
    // The silhouette: the upper deck's roof flowing over the season (the games since the last drawing rise as their own
    // piece), and the dark mass below it.
    const top = (a, b) => { const p = [[a <= 0 ? 0 : X(a - 1), roof]]; for (let i = a; i < b; i++) p.push([X(i), roof - upS(i)]); p.push([b >= N ? W : X(b), roof]); return p; };
    const roofLine = smooth(top(0, grow));
    s += '<path d="M0,' + H + roofLine + ' L' + f1(W) + ',' + f1(roof) + ' L' + f1(W) + ',' + H + ' Z" fill="var(--night)"/>';
    const growUp = grow < done ? smooth(top(grow, done)) : '';
    if (growUp) s += '<path class="sk-grow up" d="M' + f1(grow ? X(grow - 1) : 0) + ',' + f1(roof) + growUp + ' Z" fill="var(--night)"/>';
    // The seats' rows inside the deck, and the low sun catching the roof's edge.
    s += '<path d="M0,' + f1(deck) + roofLine + ' L' + f1(W) + ',' + f1(roof) + ' L' + f1(W) + ',' + f1(deck) + ' Z" fill="url(#rw' + uid + ')"/>';
    const rimA = v.e > -3 && v.e < 26 ? Math.max(0, 0.85 - Math.abs(v.e - 5) / 24) : 0;
    // (After dark the stadium's own lights catch it, or, with them off, the city's glow at the horizon, so the roof still reads.)
    const edge = rimA > 0.05 ? ['var(--rim)', rimA] : lit ? ['var(--lamp)', 0.3] : ['var(--sky-3)', 0.5];
    s += '<path d="M0,' + f1(roof) + roofLine + ' L' + f1(W) + ',' + f1(roof) + '" fill="none" stroke="' + edge[0] + '" stroke-width="1" opacity="' + f2(edge[1]) + '"/>';
    // After dark the suites under the high roof are lit.
    if (lit) {
      let win2 = '';
      for (let i = 0; i < done; i += 2) { const hc = upS(i); if (hc > 20 * sc) win2 += 'M' + f2(X(i) - 0.6) + ',' + f1(roof - hc + 5 * sc) + 'h1.2v1.4h-1.2Z'; }
      if (win2) s += '<path d="' + win2 + '" fill="var(--lamp)" opacity=".7"/>';
    }
    // The concourse lights along the deck's body, lit with the towers.
    if (lit && band >= 6) s += '<path d="M3,' + f1(deck - band / 2) + 'H' + f1(W) + '" stroke="var(--lamp)" stroke-width="1.5" stroke-dasharray="2.5 4.5" opacity=".38"/>';
    // The fascia: your two colors along the deck's front.
    s += '<rect x="0" y="' + f1(deck) + '" width="' + f1(W) + '" height="' + fasc + '" fill="var(--sk-c0)"/><rect x="0" y="' + f1(deck + fasc) + '" width="' + f1(W) + '" height="1" fill="var(--sk-c1)"/>';
    // The cold stretches hang under the deck as its shadow, in the sky's reflected color, flowing the same way.
    const hang = (a, b) => { const p = [[a <= 0 ? 0 : X(a - 1), below]]; for (let i = a; i < b; i++) p.push([X(i), below + dnS(i)]); p.push([b >= N ? W : X(b), below]); return p; };
    if (done) {
      s += '<path d="M0,' + f1(below) + smooth(hang(0, grow)) + ' Z" fill="url(#ls' + uid + ')"/>';
      if (grow < done) s += '<path class="sk-grow dn" d="M' + f1(grow ? X(grow - 1) : 0) + ',' + f1(below) + smooth(hang(grow, done)) + ' Z" fill="url(#ls' + uid + ')"/>';
    }
    // The game pointed at or tapped: its own margin, drawn as it was.
    if (o.pick !== null && o.pick !== undefined && games[o.pick] && played(games[o.pick])) {
      const g = games[o.pick], x = f2(o.pick * cw + cw / 2 - Math.max(1.6, cw * 0.7) / 2), w = f2(Math.max(1.6, cw * 0.7));
      s += win(g) ? '<rect x="' + x + '" y="' + f1(roof - up(g)) + '" width="' + w + '" height="' + f1(up(g)) + '" rx=".8" fill="var(--sk-accent-ink)"/>'
        : '<rect x="' + x + '" y="' + f1(below) + '" width="' + w + '" height="' + f1(down(g)) + '" rx=".8" fill="var(--sk-accent-ink)"/>';
    }
    // Each game's score as a title on its own slice (for a pointer's tooltip and screen readers' exploring).
    if (o.titles) for (let i = 0; i < done; i++) s += '<rect class="sk-hit" x="' + f2(i * cw) + '" y="0" width="' + f2(cw) + '" height="' + H + '" fill="transparent"><title>' + esc(o.titles(i)) + '</title></rect>';
    // The months' names on the concourse.
    if (o.labels) towers.forEach((t, k) => {
      if (k === towers.length - 1) return;
      const x0 = t * cw, x1 = towers[k + 1] * cw;
      if (x1 - x0 < 20) return;
      s += '<text class="sk-month" x="' + f1((x0 + x1) / 2) + '" y="' + (H - 3) + '" text-anchor="middle">' + B3.calendar.MONTHS[B3.calendar.date(games[t].day).m - 1].slice(0, 3).toUpperCase() + '</text>';
    });
    // The crane over the next game, lifting a piece of the deck in your color: a tower crane drawn as one, so it reads at a
    // glance (Session 47, the owner's note): a lattice mast, the operator's cab, a lattice jib with its counter-jib and
    // counterweight, the peak with its pendant lines, the trolley, the cable and hook, and the load hung from two slings.
    if (o.crane && next >= 0) {
      const cx = (next + 0.5) * cw, mast = o.craneH, k = sc;
      let dir = 1, mx = cx - 24 * k;            // the mast stands behind the hook; the jib reaches over it
      if (mx < 12) { dir = -1; mx = cx + 24 * k; }
      const mw = 5 * k, jd = 3.6 * k, jy = roof - mast, jt = jy - jd, peak = jt - 13 * k;
      const tip = cx + dir * 11 * k, back = mx - dir * 19 * k, sw = f2(Math.max(0.8, 0.85 * k));
      const L = mx - mw / 2, R = mx + mw / 2;
      let d = 'M' + f1(L) + ',' + f1(roof) + 'V' + f1(jy) + 'M' + f1(R) + ',' + f1(roof) + 'V' + f1(jy);
      for (let y = roof, i = 0; y - mw > jy; y -= mw, i++) d += 'M' + f1(i % 2 ? R : L) + ',' + f1(y) + 'L' + f1(i % 2 ? L : R) + ',' + f1(y - mw);
      // The jib and the counter-jib: two chords with a zigzag between.
      const chords = (x0, x1) => {
        let q = 'M' + f1(x0) + ',' + f1(jy) + 'H' + f1(x1) + 'M' + f1(x0) + ',' + f1(jt) + 'H' + f1(x1) + 'M' + f1(x1) + ',' + f1(jy) + 'V' + f1(jt);
        const n = Math.max(2, Math.round(Math.abs(x1 - x0) / (jd * 1.15)));
        for (let i = 0; i < n; i++) { const xa = x0 + (x1 - x0) * i / n, xb = x0 + (x1 - x0) * (i + 1) / n; q += 'M' + f1(xa) + ',' + f1(i % 2 ? jt : jy) + 'L' + f1(xb) + ',' + f1(i % 2 ? jy : jt); }
        return q;
      };
      d += chords(mx, tip) + chords(mx, back);
      // The peak and its pendant lines to the jib's tip and the counter-jib's end.
      d += 'M' + f1(L) + ',' + f1(jt) + 'L' + f1(mx) + ',' + f1(peak) + 'L' + f1(R) + ',' + f1(jt);
      d += 'M' + f1(mx) + ',' + f1(peak) + 'L' + f1(tip) + ',' + f1(jt) + 'M' + f1(mx) + ',' + f1(peak) + 'L' + f1(back) + ',' + f1(jt);
      s += '<path d="' + d + '" fill="none" stroke="var(--night)" stroke-width="' + sw + '" stroke-linecap="round"/>';
      // The cab under the jib beside the mast (its window lit after dark), the counterweight under the counter-jib's end.
      const cabX = dir > 0 ? R : L - 6 * k;
      s += '<rect x="' + f1(cabX) + '" y="' + f1(jy) + '" width="' + f1(6 * k) + '" height="' + f1(5 * k) + '" rx="' + f1(0.8 * k) + '" fill="var(--night)"/>';
      if (v.e < 2) s += '<rect x="' + f1(cabX + (dir > 0 ? 3 : 1) * k) + '" y="' + f1(jy + 1.2 * k) + '" width="' + f1(2 * k) + '" height="' + f1(1.8 * k) + '" fill="var(--lamp)"/>';
      const cwX = dir > 0 ? back : back - 7 * k;
      s += '<rect x="' + f1(cwX) + '" y="' + f1(jy) + '" width="' + f1(7 * k) + '" height="' + f1(6 * k) + '" fill="var(--night)"/>';
      // The trolley at the hook, the cable, the hook block, the slings and the load.
      const loadY = roof - 18 * k, lw = Math.max(8, cw * 3), hookY = loadY - 7 * k;
      s += '<rect x="' + f1(cx - 2.2 * k) + '" y="' + f1(jy) + '" width="' + f1(4.4 * k) + '" height="' + f1(1.8 * k) + '" fill="var(--night)"/>';
      s += '<path d="M' + f1(cx) + ',' + f1(jy + 1.8 * k) + 'V' + f1(hookY) + 'M' + f1(cx) + ',' + f1(hookY) + 'L' + f1(cx - lw / 2 + 1) + ',' + f1(loadY) + 'M' + f1(cx) + ',' + f1(hookY) + 'L' + f1(cx + lw / 2 - 1) + ',' + f1(loadY) +
        '" fill="none" stroke="var(--night)" stroke-width="' + f2(Math.max(0.7, 0.7 * k)) + '"/>';
      s += '<rect x="' + f1(cx - 1.6 * k) + '" y="' + f1(hookY - 2.6 * k) + '" width="' + f1(3.2 * k) + '" height="' + f1(2.6 * k) + '" rx="' + f1(0.6 * k) + '" fill="var(--night)"/>';
      s += '<rect x="' + f1(cx - lw / 2) + '" y="' + f1(loadY) + '" width="' + f1(lw) + '" height="' + f1(5 * k) + '" rx="1" fill="var(--sk-fill)"/>';
      if (v.e < 0) s += '<circle cx="' + f1(mx) + '" cy="' + f1(peak - 1.5) + '" r="1.6" fill="#ff4d4d">' + (o.calm ? '' : '<animate attributeName="opacity" values="1;.1;1" dur="1.6s" repeatCount="indefinite"/>') + '</circle>';
      if (o.craneLabel) {
        // The label right of the crane, or left of it near the right edge.
        const xr = Math.max(tip, back), xl = Math.min(tip, back), right = W - xr > 90;
        s += '<text class="sk-crane" x="' + f1(right ? xr + 6 : xl - 6) + '" y="' + f1(jt + 3) + '" text-anchor="' + (right ? 'start' : 'end') + '">' + o.craneLabel + '</text>';
      }
    }
    // The season over: its biggest win flies a flag in your color.
    if (o.flag && next < 0 && N) {
      let best = -1;
      for (let i = 0; i < N; i++) if (played(games[i]) && win(games[i]) && (best < 0 || marg(games[i]) > marg(games[best]))) best = i;
      if (best >= 0) {
        const fx = (best + 0.5) * cw, fy = roof - upS(best);
        s += '<rect x="' + f1(fx - 0.6) + '" y="' + f1(fy - 16) + '" width="1.2" height="16" fill="var(--night)"/><path d="M' + f1(fx) + ',' + f1(fy - 16) + ' l11,3.5 l-11,3.5 Z" fill="var(--sk-fill)"/>';
      }
    }
    if (o.marker !== undefined && o.marker !== null) { // Sim to a date: where the sim stops
      const x = o.marker * cw;
      s += '<rect x="' + f1(x - 0.75) + '" y="6" width="1.5" height="' + f1(roof - 6) + '" fill="var(--sky-ink)"/><path d="M' + f1(x) + ',6 l10,4 l-10,4 Z" fill="var(--sk-accent-ink)"/>';
    }
    svg.innerHTML = s;
    return { W: W, H: H, roof: roof, deck: deck, sc: sc, cw: cw, lossZ: lossZ, next: next };
  }

  // ---- Home ----
  const GEOM = () => (desk() ? { H: 246, lossZ: 46, labels: true, scale: 1.3, towerH: 146, craneH: 100, band: 11 }
    : { H: 190, lossZ: 38, labels: true, scale: 1, towerH: 110, craneH: 80, band: 9 });
  let H = null;         // the Home on the page: its elements and state
  let lastBand = null;  // the paper page's band: { box, c }

  function setSky(v) { B3.look.setTokens(B3.sky.tokens(v)); }
  function setTeam(c) { B3.look.setTokens(B3.sky.team(c.team.colors)); }

  function build(view) {
    const root2 = el('div', 'sk-home');
    const sky = el('div', 'sk-sky');
    const skyl = el('div', 'sk-skyl');
    const hero = el('div', 'sk-hero');
    const eyebrow = el('div', 'eyebrow'), match = el('div', 'match'), meta = el('div', 'meta');
    hero.append(eyebrow, match, meta);
    const race = el('div', 'sk-race');
    const stage = el('div', 'sk-stage');
    const mk = (cls, label) => { const s = svgEl('svg', { class: cls }); if (label) { s.setAttribute('role', 'img'); s.setAttribute('aria-label', label); } else s.setAttribute('aria-hidden', 'true'); return s; };
    const lifeB = mk('sk-life'), back = mk('sk-back'), deck = mk('sk-deck', 'Your season so far, one step a game: winning stretches raise the roof, losing ones hang below the deck'), lifeF = mk('sk-life sk-front');
    deck.dataset.act = 'skyline';
    stage.append(lifeB, back, deck, lifeF);
    sky.append(skyl, hero, race, stage);
    const cap = el('div', 'sk-cap');
    const inside = el('div', 'sk-inside');
    const col1 = el('div', 'sk-col'), col2 = el('div', 'sk-col'), col3 = el('div', 'sk-col');
    const today = el('section', 'sk-sec sk-today'), alerts = el('section', 'sk-sec'), news = el('section', 'sk-sec'), stand = el('section', 'sk-sec sk-stand');
    col1.append(today); col2.append(alerts, news); col3.append(stand);
    inside.append(col1, col2, col3);
    root2.append(sky, cap, inside);
    view.replaceChildren(root2);
    H = { view: view, root: root2, sky: sky, skyl: skyl, eyebrow: eyebrow, match: match, meta: meta, race: race, stage: stage, lifeB: lifeB, back: back,
      deck: deck, lifeF: lifeF, cap: cap, today: today, alerts: alerts, news: news, stand: stand, simline: null,
      c: null, min: null, running: false, tween: null, sceneKey: '', lifeKey: '', G: null, pick: null, preview: null, grow: undefined, startPlayed: 0 };
    // Point at (desktops) or tap (phones) a column: the caption names that game.
    const pickAt = (ev) => {
      if (!H || !H.c || H.running) return;
      const r = deck.getBoundingClientRect(), i = Math.floor((ev.clientX - r.left) / (r.width / H.c.games.length));
      const g = H.c.games[i], p = g && g.rs !== null ? i : null;
      if (p !== H.pick) { H.pick = p; drawDeck(); caption(); }
    };
    deck.addEventListener('pointermove', (ev) => { if (ev.pointerType === 'mouse') pickAt(ev); });
    deck.addEventListener('pointerdown', pickAt);
    deck.addEventListener('pointerleave', (ev) => { if (ev.pointerType === 'mouse' && H && H.pick !== null) { H.pick = null; drawDeck(); caption(); } });
  }

  // The scene behind the deck and the sky's layer: drawn again when the moment changes enough to show.
  function sceneKey(v, W, words) {
    return [W, H.c.team.id, v.day, v.lit, v.city, v.late, v.sunUp, v.e > 14, v.e < -6, Math.round(v.e / 2), H.flags, words].join('|');
  }
  // The boxes of the words over the sky (the hero's lines and the race), relative to the sky: the clouds keep clear of them.
  function wordBoxes() {
    const sb = H.sky.getBoundingClientRect(), out = [];
    for (const n of [H.eyebrow, H.match, H.meta, H.race]) {
      const rg = root.document.createRange();
      rg.selectNodeContents(n);
      const r = rg.getBoundingClientRect();
      if (r.width) out.push([r.left - sb.left, r.top - sb.top, r.right - sb.left, r.bottom - sb.top].map(Math.round));
    }
    return { w: sb.width, h: sb.height, avoid: out };
  }
  function geom() {
    const o = GEOM(), W = H.stage.clientWidth || H.view.clientWidth || 390;
    o.width = W;
    return o;
  }
  function drawScene(force) {
    const v = H.env, o = geom(), words = wordBoxes(), key = sceneKey(v, o.width, words.avoid.join(';') + '/' + Math.round(words.h));
    if (!force && key === H.sceneKey) return false;
    H.sceneKey = key;
    const G = { W: o.width, H: o.H, roof: o.H - 15 - o.lossZ - o.band, deck: o.H - 15 - o.lossZ, sc: o.scale };
    for (const s of [H.back, H.lifeB, H.lifeF]) { s.setAttribute('width', f1(G.W)); s.setAttribute('height', G.H); s.setAttribute('viewBox', '0 0 ' + f1(G.W) + ' ' + G.H); }
    const bunting = H.c.day === 0 || (v.m === 7 && v.d === 4);
    H.back.innerHTML = SC().back(G, sceneTeam(H.c), v, { uid: 'h', bunting: bunting, flags: H.c.division.map((r) => (H.L.byId(r.id) || {}).colors || ['#888888', '#444444']), calm: calm() });
    H.skyl.innerHTML = SC().sky(v, 'h', H.c.team.id, words);
    H.G = G;
    return true;
  }
  function drawLife(force) {
    const v = H.env, key = [H.G && H.G.W, H.c.team.id, v.day, Math.floor(v.min / 20), v.lit, v.city, calm()].join('|');
    if (!force && key === H.lifeKey) return;
    H.lifeKey = key;
    const L = SC().life(H.G, sceneTeam(H.c), v, { uid: 'h', calm: calm() });
    H.lifeB.innerHTML = L.back;
    H.lifeF.innerHTML = L.front;
    if (root.document.hidden) pauseLife(true);
  }
  function craneLabel(c) {
    if (H.running) return c.number ? 'game ' + c.number : '';
    if (c.today.kind === 'game') return c.day === 0 ? 'Opening Day' : (pitchOf(c) >= 17 * 60 ? 'tonight' : 'today');
    if (c.today.game) return 'next · ' + B3.calendar.label(c.today.game.day, 'md');
    return '';
  }
  // A game's score in words, for its slice's title (kept while the score stands, so a redraw costs nothing).
  const titleCache = [];
  function titleOf(i) {
    const g = H.c.games[i], key = H.c.team.id + g.day + ':' + g.rs + '-' + g.ra;
    if (titleCache[i] && titleCache[i][0] === key) return titleCache[i][1];
    const t = 'Game ' + (i + 1) + ' · ' + B3.calendar.label(g.day) + ' · ' + (g.rs > g.ra ? 'W ' : 'L ') + g.rs + '-' + g.ra + (g.home ? ' vs ' : ' at ') + ((H.L.byId(g.opp) || {}).name || '');
    titleCache[i] = [key, t];
    return t;
  }
  function drawDeck() {
    const o = geom(), c = H.c;
    Object.assign(o, { env: H.env, crane: true, craneLabel: craneLabel(c), flag: true, preview: H.preview, grow: H.grow, pick: H.pick, uid: 'h', calm: calm(),
      titles: H.running ? null : titleOf });
    H.G2 = draw(H.deck, c.games, o);
  }

  // The words: the hero, the race, the caption, inside the ballpark.
  function gameLine(g, me, L) {
    const opp = L.byId(g.opp), home = g.home ? me.name : opp.name, away = g.home ? opp.name : me.name;
    return [away + ' at', home];
  }
  function hero(ctx) {
    const c = H.c, L = ctx.league, me = L.byId(c.team.id), sim = ctx.sim, g = c.today.game;
    const set = (lines) => { H.match.replaceChildren(); lines.forEach((t, i) => { if (i) H.match.append(el('br')); H.match.append(t); }); };
    if (sim.running) {
      H.eyebrow.textContent = 'Simulating · ' + c.dateShort + (g ? ' · game ' + c.number : '');
      if (g) set(gameLine(g, me, L)); else set([c.today.text]);
      H.meta.textContent = sim.done + ' of ' + plural(sim.total, 'game') + (sim.stopping ? ' · stopping after this day' : '');
    } else if (c.today.kind === 'over') {
      H.eyebrow.textContent = 'Season over · ' + B3.calendar.label(c.games[c.games.length - 1].day, 'long');
      set([c.record.W + '-' + c.record.L]);
      // First place says it all (the proposal's line); otherwise the verdict (a wild card, or how far it fell short) and the place.
      H.meta.textContent = (c.verdict && c.place.rank > 1 ? c.verdict.text + ' · ' : '') + c.place.text;
    } else if (g) {
      const on = c.today.kind === 'game', p = B3.calendar.firstPitch(g.day);
      H.eyebrow.textContent = on ? (c.day === 0 ? 'Opening Day' : p.min >= 17 * 60 ? 'Tonight' : 'Today') + ' · ' + g.time + ' · ' + c.date + ' · game ' + c.number
        : (c.today.kind === 'break' ? 'The All-Star break' : 'Off today') + ' · ' + c.date;
      set(gameLine(g, me, L));
      H.meta.textContent = on ? g.park + ' · game ' + g.series.game + ' of ' + g.series.of + ' · ' + L.byId(g.opp).name + ' ' + g.oppRecord
        : 'Next: ' + g.dateLabel + ' · ' + g.time + ' · ' + g.park;
    } else {
      H.eyebrow.textContent = (c.today.kind === 'tiebreak' ? 'Tiebreaker · ' : '') + c.date;
      set([c.today.text]);
      H.meta.textContent = c.place.text;
    }
    H.match.classList.toggle('num', c.today.kind === 'over' && !sim.running);
    H.race.replaceChildren();
    if (c.today.kind !== 'over' || sim.running) H.race.append(el('div', 'big num', c.record.W + '-' + c.record.L), el('div', null, c.played ? c.place.text : 'Opening Day: 162 games to play'));
  }
  function capFor(i, lead) {
    const g = H.c.games[i], L = H.L, w = g.rs > g.ra;
    return [(lead ? lead + ' · ' : 'Game ' + (i + 1) + ' · ') + B3.calendar.label(g.day) + ' · ', el('span', w ? 'w' : 'l', (w ? 'W ' : 'L ') + g.rs + '-' + g.ra), (g.home ? ' vs ' : ' at '), el('b', null, L.byId(g.opp).name)];
  }
  function caption() {
    const c = H.c, last = c.played - 1, out = el('span');
    if (H.pick !== null) out.append.apply(out, capFor(H.pick));
    else if (!c.played) out.append(el('b', null, '162 games to build.'), ' Each win raises the deck; each loss hangs below it.');
    else out.append.apply(out, capFor(last, c.played >= c.games.length ? 'Final game' : 'Last game'));
    H.cap.replaceChildren(out);
    if (desk()) H.cap.append(el('span', 'hint', 'point at the skyline for any game'));
  }
  function inside(ctx) {
    const c = H.c, L = ctx.league, over = c.today.kind === 'over';
    // Today and the sims (B3.homeSim's buttons, restyled).
    const lab = el('div', 'sk-lab');
    lab.append(el('span', null, over ? 'The season' : 'Today'), el('span', 'num', over ? c.record.W + '-' + c.record.L : plural(c.left, 'game') + ' left'));
    const sims = ctx.sims('sk-sims');
    const first = sims.querySelector('[data-sim="today"] .sim-label');
    if (first && c.today.kind === 'game' && pitchOf(c) >= 17 * 60) first.textContent = 'Sim tonight';
    H.simline = el('div', 'sk-simline');
    if (over) H.simline.textContent = 'The postseason comes with M5; until then Home rests here.';
    H.today.replaceChildren(lab, sims, H.simline);
    if (ctx.sim.running) H.simline.textContent = 'Simulating: ' + ctx.sim.done + ' of ' + plural(ctx.sim.total, 'game');
    // The alerts: a count that links to Manage Team.
    const al = B3.dom.link('', '#/manage', 'sk-alerts');
    al.dataset.act = 'alerts';
    const parts = [];
    if (c.alertParts.injured) parts.push(c.alertParts.injured + ' hurt');
    if (c.alertParts.moves) parts.push(plural(c.alertParts.moves, 'move'));
    const words = el('span', 'what');
    words.append(el('b', null, c.alerts ? plural(c.alerts, 'alert') + ' for your team' : 'Nothing needs you'), el('small', null, parts.length ? parts.join(' · ') : 'All clear'));
    al.append(el('span', 'n', c.alerts ? String(c.alerts) : '✓'), words, el('span', 'go', 'Manage Team ›'));
    H.alerts.replaceChildren(al);
    // Around the league.
    const nl = el('div', 'sk-lab');
    nl.append(el('h2', null, 'Around the league'));
    H.news.replaceChildren(nl);
    if (!c.news.length) H.news.append(el('p', 'sk-quiet', 'Quiet around the league.'));
    else {
      const ul = el('ul', 'sk-news');
      for (const n of c.news) ul.append(h('li', { class: ctx.fresh ? 'fresh' : null }, el('span', 'when', B3.calendar.label(Math.min(n.day, ctx.season.days - 1), 'md')), ' ', B3.lib.newsText(n)));
      H.news.append(ul);
    }
    // The division.
    const sl = el('div', 'sk-lab');
    const more = B3.dom.link('Standings ›', '#/library/standings', 'more');
    sl.append(el('h2', null, c.place.division), more);
    const tb = el('table', 'sk-table');
    tb.append(h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'Team'), h('th', { scope: 'col' }, 'W'), h('th', { scope: 'col' }, 'L'), h('th', { scope: 'col' }, 'GB'))));
    const body = el('tbody');
    for (const r of c.division) {
      const t = L.byId(r.id), chip = el('span', 'chip');
      chip.style.setProperty('--c0', t.colors[0]);
      chip.style.setProperty('--c1', t.colors[1]);
      body.append(h('tr', { class: r.me ? 'me' : null }, h('th', { scope: 'row' }, chip, r.name), h('td', null, String(r.W)), h('td', null, String(r.L)), h('td', null, r.gb)));
    }
    tb.append(body);
    H.stand.replaceChildren(sl, tb);
  }
  function simline(range) {
    if (!H || !H.simline || H.running) return;
    if (!range) { H.simline.textContent = H.c.today.kind === 'over' ? 'The postseason comes with M5; until then Home rests here.' : ''; return; }
    const mine = H.c.games.filter((g) => g.rs === null && g.day >= range[0] && g.day <= range[1]);
    if (!mine.length) { H.simline.textContent = ''; return; }
    H.simline.textContent = 'Plays ' + plural(mine.length, 'game') + ', through ' + B3.calendar.label(mine[mine.length - 1].day, 'long') + '.';
  }

  // ---- The clock: a moment, a time-lapse, the minute's tick ----
  function frame() {
    H.env = envAt(H.c, H.min, H.running);
    setSky(H.env);
    if (drawScene(false)) drawDeck();
  }
  function tweenTo(to, ms, done) {
    if (H.tween) root.cancelAnimationFrame(H.tween.raf);
    const from = H.min;
    while (to < from) to += 1440;
    const end = () => { H.tween = null; H.min = to % 1440; frame(); drawLife(false); if (done) done(); };
    if (calm() || !ms || Math.abs(to - from) < 1 || root.document.hidden) { end(); return; }
    const t0 = root.performance.now(), tw = { raf: 0 };
    H.tween = tw;
    const step = (now) => {
      if (H === null || H.tween !== tw) return;
      const p = Math.max(0, Math.min(1, (now - t0) / ms)), e = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
      H.min = from + (to - from) * e;
      if (p < 1) { frame(); tw.raf = root.requestAnimationFrame(step); } else end();
    };
    tw.raf = root.requestAnimationFrame(step);
  }
  function pauseLife(pause) {
    if (!H) return;
    for (const s of [H.lifeB, H.lifeF, H.back, H.deck, H.skyl.querySelector('svg')]) {
      if (s && s.pauseAnimations) { try { if (pause) s.pauseAnimations(); else s.unpauseAnimations(); } catch (e) { /* not an SVG root yet */ } }
    }
  }
  // Fireworks after a sim that ends with a home win on a Friday night or the Fourth of July, or a season won in first place.
  function maybeFireworks(c, before) {
    if (c.played <= before) return;
    const g = c.games[c.played - 1], x = B3.calendar.date(g.day);
    const fw = (g.rs > g.ra && g.home && (x.wd === 4 || (x.m === 7 && x.d === 4))) || (c.today.kind === 'over' && c.place.rank === 1);
    if (!fw || !H.G) return;
    const t = B3.sky.team(c.team.colors);
    setTimeout(() => { if (H && H.G) SC().fireworks(H.lifeF, H.G.W, H.G.H, 7, [t['--sk-c0'], t['--sk-c1'], '#fff4d0', t['--sk-accent-ink']]); }, calm() ? 0 : 900);
  }

  function home(view, ctx) {
    const c = ctx.content, sim = ctx.sim;
    if (!H || H.view !== view || !view.contains(H.root)) { leave(); build(view); }
    const wasRunning = H.running, prevC = H.c;
    H.c = c; H.L = ctx.league;
    setTeam(c);
    const p = c.place;
    B3.shell.note(c.record.W + '-' + c.record.L + ' · ' + (p.gb === 0 && p.rank > 1 ? 'tied for 1st' : p.ord));
    if (sim.running && !wasRunning) { H.startPlayed = prevC ? prevC.played : c.played; H.pick = null; H.preview = null; }
    H.running = !!sim.running;
    H.grow = ctx.grow;
    H.flags = c.division.map((r) => r.id).join(',');
    if (H.min === null) H.min = sim.running ? NIGHT_GAMES : baseMin(c);
    hero(ctx);
    inside(ctx);
    H.env = envAt(c, H.min, H.running);
    setSky(H.env);
    drawScene(false);
    drawDeck();
    caption();
    if (!H.lifeKey) drawLife(true);
    if (H.running && !wasRunning) {
      // The sim's time-lapse: on to 9:30 PM, the games under the lights.
      const m = ((H.min % 1440) + 1440) % 1440;
      tweenTo(m > NIGHT_GAMES || m < 5 * 60 ? m : NIGHT_GAMES, 700);
    } else if (!H.running && wasRunning) {
      tweenTo(baseMin(c), 1100);
      maybeFireworks(c, H.startPlayed);
    }
    ensureTimer();
    return { preview: (range) => { if (!H || H.running) return; H.preview = range; drawDeck(); simline(range); } };
  }

  // The minute's tick: your clock moves Home's sky (and the paper pages' band) on.
  let timer = null;
  function tick() {
    if (root.document.hidden || B3.look.style() !== B3.look.STYLES.skyline) return;
    if (H && H.root.isConnected && H.c && !H.running && !H.tween) {
      const m = baseMin(H.c);
      if (Math.abs(m - H.min) >= 0.5) { H.min = m; frame(); drawLife(false); }
    } else if (lastBand && lastBand.box.isConnected) band(lastBand.box, lastBand.c);
  }
  function ensureTimer() { if (!timer) timer = setInterval(tick, 30000); }
  function refresh(full) {
    if (H && H.root.isConnected && H.c) {
      H.min = H.running ? H.min : baseMin(H.c);
      if (full) { H.sceneKey = ''; H.lifeKey = ''; }
      frame(); drawDeck(); drawLife(true);
    } else if (lastBand && lastBand.box.isConnected) band(lastBand.box, lastBand.c);
  }
  function leave() {
    if (H && H.tween) root.cancelAnimationFrame(H.tween.raf);
    H = null;
  }
  function stopAll() { leave(); lastBand = null; if (timer) { clearInterval(timer); timer = null; } }
  root.document.addEventListener('visibilitychange', () => {
    if (!H) return;
    pauseLife(root.document.hidden);
    if (!root.document.hidden) tick();
  });

  // ---- The header band on the other pages: a slice of the same sky, the skyline in miniature at its foot ----
  function band(box, c) {
    const v = H && H.root.isConnected && H.c ? H.env : moment(c);
    setTeam(c);
    setSky(v);
    lastBand = { box: box, c: c };
    ensureTimer();
    const wide = desk();
    let svg = box.querySelector('svg.sk-mini');
    if (!svg) { svg = svgEl('svg', { class: 'sk-mini', role: 'img', 'aria-label': 'Your season so far' }); box.replaceChildren(svg); }
    draw(svg, c.games, { width: box.clientWidth, H: wide ? 40 : 32, lossZ: wide ? 10 : 8, labels: false, scale: wide ? 0.42 : 0.3, towerH: wide ? 30 : 24,
      env: v, fascia: 2, band: 3, uid: 'b' });
  }

  // ---- Sim to a date's picture: the same skyline with the chosen stretch lit and a marker where it stops ----
  function preview(box, c, from, to) {
    const v = H && H.root.isConnected && H.c ? H.env : moment(c), wide = root.matchMedia && root.matchMedia('(min-width: 760px)').matches;
    let svg = box.querySelector('svg.sk-pick');
    if (!svg) { svg = svgEl('svg', { class: 'sk-pick', role: 'img', 'aria-label': 'Your season, with the games this sim plays lit' }); box.replaceChildren(svg); }
    let last = null;
    c.games.forEach((g, i) => { if (g.rs === null && g.day >= from && g.day <= to) last = i; });
    const th = wide ? 70 : 60;
    draw(svg, c.games, { width: box.clientWidth, H: wide ? 124 : 108, lossZ: wide ? 24 : 20, labels: true, scale: wide ? 0.6 : 0.5, towerH: th, band: wide ? 5 : 4,
      crane: true, craneH: th * 0.8, env: v, preview: [from, to], marker: last === null ? null : last + 1, uid: 'p', calm: true });
  }

  B3.skyline = { draw: draw, mode: () => mode, setMode: setMode, moment: moment,
    at: (min) => { fixed = min === null || min === undefined ? null : min; refresh(true); } };
  B3.look.addStyle('skyline', { label: 'The skyline', note: 'Your ballpark under the sky, the season as its upper deck', home: home, band: band, preview: preview, leave: stopAll,
    setting: { label: 'The sky follows', choices: [['clock', 'Your clock'], ['pitch', 'First pitch']], get: () => mode, set: setMode } });
})(typeof globalThis !== 'undefined' ? globalThis : this);
