// The skyline style's scene behind the deck (M3 step 3.1 task 8, Session 47; the design: docs/look/skyline/notes.md decisions
// 35-56, rewritten for the game from the proposal's scene.js). Every park gets its own scene from the ingredients in
// B3.teams' t.scene (the city's horizon, landmark-type elements, the grandstand's style, trees, the odd five's quirks), and
// everything follows the moment (B3.sky.env). The drawings are SVG markup strings; colors are CSS tokens (B3.sky.tokens and
// B3.sky.team), so the sky's colors change without a redraw. Shapes are generated, never a real building's likeness.
//
//   B3.skylineScene.sky(env, uid, id, o)     the whole sky's layer: clouds placed by the date and the city, stars, the moon's
//                                            real phase (an <svg> string for an absolutely placed layer); o (optional) =
//                                            { w, h, avoid } keeps the clouds clear of the words' boxes
//   B3.skylineScene.back(G, team, env, o)    what stands behind the deck: the sun, the lights' glow, the city's horizon and its
//                                            landmarks, the far grandstand, trees, the park's quirk. G is the deck's geometry
//                                            { W, H, roof, deck, sc }; it gains topAt (the grandstand's roofline), elY (the El)
//                                            and incline. o: { uid, bunting, flags: [[color, color], ...] (the division's
//                                            standings, leader first) }
//   B3.skylineScene.life(G, team, env, o)    what moves: { back, front } markup (birds, bats, fireflies, a plane, fog, balloons,
//                                            a train, traffic...). o: { uid, calm (reduced motion: drawn still or left out) }
//   B3.skylineScene.fireworks(svg, W, H, n, colors)  bursts over the park (none with reduced motion)
//   B3.skylineScene.words(team)              the scene in words ("downtown towers · a classic arcade · ...")
//
// Every choice is Claude's default, the proposal's (Session 42a); Session 47 changed only how it is wired (B3.teams' facts, the
// tokens, month numbers 1-12). Session 48 (the owner's note, "more natural"; Claude's defaults): depth and detail instead of
// flat blocks. Buildings (the towers, the corner lot's block, rowhouses) get a shaded face away from the sun, a lit edge at
// the low sun, dark glass by day and lit windows at night (warm, a few cool; their own generator, so the shapes don't change
// at dusk); a downtown has a hazier row behind the main one, setbacks and masts; a haze rises from the horizon over the far
// layers; mountains' slopes turned from the sun are shaded; the far grandstand has a crowd (two speck tiles; full in the
// stadium's hours), rows along its line, aisles, the concourse between tiers with its railing and openings lit at night,
// shade toward the foot, the canopy's shadow and lit underside, a sunlit cornice or roof edge, the arches' depth; tree
// crowns are lit from the sun's side. Layers are built as single <path>s, so a redraw costs about what it did.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const DEFAULT = { h: 'plains', stand: 'modern', trees: '', x: [] };
  const f1 = (v) => (+v).toFixed(1);
  const R = (x, y, w, h, fill, more) => '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(Math.max(0, w)) + '" height="' + f1(Math.max(0, h)) + '" fill="' + fill + '"' + (more || '') + '/>';
  const P = (d, fill, more) => '<path d="' + d + '" fill="' + fill + '"' + (more || '') + '/>';
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  // A small seeded generator for the drawings (the same scene every time for a park and a day).
  function rng(seed) { let s = Math.abs(Math.floor(seed)) % 2147483648; return () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  const sceneOf = (team) => (team && team.scene) || DEFAULT;
  const has = (sp, k) => (sp.x || []).indexOf(k) >= 0;
  const spring = (v) => v.m === 4 || (v.m === 5 && v.d < 20);
  const summer = (v) => v.m >= 6 && v.m <= 8;
  const seedOf = (id) => (id || 'X').split('').reduce((a, ch, i) => a + ch.charCodeAt(0) * (i + 13), 0);
  // A rectangle as a sub-path, so a whole layer of shapes is one <path> (cheap to build and to draw).
  const rp = (x, y, w, h) => 'M' + f1(x) + ',' + f1(y) + 'h' + f1(Math.max(0, w)) + 'v' + f1(Math.max(0, h)) + 'h' + f1(-Math.max(0, w)) + 'Z';
  // How strongly the low sun catches edges (the same rule as the deck's rim light).
  const rimOf = (v) => (v.e > -3 && v.e < 26 ? Math.max(0, 0.85 - Math.abs(v.e - 5) / 24) : 0);
  // Buildings with depth (Session 48, the owner's note "more natural"): each block gets a shaded face away from the sun (the
  // right one in the morning, the left in the evening), a lit edge toward it at the low sun, a grid of dark glass by day and
  // lit windows (warm and a few cool) once the city's lights are on. The windows draw from their own generator, so the
  // shapes stay the same from day to night. Claude's defaults.
  function blocks(v, sc, seed, fill, o) {
    const rw = rng(seed), A = { b: '', s: '', l: '', w: '', c: '' }, sunL = !!v.morning, wins = (o && o.wins) || 1;
    return {
      add(x, y, w, h) {
        if (w <= 0 || h <= 0) return;
        A.b += rp(x, y, w, h);
        const fw = Math.max(1, w * 0.3);
        A.s += rp(sunL ? x + w - fw : x, y, fw, h);
        A.l += rp(sunL ? x : x + w - 0.9, y, 0.9, h);
        if (v.city && h > 9 * sc && w > 3) {
          const p = (v.late ? 0.1 : 0.32) * wins;
          for (let yy = y + 2.5 * sc; yy < y + h - 2; yy += 3.2 * sc) for (let xx = x + 0.9 * sc; xx < x + w - 1.6 * sc; xx += 2.6 * sc) {
            const q = rw();
            if (q < p) { if (q < p * 0.85) A.w += rp(xx, yy, 1.2 * sc, 1.4 * sc); else A.c += rp(xx, yy, 1.2 * sc, 1.4 * sc); }
          }
        }
      },
      out(glass, shadeA) {
        const rim = rimOf(v);
        return P(A.b, fill) + (glass ? P(A.b, glass) : '') + P(A.s, 'var(--night)', ' opacity="' + (shadeA || 0.22) + '"') +
          (rim > 0.05 ? P(A.l, 'var(--rim)', ' opacity="' + (rim * 0.7).toFixed(2) + '"') : '') +
          (A.w ? P(A.w, 'var(--lamp)', ' opacity=".62"') : '') + (A.c ? P(A.c, '#cfe0ff', ' opacity=".42"') : '');
      }
    };
  }

  // ---- The whole sky: clouds, stars, the moon ----
  // o (optional) = { w, h, avoid: [[x0, y0, x1, y1], ...] } in pixels: the sky's size and the words' boxes, so a bright cloud
  // never sits behind the hero's text (Claude's default, Session 47); a cloud with no clear place is left out.
  function sky(v, uid, id, o) {
    const r = rng(77), rc = rng(1000 + v.day * 7 + seedOf(id) * 13);
    const W = o && o.w, Hh = o && o.h, avoid = (o && o.avoid) || [];
    const clear = (x0, y0, x1, y1) => avoid.every((a) => x1 < a[0] - 8 || x0 > a[2] + 8 || y1 < a[1] - 6 || y0 > a[3] + 6);
    // Up to 12 tries: the first six in the usual band of the sky, then anywhere from a quarter down to two thirds.
    const place = (ext) => {
      for (let t = 0; t < 12; t++) {
        const x = ext.x0 + rc() * ext.x1, y = t < 6 ? ext.y0 + rc() * ext.y1 : 24 + rc() * 42;
        if (!W) return [x, y];
        const px = x / 100 * W, py = y / 100 * Hh;
        if (clear(px - ext.dx, py - ext.up, px + ext.dx, py + ext.down)) return [x, y];
      }
      return null;
    };
    let s = '<svg class="sk-stars" aria-hidden="true" width="100%" height="100%">';
    s += '<defs><filter id="cb' + uid + '" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="' + (v.e > 14 ? 2.2 : 4) + '"/></filter></defs>';
    s += '<g filter="url(#cb' + uid + ')" style="opacity:var(--cloud-a)">';
    if (v.e > 14) {
      for (let c = 0; c < 4; c++) { // cumulus: heaps of puffs on a flat base, lit from above
        const n = 4 + Math.floor(rc() * 4), w0 = 10 + rc() * 10;
        let puffs = '', top = 0;
        for (let k = 0; k < n; k++) {
          const px = (k - n / 2) * w0 * 0.9, pr = w0 * (0.7 + rc() * 0.7) * (1 - Math.abs(k - n / 2) / n);
          top = Math.max(top, pr * 1.5);
          puffs += '<circle cx="' + f1(px) + '" cy="' + f1(-pr * 0.5) + '" r="' + f1(pr) + '" style="fill:var(--cloud)"/>';
        }
        const at = place({ x0: 4, x1: 92, y0: 40, y1: 16, dx: n * w0 * 0.55 + 6, up: top + 6, down: 9 });
        if (!at) continue;
        s += '<svg x="' + f1(at[0]) + '%" y="' + f1(at[1]) + '%" overflow="visible">' + puffs;
        s += '<rect x="' + f1(-n * w0 * 0.55) + '" y="-2" width="' + f1(n * w0 * 1.1) + '" height="5" rx="2.5" style="fill:var(--cloud)" opacity=".9"/></svg>';
      }
    } else {
      for (let c = 0; c < 5; c++) { // streaks at sunset and at night, lit underneath by the low sun
        const rx = 40 + rc() * 110, ry = 2.5 + rc() * 4;
        const at = place({ x0: 0, x1: 100, y0: 34, y1: 24, dx: rx + 8, up: ry + 8, down: ry + 10 });
        if (!at) continue;
        s += '<svg x="' + f1(at[0]) + '%" y="' + f1(at[1]) + '%" overflow="visible"><ellipse rx="' + f1(rx) + '" ry="' + f1(ry) + '" style="fill:var(--cloud)"/>' +
          '<ellipse cy="3" rx="' + f1(rx * 0.8) + '" ry="' + f1(ry * 0.5) + '" style="fill:var(--cloud-lit)" opacity=".7"/></svg>';
      }
    }
    s += '</g><g style="opacity:var(--stars)">';
    for (let i = 0; i < 56; i++) {
      const tw = r() < 0.25 ? '<animate attributeName="opacity" values="1;.25;1" dur="' + (2 + r() * 3).toFixed(1) + 's" repeatCount="indefinite"/>' : '';
      s += '<circle cx="' + (r() * 100).toFixed(1) + '%" cy="' + (r() * 62).toFixed(1) + '%" r="' + (0.5 + r() * 0.9).toFixed(2) + '" fill="#fff" opacity="' + (0.4 + r() * 0.6).toFixed(2) + '">' + tw + '</circle>';
    }
    s += '</g>';
    // The moon: only its lit part (the bright limb and the terminator's half-ellipse), so the dark side is the night itself;
    // waxing lit on the right, waning on the left; its glow follows the phase.
    const ph = B3.sky.moonPhase(v.day), illum = (1 - Math.cos(2 * Math.PI * ph)) / 2, mr = 10, rx = Math.abs(Math.cos(2 * Math.PI * ph)) * mr;
    const cres = ph < 0.25 || ph > 0.75;
    const lit = 'M0,' + -mr + ' A' + mr + ',' + mr + ' 0 0 1 0,' + mr + ' A' + f1(rx) + ',' + mr + ' 0 0 ' + (cres ? 0 : 1) + ' 0,' + -mr + ' Z';
    s += '<svg x="88%" y="37%" overflow="visible" style="opacity:var(--moon)"><defs><radialGradient id="mg' + uid + '"><stop offset=".4" stop-color="#f3efe0" stop-opacity="' + (0.12 + 0.24 * illum).toFixed(2) + '"/><stop offset="1" stop-color="#f3efe0" stop-opacity="0"/></radialGradient></defs>' +
      '<circle cx="' + f1((ph < 0.5 ? 1 : -1) * (1 - illum) * 7) + '" r="' + f1(12 + 14 * illum) + '" fill="url(#mg' + uid + ')"/><path d="' + lit + '" fill="#f3efe0"' + (ph >= 0.5 ? ' transform="scale(-1,1)"' : '') + '/></svg>';
    return s + '</svg>';
  }

  // ---- Behind the deck ----
  // The far grandstand's height at its middle and its ends (px at scale 1); the city's horizon starts at the middle's roof.
  const STANDH = { classic: [22, 30], modern: [20, 34], open: [12, 18], roof: [20, 30], bleachers: [10, 14] };

  // The crowd: two tiles of specks (shirts and faces, a share in the team's color) of different sizes laid over each other, so
  // the repeat doesn't show. Claude's default.
  function crowd(uid, sc) {
    const cols = ['#d9cbb8', '#8d97aa', 'var(--sk-c0)', '#b49d86', '#eee8dc', 'var(--sk-c1)'];
    let out = '';
    for (const [id, w, h, n, seed] of [['c1', 23, 7, 16, 3], ['c2', 17, 5, 10, 8]]) {
      const r = rng(seed), hh = h * sc;
      out += '<pattern id="' + id + uid + '" width="' + w + '" height="' + f1(hh) + '" patternUnits="userSpaceOnUse">';
      for (let i = 0; i < n; i++) out += '<rect x="' + f1(r() * (w - 1)) + '" y="' + f1(r() * (hh - 1)) + '" width="1.1" height="1.2" fill="' + cols[Math.floor(r() * cols.length)] + '" opacity=".6"/>';
      out += '</pattern>';
    }
    return out;
  }

  function back(G, team, v, o) {
    const sp = sceneOf(team), sc = G.sc, W = G.W, uid = o.uid || 'x';
    G.uid = uid;
    const fb = G.roof - (STANDH[sp.stand || 'modern'][0] - 3) * sc;
    const r = rng(seedOf(team.id) * 31);
    let s = '<defs><radialGradient id="sun' + uid + '"><stop offset=".25" stop-color="var(--sun)" stop-opacity=".9"/><stop offset=".6" stop-color="var(--sun)" stop-opacity=".25"/><stop offset="1" stop-color="var(--sun)" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="dome' + uid + '"><stop offset="0" stop-color="var(--lamp)" stop-opacity=".32"/><stop offset="1" stop-color="var(--lamp)" stop-opacity="0"/></radialGradient>' +
      '<linearGradient id="wat' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--water-2)"/><stop offset="1" stop-color="var(--water)"/></linearGradient>' +
      // The haze at the horizon (the air between here and the city), the stand's shade toward its foot, dark glass by day.
      '<linearGradient id="hz' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-3)" stop-opacity="0"/><stop offset="1" stop-color="var(--sky-3)" stop-opacity="' + (v.e > -6 ? 0.5 : 0.3) + '"/></linearGradient>' +
      '<linearGradient id="sd' + uid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--night)" stop-opacity="0"/><stop offset="1" stop-color="var(--night)" stop-opacity=".5"/></linearGradient>' +
      '<pattern id="wg' + uid + '" width="' + f1(2.6 * sc) + '" height="' + f1(3.2 * sc) + '" patternUnits="userSpaceOnUse"><rect x="' + f1(0.6 * sc) + '" y="' + f1(0.8 * sc) + '" width="' + f1(1.3 * sc) + '" height="' + f1(1.6 * sc) + '" fill="var(--night)" opacity=".2"/></pattern>' +
      crowd(uid, sc) + '</defs>';
    // The sun, low over the horizon: rising on the left (east), setting on the right.
    if (v.sunUp) {
      const fr = clamp((v.min - v.rise) / (v.set - v.rise), 0, 1), sx = W * (0.5 - 0.44 * Math.cos(Math.PI * fr)), sy = fb - v.e * (fb - 14) / 30, rr = 13 * sc;
      s += '<g class="sk-sun"><circle cx="' + f1(sx) + '" cy="' + f1(sy) + '" r="' + f1(rr * 4) + '" fill="url(#sun' + uid + ')"/><circle cx="' + f1(sx) + '" cy="' + f1(sy) + '" r="' + f1(rr * 0.62) + '" fill="var(--sun)"/></g>';
    }
    // The glow of the lights over the park at night.
    if (v.lit && v.e < 0) s += '<ellipse cx="' + f1(W / 2) + '" cy="' + f1(G.roof - 20 * sc) + '" rx="' + f1(W * 0.6) + '" ry="' + f1(70 * sc) + '" fill="url(#dome' + uid + ')"/>';
    s += far(G, sp, v, r, fb, uid);
    s += stand(G, sp, v, o);
    s += trees(G, sp, v, r);
    return s;
  }

  function far(G, sp, v, r, fb, uid) {
    const W = G.W, sc = G.sc;
    let s = '';
    // The city: a hazier row of towers behind (bluer, fewer lights) and the main row in front, each block with its faces and
    // windows (blocks()); some tall ones step back at the top or carry a mast; the Strip's tops glow in neon.
    function towers(k, neon, behind) {
      const B = blocks(v, sc, seedOf(sp.h + k) + (behind ? 7 : 0), behind ? 'var(--far-2)' : 'var(--far)', { wins: behind ? 0.45 : 1 });
      const rn = rng(seedOf(sp.h) + (behind ? 91 : 5));
      let x = behind ? -4 * sc : 0, extra = '';
      while (x < W) {
        const w = (5 + r() * 12) * sc * (behind ? 0.85 : 1), core = Math.exp(-Math.pow((x / W - 0.32) / 0.15, 2)) + 0.5 * Math.exp(-Math.pow((x / W - 0.78) / 0.08, 2));
        const h = Math.min(80, 6 + r() * 14 + core * (18 + r() * 40)) * sc * k * (behind ? 1.12 : 1), bw = w - 0.8, top = fb - h;
        B.add(x, top, bw, h);
        const crown = r();
        if (h > 34 * sc && crown < 0.4) { // a setback, sometimes with a mast on it
          const cwid = bw * (0.45 + r() * 0.25), ch = (4 + r() * 8) * sc;
          B.add(x + (bw - cwid) / 2, top - ch, cwid, ch);
          if (r() < 0.5) extra += rp(x + bw / 2 - 0.5, top - ch - 7 * sc, 1, 7 * sc);
        } else if (h > 46 * sc && crown < 0.7) extra += rp(x + bw / 2 - 0.6, top - 8 * sc, 1.2, 8 * sc);
        if (neon && v.city && rn() < 0.6) B.neon = (B.neon || '') + '<rect x="' + f1(x) + '" y="' + f1(top) + '" width="' + f1(bw) + '" height="2" fill="' + (rn() < 0.6 ? 'var(--sk-c0)' : 'var(--lamp)') + '" opacity=".85"/>';
        x += w;
      }
      return B.out(behind ? null : 'url(#wg' + uid + ')', behind ? 0.12 : 0.24) + (extra ? P(extra, behind ? 'var(--far-2)' : 'var(--far)') : '') + (B.neon || '');
    }
    function ridge(lo, hi, stepLo, stepHi, smooth) {
      let x = -10, d = 'M-10,' + f1(fb);
      const pts = [];
      while (x < W + 10) { pts.push([x, fb - (lo + r() * (hi - lo)) * sc]); x += (stepLo + r() * (stepHi - stepLo)) * sc; }
      pts.push([W + 10, fb - lo * sc]);
      if (smooth) {
        d += ' L' + f1(pts[0][0]) + ',' + f1(pts[0][1]);
        for (let i = 1; i < pts.length; i++) d += ' Q' + f1(pts[i - 1][0]) + ',' + f1(pts[i - 1][1]) + ' ' + f1((pts[i - 1][0] + pts[i][0]) / 2) + ',' + f1((pts[i - 1][1] + pts[i][1]) / 2);
        d += ' L' + f1(W + 10) + ',' + f1(pts[pts.length - 1][1]);
      } else for (const p of pts) d += ' L' + f1(p[0]) + ',' + f1(p[1]);
      return { d: d + ' L' + f1(W + 10) + ',' + f1(fb) + ' Z', pts: pts };
    }
    // The slopes turned from the sun in shade (facing east in the evening, west in the morning).
    function facets(pts, a) {
      let d = '';
      for (let i = 1; i < pts.length; i++) {
        const p = pts[i - 1], q = pts[i], rising = q[1] < p[1];
        if (rising !== !!v.morning) d += 'M' + f1(p[0]) + ',' + f1(p[1]) + 'L' + f1(q[0]) + ',' + f1(q[1]) + 'L' + f1(q[0]) + ',' + f1(fb) + 'L' + f1(p[0]) + ',' + f1(fb) + 'Z';
      }
      return d ? P(d, 'var(--night)', ' opacity="' + a + '"') : '';
    }
    const h = sp.h;
    if (has(sp, 'volcano')) s += X.volcano(G, v, r, fb);
    if (h === 'mountains' || h === 'desert') {
      const hi = h === 'mountains' ? 1 : 0.55, b = ridge(20 * hi, 74 * hi, 10, 34), f = ridge(10 * hi, 46 * hi, 9, 26);
      s += P(b.d, 'var(--far-2)') + facets(b.pts, 0.16);
      if (h === 'mountains') for (const p of b.pts) if (fb - p[1] > 52 * sc) s += P('M' + f1(p[0] - 7 * sc) + ',' + f1(p[1] + 7 * sc) + ' L' + f1(p[0]) + ',' + f1(p[1]) + ' L' + f1(p[0] + 7 * sc) + ',' + f1(p[1] + 7 * sc) + ' l-3,-1.5 l-2.5,2 l-2,-1.6 Z', 'var(--snow)');
      s += P(f.d, 'var(--far)') + facets(f.pts, 0.2);
    } else if (h === 'mesas') {
      for (const [k, fill] of [[0.9, 'var(--far-2)'], [0.6, 'var(--far)']]) {
        let x = -20;
        while (x < W) {
          const mw = (30 + r() * 70) * sc, mh = (14 + r() * 34) * sc * k, sl = (6 + r() * 6) * sc;
          s += P('M' + f1(x) + ',' + f1(fb) + ' L' + f1(x + sl) + ',' + f1(fb - mh) + ' L' + f1(x + mw - sl) + ',' + f1(fb - mh) + ' L' + f1(x + mw) + ',' + f1(fb) + ' Z', fill);
          x += mw + r() * 30 * sc;
        }
      }
    } else if (h === 'ridges') { // the Blue Ridge: layer after layer, bluer with distance
      for (const [k, fill] of [[46, 'var(--far-2)'], [34, 'var(--far)'], [22, 'var(--mid-2)']]) s += P(ridge(k * 0.5, k, 30, 60, true).d, fill);
    } else if (h === 'forest') {
      for (let x = 0; x < W; x += 5 * sc) { const th = (10 + r() * 14) * sc; s += P('M' + f1(x - 4 * sc) + ',' + f1(fb) + ' L' + f1(x) + ',' + f1(fb - th) + ' L' + f1(x + 4 * sc) + ',' + f1(fb) + ' Z', 'var(--far)'); }
    } else if (h === 'hills') {
      s += P(ridge(12, 40, 40, 80, true).d, 'var(--far-2)');
    } else if (h === 'plains') {
      let d = 'M0,' + f1(fb);
      for (let x = 0; x <= W; x += 6) d += ' L' + x + ',' + f1(fb - (5 + Math.sin(x / 23) * 1.5 + (r() < 0.25 ? 3 + r() * 3 : 0)) * sc);
      s += P(d + ' L' + f1(W) + ',' + f1(fb) + ' Z', 'var(--far)');
    }
    if (h === 'towers') s += towers((sp.k || 1) * 0.92, false, true) + towers(sp.k || 1, false);
    if (sp.k2 === 'towers') s += towers(sp.k || 0.6, false);
    if (sp.k2 === 'neon') s += towers(sp.k || 0.9, true);
    s += R(0, fb - 70 * sc, W, 70 * sc + 1, 'url(#hz' + uid + ')');
    s += R(0, fb, W, G.roof - fb, 'var(--far)');
    for (const k of sp.x || []) if (k !== 'volcano' && X[k]) s += X[k](G, v, r, fb, uid);
    if (sp.quirk && Q[sp.quirk] && Q[sp.quirk].far) s += Q[sp.quirk].far(G, v, r, fb);
    return s;
  }

  // The landmark-type elements (still parts; what moves is in life()).
  const X = {
    lake: (G, v, r, fb, uid) => { // open water in front of the city, reflecting the sky, with glints
      const W = G.W, sc = G.sc, y = fb + 2 * sc;
      let s = R(0, y, W, 14 * sc, uid ? 'url(#wat' + uid + ')' : 'var(--water)');
      for (let i = 0; i < 24; i++) s += R(r() * W, y + 2 + r() * 10 * sc, 6 + r() * 16, 0.8, v.city ? 'var(--lamp)' : 'var(--water-2)', ' opacity="' + (v.city ? 0.35 : 0.6) + '"');
      return s;
    },
    river: (G, v, r, fb, uid) => X.lake(G, v, r, fb, uid),
    harbor: (G, v, r, fb, uid) => { // water, ships' masts and a container crane
      const W = G.W, sc = G.sc, x = W * 0.62;
      let s = X.lake(G, v, r, fb, uid);
      for (let i = 0; i < 5; i++) {
        const mx = x + i * 9 * sc + r() * 4;
        s += R(mx, fb - 22 * sc, 1, 24 * sc, 'var(--far)') + P('M' + f1(mx + 1) + ',' + f1(fb - 20 * sc) + ' l' + f1(7 * sc) + ',' + f1(16 * sc) + ' h' + f1(-7 * sc) + ' Z', 'var(--far)');
        if (v.city) s += R(mx - 0.5, fb - 23 * sc, 2, 2, '#ff6b5a');
      }
      const cx = W * 0.9;
      return s + R(cx, fb - 40 * sc, 2.5 * sc, 40 * sc, 'var(--far)') + R(cx + 12 * sc, fb - 40 * sc, 2.5 * sc, 40 * sc, 'var(--far)') + R(cx - 14 * sc, fb - 42 * sc, 40 * sc, 3 * sc, 'var(--far)');
    },
    watertower: (G, v, r, fb) => {
      const x = G.W * 0.18, sc = G.sc;
      return '<rect x="' + f1(x - 7 * sc) + '" y="' + f1(fb - 34 * sc) + '" width="' + f1(14 * sc) + '" height="' + f1(9 * sc) + '" rx="' + f1(4 * sc) + '" fill="var(--far)"/>' +
        P('M' + f1(x - 5 * sc) + ',' + f1(fb - 26 * sc) + ' L' + f1(x - 7 * sc) + ',' + f1(fb) + ' M' + f1(x + 5 * sc) + ',' + f1(fb - 26 * sc) + ' L' + f1(x + 7 * sc) + ',' + f1(fb), 'none', ' stroke="var(--far)" stroke-width="1.4"');
    },
    pagoda: (G, v, r, fb) => { // a race track's timing tower, stacked roofs, with the checkered flag
      const x = G.W * 0.6, sc = G.sc;
      let s = '';
      for (let i = 0; i < 4; i++) { const y = fb - (14 + i * 9) * sc, w = (26 - i * 5) * sc; s += R(x - w / 2, y, w, 9 * sc, 'var(--far)') + R(x - w / 2 - 3 * sc, y - 1.5 * sc, w + 6 * sc, 2 * sc, 'var(--far)'); }
      s += R(x - 0.5, fb - 62 * sc, 1, 12 * sc, 'var(--far)');
      for (let a = 0; a < 3; a++) for (let b = 0; b < 2; b++) s += R(x + 0.5 + a * 2.4 * sc, fb - 62 * sc + b * 2.4 * sc, 2.4 * sc, 2.4 * sc, (a + b) % 2 ? 'var(--far)' : 'var(--snow)');
      return s + X.watertower(G, v, r, fb);
    },
    rowhouses: (G, v, r, fb) => { // a row of narrow houses with chimneys
      const sc = G.sc;
      const B = blocks(v, sc, 21, 'var(--far)', { wins: 1.4 });
      let s = '', x = G.W * 0.02;
      while (x < G.W * 0.3) {
        const w = 9 * sc, h = (16 + r() * 4) * sc;
        B.add(x, fb - h, w - 0.6, h);
        s += R(x + w * 0.6, fb - h - 4 * sc, 2 * sc, 4 * sc, 'var(--far)');
        x += w;
      }
      return B.out(null, 0.26) + s;
    },
    signs: (G, v, r, fb) => { // honky-tonk signs, glowing at night
      const sc = G.sc, cols = ['#ff5a5a', '#ffd34d', '#5ad1ff', '#ff7ad9', '#7dff8a'];
      let s = '';
      for (let i = 0; i < 7; i++) {
        const x = G.W * (0.12 + i * 0.045), h = (14 + r() * 12) * sc;
        s += R(x, fb - h, 3 * sc, h, 'var(--far)') + R(x - 1, fb - h, 3 * sc + 2, 8 * sc, v.city ? cols[i % 5] : 'var(--far)', v.city ? ' opacity=".85"' : '');
      }
      return s;
    },
    stacks: (G, v, r, fb) => {
      const sc = G.sc;
      let s = '';
      for (let i = 0; i < 4; i++) {
        const x = G.W * (0.64 + i * 0.05), h = (40 + r() * 16) * sc;
        s += R(x, fb - h, 4 * sc, h, 'var(--far)') + R(x - 1, fb - h, 4 * sc + 2, 2, 'var(--far)');
        if (v.city) s += R(x, fb - h + 4, 4 * sc, 1.2, '#ff6b5a', ' opacity=".8"');
      }
      return s + R(G.W * 0.6, fb - 18 * sc, G.W * 0.26, 18 * sc, 'var(--far)');
    },
    smokehouse: (G, v, r, fb) => {
      const x = G.W * 0.7, sc = G.sc;
      return R(x, fb - 16 * sc, 22 * sc, 16 * sc, 'var(--far)') + P('M' + f1(x - 2 * sc) + ',' + f1(fb - 16 * sc) + ' l' + f1(13 * sc) + ',' + f1(-8 * sc) + ' l' + f1(13 * sc) + ',' + f1(8 * sc) + ' Z', 'var(--far)') + R(x + 16 * sc, fb - 30 * sc, 4 * sc, 14 * sc, 'var(--far)');
    },
    oven: (G, v, r, fb) => {
      const x = G.W * 0.72, sc = G.sc;
      return R(x, fb - 50 * sc, 7 * sc, 50 * sc, 'var(--far)') + R(x - 1, fb - 50 * sc, 7 * sc + 2, 3, 'var(--far)') + (v.city ? R(x, fb - 47 * sc, 7 * sc, 2, '#ff8a3d', ' opacity=".9"') : '');
    },
    silos: (G, v, r, fb) => { // a barn's roofline, silos with domes
      const sc = G.sc, x = G.W * 0.64;
      let s = P('M' + f1(x) + ',' + f1(fb) + ' v' + f1(-14 * sc) + ' l' + f1(8 * sc) + ',' + f1(-8 * sc) + ' h' + f1(14 * sc) + ' l' + f1(8 * sc) + ',' + f1(8 * sc) + ' v' + f1(14 * sc) + ' Z', 'var(--far)');
      for (let i = 0; i < 3; i++) { const sx = x + (34 + i * 10) * sc, h = (30 + i * 4) * sc; s += R(sx, fb - h, 8 * sc, h, 'var(--far)') + '<circle cx="' + f1(sx + 4 * sc) + '" cy="' + f1(fb - h) + '" r="' + f1(4 * sc) + '" fill="var(--far)"/>'; }
      return s;
    },
    bridge: (G, v, r, fb) => { // a suspension bridge: two towers, the main cable's curve, the deck
      const W = G.W, sc = G.sc, a = W * 0.58, b = W * 0.86, th = 58 * sc;
      let s = R(W * 0.5, fb - 12 * sc, W * 0.46, 2.5 * sc, 'var(--far)');
      for (const x of [a, b]) s += R(x - 2 * sc, fb - th, 4 * sc, th, 'var(--far)') + R(x - 3 * sc, fb - th * 0.7, 6 * sc, 1.6 * sc, 'var(--far)') + R(x - 3 * sc, fb - th * 0.4, 6 * sc, 1.6 * sc, 'var(--far)');
      const c = 'M' + f1(W * 0.5) + ',' + f1(fb - 12 * sc) + ' Q' + f1((W * 0.5 + a) / 2) + ',' + f1(fb - th * 0.6) + ' ' + f1(a) + ',' + f1(fb - th) + ' Q' + f1((a + b) / 2) + ',' + f1(fb - 12 * sc) + ' ' + f1(b) + ',' + f1(fb - th) +
        ' Q' + f1((b + W) / 2) + ',' + f1(fb - th * 0.6) + ' ' + f1(W * 0.98) + ',' + f1(fb - 12 * sc);
      s += P(c, 'none', ' stroke="var(--far)" stroke-width="1.4"');
      if (v.city) for (let i = 0; i < 14; i++) s += R(W * 0.5 + i * W * 0.034, fb - 13 * sc, 1.4, 1.4, 'var(--lamp)', ' opacity=".7"');
      return s;
    },
    truss: (G, v, r, fb) => { // a steel truss bridge over the river
      const sc = G.sc, x0 = G.W * 0.05, x1 = G.W * 0.4, y = fb - 6 * sc, h = 14 * sc;
      let d = '';
      for (let x = x0; x < x1; x += 10 * sc) d += ' M' + f1(x) + ',' + f1(y) + ' L' + f1(x + 5 * sc) + ',' + f1(y - h) + ' L' + f1(x + 10 * sc) + ',' + f1(y);
      return R(x0, y, x1 - x0, 2 * sc, 'var(--far)') + P(d + ' M' + f1(x0 + 5 * sc) + ',' + f1(y - h) + ' H' + f1(x1 - 5 * sc), 'none', ' stroke="var(--far)" stroke-width="1.3"');
    },
    archbridge: (G, v, r, fb) => { // a low bridge of arches over the river, where the bats live
      const sc = G.sc, x0 = G.W * 0.54, x1 = G.W * 0.84, y = fb - 10 * sc, aw = 14 * sc;
      let s = R(x0, y, x1 - x0, 3 * sc, 'var(--far)');
      for (let x = x0; x < x1; x += aw) s += P('M' + f1(x) + ',' + f1(y + 3 * sc) + ' v' + f1(7 * sc) + ' h' + f1(2 * sc) + ' a' + f1(aw / 2 - 2 * sc) + ',' + f1(5 * sc) + ' 0 0 1 ' + f1(aw - 4 * sc) + ',0 h' + f1(2 * sc) + ' v' + f1(-7 * sc) + ' Z', 'var(--far)');
      return s + X.lake(G, v, r, fb, null);
    },
    freeway: (G, v, r, fb) => { // an interchange's ramps on pillars
      const W = G.W, sc = G.sc, y = fb - 14 * sc;
      let s = R(W * 0.45, y, W * 0.55, 2.5 * sc, 'var(--far)');
      s += P('M' + f1(W * 0.55) + ',' + f1(fb) + ' Q' + f1(W * 0.7) + ',' + f1(fb - 34 * sc) + ' ' + f1(W * 0.9) + ',' + f1(fb - 22 * sc), 'none', ' stroke="var(--far)" stroke-width="' + f1(2.5 * sc) + '"');
      for (let x = W * 0.47; x < W; x += 22 * sc) s += R(x, y, 2 * sc, fb - y, 'var(--far)');
      return s;
    },
    stringlights: (G, v, r, fb) => { // food-truck string lights swagging between poles
      if (!v.city) return '';
      const W = G.W, sc = G.sc, cols = ['#ffd34d', '#ff7a5a', '#7dd3ff', '#9dff7a'];
      let s = '';
      for (let p = 0; p < 4; p++) {
        const x0 = W * (0.1 + p * 0.07), x1 = x0 + W * 0.07, y0 = fb - 18 * sc;
        for (let i = 0; i <= 8; i++) { const t = i / 8; s += '<circle cx="' + f1(x0 + (x1 - x0) * t) + '" cy="' + f1(y0 + Math.sin(Math.PI * t) * 6 * sc) + '" r="1.2" fill="' + cols[(i + p) % 4] + '"/>'; }
      }
      return s;
    },
    volcano: (G, v, r, fb) => { // a lone snow-capped volcano far beyond the city
      const sc = G.sc, x = G.W * 0.7, h = 70 * sc, w = 90 * sc;
      return P('M' + f1(x - w) + ',' + f1(fb) + ' Q' + f1(x - w * 0.35) + ',' + f1(fb - h * 0.6) + ' ' + f1(x - 7 * sc) + ',' + f1(fb - h) + ' h' + f1(14 * sc) + ' Q' + f1(x + w * 0.35) + ',' + f1(fb - h * 0.6) + ' ' + f1(x + w) + ',' + f1(fb) + ' Z', 'var(--far-2)') +
        P('M' + f1(x - 20 * sc) + ',' + f1(fb - h * 0.74) + ' L' + f1(x - 7 * sc) + ',' + f1(fb - h) + ' h' + f1(14 * sc) + ' L' + f1(x + 20 * sc) + ',' + f1(fb - h * 0.74) + ' l-6,3 l-5,-3 l-5,4 l-5,-4 l-5,3 l-5,-3 Z', 'var(--snow)');
    },
    coaster: (G, v, r, fb) => { // a roller coaster's lift hill, drop and loop, bulbs lit at night
      const sc = G.sc, x0 = G.W * 0.6, d = coasterPath(G.W, sc, fb);
      let s = P(d, 'none', ' stroke="var(--far)" stroke-width="1.6"');
      for (let x = x0; x < x0 + G.W * 0.3; x += 8 * sc) s += R(x, fb - 30 * sc, 1, 30 * sc, 'var(--far)', ' opacity=".8"');
      if (v.city) s += P(d, 'none', ' stroke="var(--lamp)" stroke-width="1.4" stroke-dasharray="0.5 5" stroke-linecap="round" opacity=".75"');
      return s;
    },
    storm: (G, v, r, fb) => { // a supercell's anvil far over the plains
      const sc = G.sc, x = G.W * 0.78, b = fb - 30 * sc;
      return P('M' + f1(x - 40 * sc) + ',' + f1(b) + ' Q' + f1(x - 34 * sc) + ',' + f1(b - 50 * sc) + ' ' + f1(x - 10 * sc) + ',' + f1(b - 72 * sc) + ' Q' + f1(x - 60 * sc) + ',' + f1(b - 80 * sc) + ' ' + f1(x - 70 * sc) + ',' + f1(b - 86 * sc) +
        ' H' + f1(x + 80 * sc) + ' Q' + f1(x + 50 * sc) + ',' + f1(b - 78 * sc) + ' ' + f1(x + 20 * sc) + ',' + f1(b - 70 * sc) + ' Q' + f1(x + 42 * sc) + ',' + f1(b - 40 * sc) + ' ' + f1(x + 40 * sc) + ',' + f1(b) + ' Z', 'var(--far-2)', ' opacity=".9"') +
        R(x - 40 * sc, b, 80 * sc, fb - b, 'var(--far-2)', ' opacity=".35"');
    }
  };
  function coasterPath(W, sc, fb) {
    const x0 = W * 0.6;
    return 'M' + f1(x0) + ',' + f1(fb - 4 * sc) + ' L' + f1(x0 + 28 * sc) + ',' + f1(fb - 62 * sc) + ' Q' + f1(x0 + 34 * sc) + ',' + f1(fb - 66 * sc) + ' ' + f1(x0 + 40 * sc) + ',' + f1(fb - 56 * sc) +
      ' L' + f1(x0 + 60 * sc) + ',' + f1(fb - 8 * sc) + ' Q' + f1(x0 + 70 * sc) + ',' + f1(fb - 2 * sc) + ' ' + f1(x0 + 84 * sc) + ',' + f1(fb - 16 * sc) + ' A' + f1(14 * sc) + ',' + f1(14 * sc) + ' 0 1 1 ' + f1(x0 + 88 * sc) + ',' + f1(fb - 14 * sc) +
      ' Q' + f1(x0 + 100 * sc) + ',' + f1(fb - 2 * sc) + ' ' + f1(x0 + 116 * sc) + ',' + f1(fb - 24 * sc) + ' L' + f1(x0 + W * 0.3) + ',' + f1(fb - 10 * sc);
  }

  // ---- The far grandstand, by style ----
  // Session 48 (the owner's note, "more natural"): a stand with its parts, not one flat shape: the seats in the team's color,
  // the crowd (full in the stadium's hours, a scattering otherwise), rows following the stand's line, aisles, the concourse
  // between the tiers with its railing (lit at night), shade toward the foot, the canopy's shadow on the top rows. Claude's
  // defaults.
  function stand(G, sp, v, o) {
    const W = G.W, sc = G.sc, base = G.roof, st = STANDH[sp.stand] ? sp.stand : 'modern', N = 64, q = sp.quirk, uid = o.uid || 'x';
    const lo = STANDH[st][0], hi = STANDH[st][1];
    const topAt = (x) => {
      const u = Math.abs(x / W - 0.5) * 2;
      return base - (lo + (hi - lo) * (q === 'ravine' ? u : u * u)) * sc;
    };
    const line = (dy) => { let d = ''; for (let i = 0; i <= N; i++) { const x = W * i / N; d += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - dy); } return d; };
    // The seats start under the arcade or the canopy; f (0 .. 1) runs from there to the stand's foot.
    const seatTop = (st === 'classic' ? 14 : st === 'modern' || st === 'roof' ? 2.5 : 1.2) * sc;
    const seatAt = (x, f) => { const y0 = topAt(x) + seatTop; return y0 + f * (base - y0); };
    const row = (f, dy) => { let d = ''; for (let i = 0; i <= 24; i++) { const x = W * i / 24; d += (i ? 'L' : 'M') + f1(x) + ',' + f1(seatAt(x, f) + (dy || 0)); } return d; };
    const rim = rimOf(v), tiers = st !== 'bleachers' && st !== 'open';
    let s = '', d = 'M0,' + f1(base);
    if (st === 'bleachers') for (let x = 0; x <= W; x += 8 * sc) d += ' L' + f1(x) + ',' + f1(topAt(x)) + ' L' + f1(x + 8 * sc) + ',' + f1(topAt(x));
    else for (let i = 0; i <= N; i++) { const x = W * i / N; d += ' L' + f1(x) + ',' + f1(topAt(x)); }
    d += ' L' + f1(W) + ',' + f1(base) + ' Z';
    s += P(d, 'var(--mid)');
    s += P(d, 'var(--sk-c0)', ' opacity="' + (v.lit ? 0.2 : 0.13) + '"'); // the seats, in the team's (softened) first color
    const full = v.game ? 0.95 : 0.22;
    s += P(d, 'url(#c1' + uid + ')', ' opacity="' + full + '"') + P(d, 'url(#c2' + uid + ')', ' opacity="' + full * 0.8 + '"');
    // Rows and aisles.
    const nRows = Math.max(3, Math.round((lo * sc - seatTop) / (2.6 * sc)));
    let rows = '';
    for (let k = 1; k < nRows; k++) rows += row(k / nRows);
    s += P(rows, 'none', ' stroke="var(--night)" stroke-width=".6" opacity=".3"');
    let aisles = '';
    for (let x = 13 * sc; x < W; x += 26 * sc) aisles += 'M' + f1(x) + ',' + f1(seatAt(x, 0)) + 'V' + f1(base);
    s += P(aisles, 'none', ' stroke="var(--night)" stroke-width="' + f1(0.9 * sc) + '" opacity=".28"');
    // The concourse between the tiers, its railing in front, and the light from its openings after dark.
    if (tiers) {
      s += P(row(0.48), 'none', ' stroke="var(--night)" stroke-width="' + f1(2.4 * sc) + '" opacity=".5"');
      if (v.lit || v.city) s += P(row(0.48), 'none', ' stroke="var(--lamp)" stroke-width="' + f1(1.1 * sc) + '" stroke-dasharray="' + f1(2.5 * sc) + ' ' + f1(3.5 * sc) + '" opacity="' + (v.lit ? 0.6 : 0.3) + '"');
      s += P(row(0.48, -1.6 * sc), 'none', ' stroke="' + (rim > 0.05 ? 'var(--rim)' : '#ffffff') + '" stroke-width=".6" opacity="' + (rim > 0.05 ? (0.3 + rim * 0.4).toFixed(2) : 0.14) + '"');
    }
    // The rail along the front of the top rows.
    s += P(row(0, -0.6), 'none', ' stroke="' + (rim > 0.05 ? 'var(--rim)' : '#ffffff') + '" stroke-width=".5" stroke-dasharray="' + f1(0.6) + ' ' + f1(1.8 * sc) + '" opacity="' + (rim > 0.05 ? (0.25 + rim * 0.4).toFixed(2) : 0.12) + '"');
    s += P(d, 'url(#sd' + uid + ')');
    if (st === 'classic') { // an arcade of arches along the top, glowing from the concourse at night
      let arch = '';
      for (let x = 6; x < W - 6; x += 11 * sc) {
        const ty = topAt(x) + 4 * sc;
        arch += 'M' + f1(x) + ',' + f1(ty + 9 * sc) + ' v' + f1(-6 * sc) + ' a' + f1(3 * sc) + ',' + f1(3 * sc) + ' 0 0 1 ' + f1(6 * sc) + ',0 v' + f1(6 * sc) + ' Z';
      }
      s += P(arch, v.lit ? 'var(--lamp)' : 'var(--mid-2)', v.lit ? ' opacity=".42"' : '');
      if (!v.lit) s += P(arch, 'var(--night)', ' opacity=".35" transform="translate(' + f1(v.morning ? 1.2 * sc : -1.2 * sc) + ' 0)"'); // the arches' depth
      s += P(line(1.5 * sc), 'none', ' stroke="var(--mid)" stroke-width="' + f1(3 * sc) + '"');
      s += P(line(3 * sc), 'none', ' stroke="' + (rim > 0.05 ? 'var(--rim)' : 'var(--mid-2)') + '" stroke-width=".8" opacity="' + (rim > 0.05 ? (0.4 + rim * 0.5).toFixed(2) : 0.8) + '"'); // the cornice
    } else if (st === 'modern' || st === 'roof') { // a roof canopy floating on struts
      let top = '', under = '', edge = '';
      for (let i = 0; i <= N; i++) {
        const x = W * i / N, swell = st === 'modern' ? 1 + 0.6 * Math.sin(Math.PI * i / N) : 1;
        top += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - 8 * sc * swell);
        under = ' L' + f1(x) + ',' + f1(topAt(x) - 5.5 * sc) + under;
        edge += (i ? ' L' : 'M') + f1(x) + ',' + f1(topAt(x) - 5.5 * sc);
      }
      s += P(line(-2.5 * sc), 'none', ' stroke="var(--night)" stroke-width="' + f1(4 * sc) + '" opacity=".3"'); // its shadow on the top rows
      let struts = '';
      for (let x = 4; x < W; x += 24 * sc) struts += 'M' + f1(x) + ',' + f1(topAt(x) + 1) + 'V' + f1(topAt(x) - 6) + 'M' + f1(x) + ',' + f1(topAt(x) - 1) + 'L' + f1(x + 8 * sc) + ',' + f1(topAt(x + 8 * sc) - 6.5 * sc);
      s += P(struts, 'none', ' stroke="var(--mid)" stroke-width="1.2"');
      s += P(top + under + ' Z', 'var(--mid)');
      s += P(edge, 'none', ' stroke="' + (v.lit ? 'var(--lamp)' : 'var(--mid-2)') + '" stroke-width="1" opacity="' + (v.lit ? 0.55 : 0.7) + '"'); // the canopy's underside
      if (rim > 0.05) s += P(top, 'none', ' stroke="var(--rim)" stroke-width=".8" opacity="' + (0.35 + rim * 0.5).toFixed(2) + '"');
      if (st === 'roof') { // the retractable roof's arch, its panels open
        const ax0 = W * 0.08, ax1 = W * 0.92, ay = base - (hi + 34) * sc - 30 * sc, y0 = topAt(ax0) - 8 * sc, y1 = topAt(ax1) - 8 * sc;
        s += P('M' + f1(ax0) + ',' + f1(y0) + ' Q' + f1(W / 2) + ',' + f1(ay) + ' ' + f1(ax1) + ',' + f1(y1), 'none', ' stroke="var(--mid)" stroke-width="' + f1(4 * sc) + '"');
        if (rim > 0.05) s += P('M' + f1(ax0) + ',' + f1(y0 - 2 * sc) + ' Q' + f1(W / 2) + ',' + f1(ay - 2 * sc) + ' ' + f1(ax1) + ',' + f1(y1 - 2 * sc), 'none', ' stroke="var(--rim)" stroke-width=".7" opacity="' + (0.3 + rim * 0.4).toFixed(2) + '"');
        let ribs = '';
        for (let k = 1; k < 8; k++) {
          const t = k / 8, bx = (1 - t) * (1 - t) * ax0 + 2 * (1 - t) * t * W / 2 + t * t * ax1, by = (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * ay + t * t * y1;
          ribs += rp(bx - 0.6, by, 1.2, topAt(bx) - by - 6 * sc);
        }
        s += P(ribs, 'var(--mid)', ' opacity=".7"');
      }
    } else if (rim > 0.05) s += P(line(0.3), 'none', ' stroke="var(--rim)" stroke-width=".7" opacity="' + (0.3 + rim * 0.4).toFixed(2) + '"');
    // The lights under the overhang, along the upper rows, when the stadium is lit.
    if (v.lit) for (let k = 0; k < 2; k++) s += P(row(0.12 + k * 0.62), 'none', ' stroke="var(--lamp)" stroke-width="1" stroke-dasharray="1.6 4.4" opacity="' + (0.32 - k * 0.1) + '"');
    // Dressing for Opening Day and the Fourth of July: bunting in the team's colors along the grandstand's front.
    if (o.bunting) for (let x = 6; x < W - 10; x += 16 * sc) {
      const by = topAt(x) + 2 * sc;
      s += P('M' + f1(x) + ',' + f1(by) + ' a' + f1(8 * sc) + ',' + f1(5 * sc) + ' 0 0 0 ' + f1(16 * sc) + ',0 Z', 'var(--sk-c0)') + P('M' + f1(x + 3 * sc) + ',' + f1(by) + ' a' + f1(5 * sc) + ',' + f1(3 * sc) + ' 0 0 0 ' + f1(10 * sc) + ',0 Z', 'var(--sk-c1)');
    }
    if (q && Q[q] && Q[q].mid) s += Q[q].mid(G, v, topAt);
    // The division's standings flags on the roof: one pole a team, in standings order, the leader's the tallest.
    if (o.flags) o.flags.forEach((f, k) => {
      const fx = W * 0.06 + k * 11 * sc, ph = (25 - k * 3.2) * sc, py = topAt(fx) - 8 * sc - ph;
      s += R(fx - 0.5, py, 1, ph, 'var(--mid)');
      s += '<path d="M' + f1(fx + 0.5) + ',' + f1(py) + ' l' + f1(9 * sc) + ',' + f1(2.6 * sc) + ' l' + f1(-9 * sc) + ',' + f1(2.6 * sc) + ' Z" fill="' + f[0] + '">' +
        (o.calm ? '' : '<animateTransform attributeName="transform" type="skewY" values="0;-4;0;3;0" dur="' + (3 + k * 0.4) + 's" repeatCount="indefinite"/>') + '</path>';
      s += R(fx + 0.5, py + 4.2 * sc, 3 * sc, sc, f[1]);
    });
    G.topAt = topAt;
    return s;
  }

  // ---- Trees at the grandstand's ends ----
  function trees(G, sp, v, r) {
    const W = G.W, sc = G.sc, base = G.roof, t = sp.trees;
    if (!t) return '';
    let s = '';
    const spots = [];
    for (let i = 0; i < 7; i++) spots.push(r() < 0.5 ? r() * W * 0.18 : W - r() * W * 0.18);
    const blossom = spring(v), fruit = summer(v);
    for (const x of spots) {
      const h = (22 + r() * 18) * sc;
      if (t === 'palms') {
        const lean = (r() - 0.5) * 10 * sc, tx = x + lean, ty = base - h * 1.4;
        s += P('M' + f1(x) + ',' + f1(base) + ' Q' + f1(x + lean * 0.3) + ',' + f1(base - h * 0.7) + ' ' + f1(tx) + ',' + f1(ty), 'none', ' stroke="var(--mid)" stroke-width="' + f1(1.8 * sc) + '"');
        for (let a = 0; a < 7; a++) {
          const ang = -Math.PI * (0.1 + a * 0.13), len = 11 * sc;
          s += P('M' + f1(tx) + ',' + f1(ty) + ' q' + f1(Math.cos(ang) * len * 0.6) + ',' + f1(Math.sin(ang) * len * 0.6 - 3) + ' ' + f1(Math.cos(ang) * len) + ',' + f1(Math.sin(ang) * len * 0.5 + 4), 'none', ' stroke="var(--mid)" stroke-width="' + f1(1.6 * sc) + '" stroke-linecap="round"');
        }
      } else if (t === 'pines') { // tiers of boughs, the side toward the sun a shade lighter
        for (let l = 0; l < 4; l++) {
          const w = (9 - l * 1.8) * sc, y = base - l * h * 0.24, sx = v.morning ? -w : w;
          s += P('M' + f1(x - w) + ',' + f1(y) + ' L' + f1(x) + ',' + f1(y - h * 0.42) + ' L' + f1(x + w) + ',' + f1(y) + ' Z', 'var(--mid)');
          s += P('M' + f1(x) + ',' + f1(y - h * 0.42) + ' L' + f1(x + sx) + ',' + f1(y) + ' L' + f1(x) + ',' + f1(y) + ' Z', 'var(--mid-2)', ' opacity=".55"');
        }
      } else if (t === 'saguaro') {
        const cw = 3.4 * sc, arm = ' stroke="var(--mid)" stroke-width="' + f1(cw * 0.85) + '" stroke-linecap="round" stroke-linejoin="round"';
        s += R(x - cw / 2, base - h * 1.2, cw, h * 1.2, 'var(--mid)', ' rx="' + f1(cw / 2) + '"');
        s += P('M' + f1(x - cw / 2) + ',' + f1(base - h * 0.5) + ' h' + f1(-5 * sc) + ' v' + f1(-h * 0.35), 'none', arm);
        s += P('M' + f1(x + cw / 2) + ',' + f1(base - h * 0.7) + ' h' + f1(5 * sc) + ' v' + f1(-h * 0.3), 'none', arm);
      } else { // shade trees and orchards: round crowns; an orchard blossoms in spring and bears fruit in summer
        const cr = (7 + r() * 5) * sc, cy = base - h * 0.55 - cr * 0.6;
        s += R(x - 0.8, base - h * 0.55, 1.6, h * 0.55, 'var(--mid)');
        s += '<circle cx="' + f1(x) + '" cy="' + f1(cy) + '" r="' + f1(cr) + '" fill="var(--mid)"/><circle cx="' + f1(x - cr * 0.6) + '" cy="' + f1(base - h * 0.5) + '" r="' + f1(cr * 0.7) + '" fill="var(--mid)"/><circle cx="' + f1(x + cr * 0.6) + '" cy="' + f1(base - h * 0.5) + '" r="' + f1(cr * 0.7) + '" fill="var(--mid)"/>';
        // The crown lit from the sun's side, shaded underneath.
        const lx = x + (v.morning ? -1 : 1) * cr * 0.3;
        s += '<circle cx="' + f1(lx) + '" cy="' + f1(cy - cr * 0.3) + '" r="' + f1(cr * 0.62) + '" fill="var(--mid-2)" opacity=".6"/><ellipse cx="' + f1(x) + '" cy="' + f1(base - h * 0.42) + '" rx="' + f1(cr * 1.3) + '" ry="' + f1(cr * 0.35) + '" fill="var(--night)" opacity=".25"/>';
        const bloom = sp.bloom && blossom;
        if (t === 'orchard' && (bloom || fruit)) for (let b = 0; b < 9; b++) {
          s += '<circle cx="' + f1(x + (r() - 0.5) * cr * 2) + '" cy="' + f1(cy + (r() - 0.5) * cr * 1.4) + '" r="' + (bloom ? 1.3 : 1.1) + '" fill="' + (bloom ? '#ffc4d6' : sp.fruit) + '" opacity="' + (v.e > -4 ? 0.9 : 0.35) + '"/>';
        }
      }
    }
    return s;
  }

  // ---- The odd five parks' quirks ----
  const Q = {
    cornerlot: { mid: (G, v, topAt) => { // the city block over the tall right-field wall, rooftop water towers
      const W = G.W, sc = G.sc, base = G.roof, rb = rng(5), B = blocks(v, sc, 55, 'var(--mid)', { wins: 1.1 });
      let s = '', bx = W * 0.8;
      while (bx < W) {
        const bw = (12 + rb() * 14) * sc, bh = (44 + rb() * 20) * sc, by = base - bh;
        B.add(bx, by, bw - 1, bh);
        s += R(bx - 0.5, by, bw, 1.6 * sc, 'var(--mid)'); // the cornice
        if (rb() < 0.7) {
          const tx = bx + bw * 0.5, ty = by - 12 * sc;
          s += P('M' + f1(tx - 3.5 * sc) + ',' + f1(by) + ' L' + f1(tx - 3 * sc) + ',' + f1(ty + 7 * sc) + ' M' + f1(tx + 3.5 * sc) + ',' + f1(by) + ' L' + f1(tx + 3 * sc) + ',' + f1(ty + 7 * sc), 'none', ' stroke="var(--mid)" stroke-width="1.2"');
          s += R(tx - 4.5 * sc, ty, 9 * sc, 7.5 * sc, 'var(--mid)') + P('M' + f1(tx - 5 * sc) + ',' + f1(ty) + ' L' + f1(tx) + ',' + f1(ty - 4.5 * sc) + ' L' + f1(tx + 5 * sc) + ',' + f1(ty) + ' Z', 'var(--mid)');
        }
        bx += bw;
      }
      return B.out('url(#wg' + (G.uid || 'x') + ')', 0.3) + s;
    } },
    elevated: { mid: (G) => { // the El's girder track across right-center, on steel legs
      const W = G.W, sc = G.sc, y = G.roof - 50 * sc;
      let s = R(W * 0.45, y, W * 0.55, 4 * sc, 'var(--mid)');
      for (let x = W * 0.47; x < W; x += 16 * sc) s += R(x, y, 2 * sc, G.roof - y, 'var(--mid)') + P('M' + f1(x) + ',' + f1(y + 4 * sc) + ' l' + f1(8 * sc) + ',' + f1(10 * sc) + ' l' + f1(8 * sc) + ',' + f1(-10 * sc), 'none', ' stroke="var(--mid)" stroke-width="1"');
      G.elY = y;
      return s;
    } },
    incline: { far: (G, v, r, fb) => { // a steep hillside with the incline railway's two tracks
      const W = G.W, sc = G.sc, x0 = W * 0.62;
      let s = P('M' + f1(x0) + ',' + f1(fb) + ' L' + f1(W * 0.86) + ',' + f1(fb - 70 * sc) + ' L' + f1(W) + ',' + f1(fb - 74 * sc) + ' L' + f1(W) + ',' + f1(fb) + ' Z', 'var(--far-2)');
      s += P('M' + f1(x0 + 10 * sc) + ',' + f1(fb - 2 * sc) + ' L' + f1(W * 0.86 + 4 * sc) + ',' + f1(fb - 68 * sc) + ' M' + f1(x0 + 16 * sc) + ',' + f1(fb - 2 * sc) + ' L' + f1(W * 0.86 + 10 * sc) + ',' + f1(fb - 68 * sc), 'none', ' stroke="var(--far)" stroke-width="1"');
      G.incline = [x0 + 13 * sc, fb - 4 * sc, W * 0.86 + 7 * sc, fb - 66 * sc];
      return s;
    } },
    ravine: { mid: (G) => { // the triangle park's walls run straight to a deep point; the ravine's trees close in
      const W = G.W, sc = G.sc, r = rng(9);
      let s = '';
      for (let i = 0; i < 26; i++) {
        const x = r() < 0.5 ? r() * W * 0.22 : W - r() * W * 0.22, h = (16 + r() * 20) * sc, w = 7 * sc;
        s += P('M' + f1(x - w) + ',' + f1(G.roof) + ' L' + f1(x) + ',' + f1(G.roof - h) + ' L' + f1(x + w) + ',' + f1(G.roof) + ' Z', 'var(--mid-2)');
      }
      return s;
    } },
    prairie: { far: (G, v, r, fb) => { // the biggest outfield, the flattest land: a grain elevator stands alone
      const sc = G.sc, x = G.W * 0.74;
      return R(x, fb - 54 * sc, 14 * sc, 54 * sc, 'var(--far)') + R(x + 14 * sc, fb - 30 * sc, 18 * sc, 30 * sc, 'var(--far)') + R(x + 3 * sc, fb - 62 * sc, 8 * sc, 8 * sc, 'var(--far)') +
        P('M' + f1(x + 14 * sc) + ',' + f1(fb - 48 * sc) + ' l' + f1(26 * sc) + ',' + f1(18 * sc), 'none', ' stroke="var(--far)" stroke-width="1.2"');
    } }
  };

  // ---- What moves, by place and hour ----
  // Two layers: back (behind the deck, in the sky) and front (over everything, kept small). SMIL animations (they run from
  // file:// with nothing to load); with reduced motion the layers are drawn still or left out.
  function life(G, team, v, o) {
    const sp = sceneOf(team), W = G.W, sc = G.sc, fb = G.roof - 16 * sc, r = rng(v.day * 13 + 7), calm = !!o.calm, uid = o.uid || 'x';
    let bk = '', fr = '';
    const anim = (type, from, to, dur, begin) => calm ? '' : '<animateTransform attributeName="transform" type="' + type + '" from="' + from + '" to="' + to + '" dur="' + dur + 's" begin="' + (begin || 0) + 's" repeatCount="indefinite"/>';
    const bird = (x, y, s2, color, dur, begin, dx) => {
      const flap = calm ? '' : '<animateTransform attributeName="transform" type="scale" values="1 1;1 .35;1 1" dur="' + (0.5 + r() * 0.4).toFixed(2) + 's" repeatCount="indefinite"/>';
      return '<g transform="translate(' + f1(x + (calm ? dx * r() : 0)) + ' ' + f1(y) + ')">' + anim('translate', f1(x) + ' ' + f1(y), f1(x + dx) + ' ' + f1(y - 10 * r()), dur, begin) + '<g>' + flap +
        '<path d="M' + -3 * s2 + ',0 q' + 1.5 * s2 + ',-' + 2 * s2 + ' ' + 3 * s2 + ',0 q' + 1.5 * s2 + ',-' + 2 * s2 + ' ' + 3 * s2 + ',0" fill="none" stroke="' + color + '" stroke-width="' + s2.toFixed(2) + '" stroke-linecap="round"/></g></g>';
    };
    // By day: birds (gulls by the water, herons in Orlando, pheasants over the prairie); more in the morning.
    if (v.e > 3) {
      const n = v.morning ? 6 : 3, col = has(sp, 'gulls') ? '#f4f2ea' : 'var(--bird)';
      for (let i = 0; i < n; i++) bk += bird(-20 - r() * W * 0.5, 20 + r() * (fb - 70), (has(sp, 'herons') || has(sp, 'pheasants') ? 1.5 : 1) * sc, col, 50 + r() * 40, -r() * 50, W * 1.4);
    }
    // At dusk the bats come out (a whole river of them from the bridge where they live).
    if (v.e < 2 && v.e > -14 && !v.morning) {
      if (has(sp, 'bats')) {
        const bx = W * 0.69, by = fb - 10 * sc, path = 'M' + f1(bx) + ',' + f1(by) + ' C' + f1(bx - 30) + ',' + f1(by - 50) + ' ' + f1(bx + 60) + ',' + f1(by - 90) + ' ' + f1(W * 0.25) + ',' + f1(by - 140 * sc);
        for (let i = 0; i < 70; i++) {
          fr += '<g opacity=".85"><path d="M-2,0 l1,-1 l1,1 l1,-1 l1,1" fill="none" stroke="var(--night)" stroke-width="1.1">' + (calm ? '' : '<animateTransform attributeName="transform" type="scale" values="1 1;1 -.6;1 1" dur=".22s" repeatCount="indefinite"/>') + '</path>' +
            (calm ? '' : '<animateMotion path="' + path + '" dur="' + (6 + r() * 3).toFixed(1) + 's" begin="' + (-r() * 9).toFixed(1) + 's" repeatCount="indefinite"/>') + '</g>';
        }
      } else for (let i = 0; i < 5; i++) fr += bird(r() * W, fb - 60 * sc - r() * 40, 0.8, 'var(--night)', 7 + r() * 5, -r() * 6, (r() - 0.5) * 120);
    }
    // Summer nights: fireflies over the grandstand's ends.
    if (has(sp, 'fireflies') && v.e < -3 && summer(v)) for (let i = 0; i < 26; i++) {
      const fx = r() < 0.5 ? r() * W * 0.3 : W - r() * W * 0.3, fy = G.roof - 6 - r() * 30 * sc;
      fr += '<circle cx="' + f1(fx) + '" cy="' + f1(fy) + '" r="1.3" fill="#e8ff8a"' + (calm ? ' opacity=".7"/>' : ' opacity="0"><animate attributeName="opacity" values="0;0;1;0" dur="' + (2 + r() * 3).toFixed(1) + 's" begin="' + (-r() * 4).toFixed(1) + 's" repeatCount="indefinite"/></circle>');
    }
    // Nights: a plane's lights cross high; after twilight a shooting star now and then.
    if (v.e < -6) bk += '<g transform="translate(' + f1(W * 0.3) + ' 30)">' + anim('translate', '-40 ' + f1(24 + r() * 30), f1(W + 40) + ' ' + f1(14 + r() * 30), 70, -r() * 70) +
      '<circle r="1.1" fill="#fff"/><circle cx="-4" r="1" fill="#ff4d4d">' + (calm ? '' : '<animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/>') + '</circle></g>';
    if (v.e < -14 && !calm) bk += '<line x1="0" y1="0" x2="34" y2="-12" stroke="#fff" stroke-width="1.2" stroke-linecap="round" opacity="0"><animate attributeName="opacity" values="0;0;0;0;0;0;0;0;1;0" dur="11s" repeatCount="indefinite"/>' +
      '<animateTransform attributeName="transform" type="translate" values="' + f1(W * 0.7) + ' 20;' + f1(W * 0.7) + ' 20;' + f1(W * 0.55) + ' 40" keyTimes="0;.8;1" dur="11s" repeatCount="indefinite"/></line>';
    // Mornings: hot-air balloons rise over the mesas.
    if (has(sp, 'balloons') && v.morning && v.e > -2 && v.e < 30) {
      const bc = ['#ff5a5a', '#ffd34d', '#4dc3ff', 'var(--sk-c0)', 'var(--sk-c1)', '#ff8ad8'];
      for (let i = 0; i < 7; i++) {
        const x0 = W * (0.1 + r() * 0.8), y0 = fb - 10 - r() * 60, rr = (4 + r() * 4) * sc;
        bk += '<g transform="translate(' + f1(x0) + ' ' + f1(y0) + ')">' + anim('translate', f1(x0) + ' ' + f1(y0), f1(x0 + 30) + ' ' + f1(y0 - 60), 90 + r() * 40, -r() * 60) +
          '<path d="M0,' + f1(rr * 1.8) + ' C' + f1(-rr * 1.4) + ',' + f1(rr * 0.6) + ' ' + f1(-rr) + ',' + f1(-rr) + ' 0,' + f1(-rr) + ' C' + f1(rr) + ',' + f1(-rr) + ' ' + f1(rr * 1.4) + ',' + f1(rr * 0.6) + ' 0,' + f1(rr * 1.8) + ' Z" fill="' + bc[i % 6] + '"/>' +
          '<rect x="-1.2" y="' + f1(rr * 1.9) + '" width="2.4" height="2" fill="var(--far)"/></g>';
      }
    }
    // Fog rolls in off the bay in the evening and the morning; mist on Seattle's mornings.
    if ((has(sp, 'fog') && (v.min > 17 * 60 || v.min < 10 * 60)) || (has(sp, 'mist') && v.morning)) {
      bk += '<defs><filter id="fg' + uid + '" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="9"/></filter></defs><g filter="url(#fg' + uid + ')" opacity="' + (v.e < -6 ? 0.35 : 0.6) + '">';
      for (let i = 0; i < 4; i++) bk += '<ellipse cx="' + f1(W * i * 0.33) + '" cy="' + f1(fb - 18 * sc) + '" rx="' + f1(W * 0.25) + '" ry="' + f1(16 * sc) + '" fill="' + (v.e < -6 ? '#9aa3c0' : '#f3efe9') + '">' +
        (calm ? '' : '<animateTransform attributeName="transform" type="translate" values="0 0;' + f1(W * 0.12) + ' 0;0 0" dur="' + (30 + i * 6) + 's" repeatCount="indefinite"/>') + '</ellipse>';
      bk += '</g>';
    }
    // A hot afternoon: the air over the desert shimmers.
    if (has(sp, 'shimmer') && v.e > 25) bk += '<rect x="0" y="' + f1(fb - 24 * sc) + '" width="' + f1(W) + '" height="' + f1(24 * sc) + '" fill="#fff6dc" opacity=".12">' + (calm ? '' : '<animate attributeName="opacity" values=".06;.16;.06" dur="3s" repeatCount="indefinite"/>') + '</rect>';
    // The storm far over the plains flashes at night.
    if (has(sp, 'storm') && v.e < 0) bk += '<path d="M' + f1(W * 0.78) + ',' + f1(fb - 34 * sc) + ' l-6,14 l5,0 l-7,16" fill="none" stroke="#f4f0ff" stroke-width="1.4" opacity="0">' + (calm ? '' : '<animate attributeName="opacity" values="0;0;0;0;0;1;0;.8;0;0" dur="6.5s" repeatCount="indefinite"/>') + '</path>';
    // Wind turbines on the plains turn all day and night.
    if (has(sp, 'turbines')) for (let i = 0; i < 4; i++) {
      const tx = W * (0.08 + i * 0.09), ty = fb - 34 * sc;
      bk += '<rect x="' + f1(tx - 0.6) + '" y="' + f1(ty) + '" width="1.2" height="' + f1(34 * sc) + '" fill="var(--far)"/><g transform="translate(' + f1(tx) + ' ' + f1(ty) + ')"><g' + (calm ? ' transform="rotate(' + i * 40 + ')"' : '') + '>' +
        (calm ? '' : '<animateTransform attributeName="transform" type="rotate" from="' + i * 40 + '" to="' + (i * 40 + 360) + '" dur="' + (5 + i) + 's" repeatCount="indefinite"/>') +
        [0, 120, 240].map((a) => '<rect x="-0.6" y="' + f1(-12 * sc) + '" width="1.2" height="' + f1(12 * sc) + '" fill="var(--far)" transform="rotate(' + a + ')"/>').join('') + '</g></g>';
    }
    // Smoke drifts from the stacks, the smokehouse and the oven.
    if ((has(sp, 'stacks') || has(sp, 'smokehouse') || has(sp, 'oven')) && !calm) {
      const xs = has(sp, 'stacks') ? [0.65, 0.7, 0.75, 0.8] : has(sp, 'oven') ? [0.725] : [0.72], top = has(sp, 'smokehouse') ? 32 : 52;
      bk += '<defs><filter id="sm' + uid + '"><feGaussianBlur stdDeviation="2.5"/></filter></defs><g filter="url(#sm' + uid + ')">';
      for (const f of xs) for (let j = 0; j < 4; j++) {
        bk += '<circle r="' + f1(4 * sc) + '" fill="' + (v.e > -6 ? 'var(--cloud)' : '#5a5f78') + '" opacity="0"><animate attributeName="opacity" values="0;.55;0" dur="5s" begin="' + (-j * 1.25) + 's" repeatCount="indefinite"/>' +
          '<animateTransform attributeName="transform" type="translate" values="' + f1(W * f + 2) + ' ' + f1(fb - top * sc) + ';' + f1(W * f + 22) + ' ' + f1(fb - (top + 30) * sc) + '" dur="5s" begin="' + (-j * 1.25) + 's" repeatCount="indefinite"/></circle>';
      }
      bk += '</g>';
    }
    // The El: a train crosses on the girders, its windows lit at night.
    if (sp.quirk === 'elevated' && G.elY) {
      let car = '';
      for (let i = 0; i < 4; i++) {
        car += R(i * 15 * sc, -7 * sc, 14 * sc, 7 * sc, 'var(--mid)', ' rx="1"');
        if (v.city) for (let w = 0; w < 4; w++) car += R(i * 15 * sc + 1.5 + w * 3.2 * sc, -5.5 * sc, 2 * sc, 2 * sc, 'var(--lamp)', ' opacity=".75"');
      }
      fr += '<g transform="translate(' + f1(W * 0.6) + ' ' + f1(G.elY) + ')">' + anim('translate', f1(W + 10) + ' ' + f1(G.elY), f1(W * 0.2) + ' ' + f1(G.elY), 14, -r() * 14) + car + '</g>';
    }
    // The incline's car climbs and comes back down.
    if (sp.quirk === 'incline' && G.incline && !calm) {
      const I = G.incline.map(f1);
      fr += '<rect x="-4" y="-3" width="8" height="5" rx="1" fill="var(--far)"><animateTransform attributeName="transform" type="translate" values="' + I[0] + ' ' + I[1] + ';' + I[2] + ' ' + I[3] + ';' + I[0] + ' ' + I[1] + '" dur="24s" repeatCount="indefinite"/></rect>';
    }
    // The coaster's train runs the track.
    if (has(sp, 'coaster') && !calm) fr += '<rect x="-5" y="-2.5" width="10" height="4" rx="1.5" fill="var(--sk-c0)"><animateMotion path="' + coasterPath(W, sc, fb) + '" dur="7s" rotate="auto" repeatCount="indefinite"/></rect>';
    // Traffic: headlights one way and taillights the other on the freeway; yellow cabs in New York.
    if ((has(sp, 'freeway') || has(sp, 'cabs')) && v.city && !calm) {
      const ly = has(sp, 'freeway') ? fb - 15 * sc : fb - 2 * sc;
      bk += '<line x1="0" y1="' + f1(ly) + '" x2="' + f1(W) + '" y2="' + f1(ly) + '" stroke="' + (has(sp, 'cabs') ? '#ffd34d' : '#fff4d0') + '" stroke-width="1.4" stroke-dasharray="2 9"><animate attributeName="stroke-dashoffset" from="0" to="-110" dur="4s" repeatCount="indefinite"/></line>';
      bk += '<line x1="0" y1="' + f1(ly + 1.6) + '" x2="' + f1(W) + '" y2="' + f1(ly + 1.6) + '" stroke="#ff4d4d" stroke-width="1.2" stroke-dasharray="2 11"><animate attributeName="stroke-dashoffset" from="0" to="130" dur="5s" repeatCount="indefinite"/></line>';
    }
    // Spring: cherry petals drift down.
    if (has(sp, 'petals') && v.e > -2 && spring(v) && !calm) for (let i = 0; i < 18; i++) {
      const px = r() * W;
      fr += '<circle r="1.2" fill="#ffc4d6" opacity=".9"><animateTransform attributeName="transform" type="translate" values="' + f1(px) + ' ' + f1(fb - 60) + ';' + f1(px + 40) + ' ' + f1(G.roof) + '" dur="' + (6 + r() * 4).toFixed(1) + 's" begin="' + (-r() * 9).toFixed(1) + 's" repeatCount="indefinite"/></circle>';
    }
    // The Ravine at night: a raccoon's eyes in the trees, blinking.
    if (sp.quirk === 'ravine' && v.e < -6) fr += '<g transform="translate(' + f1(W * 0.12) + ' ' + f1(G.roof - 14 * sc) + ')"><circle r="1.1" fill="#d8ff7a"/><circle cx="3.2" r="1.1" fill="#d8ff7a"/>' +
      (calm ? '' : '<animate attributeName="opacity" values="1;1;1;0;1;1;1;1;1;1" dur="4s" repeatCount="indefinite"/>') + '</g>';
    return { back: bk, front: fr };
  }

  // ---- Fireworks: bursts in the team's colors and the lamps' gold, over the grandstand ----
  function fireworks(svg, W, H, n, colors) {
    if (!svg || (B3.look ? B3.look.calm() : root.matchMedia && root.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
    const NS = 'http://www.w3.org/2000/svg', r = rng(Date.now() % 1000003);
    for (let b = 0; b < n; b++) {
      setTimeout(() => {
        if (!svg.isConnected) return;
        const g = root.document.createElementNS(NS, 'g'), cx = W * (0.15 + r() * 0.7), cy = 20 + r() * H * 0.35, col = colors[b % colors.length], parts = [];
        g.setAttribute('class', 'sk-burst');
        svg.appendChild(g);
        for (let i = 0; i < 34; i++) {
          const c = root.document.createElementNS(NS, 'circle'), a = Math.PI * 2 * i / 34, sp = 34 + r() * 22;
          c.setAttribute('r', '1.4');
          c.setAttribute('fill', col);
          g.appendChild(c);
          parts.push([c, Math.cos(a) * sp, Math.sin(a) * sp]);
        }
        const t0 = root.performance.now();
        const step = (now) => {
          const t = Math.max(0, (now - t0) / 1000);
          for (const p of parts) { p[0].setAttribute('cx', (cx + p[1] * t).toFixed(1)); p[0].setAttribute('cy', (cy + p[2] * t + 30 * t * t).toFixed(1)); }
          g.setAttribute('opacity', String(Math.max(0, 1 - t / 1.6)));
          if (t < 1.6 && g.isConnected) root.requestAnimationFrame(step); else g.remove();
        };
        root.requestAnimationFrame(step);
      }, b * 380);
    }
  }

  // ---- The scene in words ----
  const WORDS = {
    h: { towers: 'downtown towers', mountains: 'snowy mountains', mesas: 'mesas', hills: 'hills', plains: 'flat plains', desert: 'desert ridges', ridges: 'blue ridges', forest: 'evergreen forest' },
    stand: { classic: 'a classic arcade', modern: 'a modern cantilever roof', open: 'open stands', roof: 'a retractable roof', bleachers: 'bleachers' },
    trees: { palms: 'palms', pines: 'pines', saguaro: 'saguaros', orchard: 'an orchard', leafy: 'shade trees' },
    x: { lake: 'the lake', river: 'the river', harbor: 'the harbor', watertower: 'a water tower', pagoda: 'the timing tower', rowhouses: 'rowhouses', signs: 'honky-tonk signs',
      stacks: 'smokestacks', smokehouse: 'a smokehouse', oven: 'the oven chimney', silos: 'a barn and silos', bridge: 'a suspension bridge', truss: 'a truss bridge',
      archbridge: 'the arch bridge', freeway: 'a freeway interchange', cabs: 'yellow cabs', stringlights: 'string lights', volcano: 'a volcano', coaster: 'a roller coaster',
      storm: 'a storm', turbines: 'wind turbines', pheasants: 'pheasants', gulls: 'gulls', herons: 'herons', fog: 'evening fog', mist: 'morning mist', bats: 'the bats at dusk',
      balloons: 'balloons at dawn', fireflies: 'summer fireflies', petals: 'spring petals', shimmer: 'desert heat', watertowers: 'rooftop water towers' },
    quirk: { cornerlot: 'the city block over the right-field wall', elevated: 'the El and its train', incline: 'the incline railway', ravine: 'the ravine\'s trees', prairie: 'the grain elevator on the prairie' }
  };
  function words(team) {
    const sp = sceneOf(team);
    const parts = [(WORDS.h[sp.h] || 'the city') + (sp.k2 === 'towers' ? ' and a downtown' : sp.k2 === 'neon' ? ' and the neon Strip' : ''), WORDS.stand[sp.stand] || ''];
    if (sp.trees) parts.push(WORDS.trees[sp.trees]);
    for (const k of sp.x || []) if (WORDS.x[k]) parts.push(WORDS.x[k]);
    if (sp.quirk) parts.push(WORDS.quirk[sp.quirk]);
    return parts.filter((x) => x).join(' · ');
  }

  B3.skylineScene = { sky: sky, back: back, life: life, fireworks: fireworks, words: words, STANDH: STANDH };
})(typeof globalThis !== 'undefined' ? globalThis : this);
