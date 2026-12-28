// Pitches, the swing's two errors and contact. Logic file: no DOM.
//
//   B3.pitch.throw(g, { type, x, z })  the pitch as thrown: speed, movement and where it crosses the plate
//                                      (Command's scatter around the target; all three wear down with his fade)
//   B3.pitch.fade(p, live)             a pitcher's fade this game, in rating points (B3.tune.PITCH.fade)
//   B3.pitch.call(g, pitch)            a taken pitch: 'C' called strike or 'B' ball (Framing at the edges)
//   B3.pitch.resolve(g, pitch, swing)  { r, ... }: B or C on a take (H: it hit the batter, from Session 37); on a swing S (whiff), F (foul) or
//                                      X (in play, with contact { ev, la, sp, pull }), and the swing's bat speed (bat)
//   B3.pitch.cpuTiming(g, pitch)       a CPU hitter's *when* error in ms (Timing, Velocity, Recognition)
//   B3.pitch.expect(g, pitch)          the *where* error's mean and spread, in inches (for tests and tools)
//   B3.pitch.look(g, pitch)            where a CPU hitter thinks it will cross, for swing or take
//                                      (Recognition, Deception, Discipline)
//
// The swing has two errors (DESIGN.md section 10):
//   *when*  ms from perfect timing (below 0 early, above 0 late), the same number the game view will
//           measure from the tap. It sets the spray direction (early pulls) and costs exit speed; past
//           missMs the bat misses.
//   *where* inches between the bat's center and the ball's center at contact (above 0 the bat is over the
//           ball). Its mean comes from the bat's own path (it passes under high balls and over low ones, by pitch type)
//           and from movement the hitter doesn't read (Recognition against Deception and the pitch's move); its spread
//           from Contact, the pitch type's bite, where the pitch is and the swing's own path. Past the bat's reach it is
//           a whiff. A swing that reaches the ball meets it somewhere on the bat's round side, and one collision (collide)
//           gives the launch angle, the exit speed and the spin; the direction follows from the bat's direction and tilt.
//
// Deeper in games (Session 17, the owner's Session 16 choices; sizes Claude's defaults, PITCH.fade and PITCH.familiar):
//   the fade      from the first pitch a pitcher slowly loses ground, at a pace set by his Stamina and steeper past it: he
//                 plays as if his Velocity, Command and every pitch's Mastery were a few points lower (the same for every role)
//   familiarity   each time a hitter has already faced this pitcher in the game, he reads and times him a little better: he
//                 plays as if his Recognition and Timing were a few points higher (the same for every pitcher)
//
// Coordinates: x in feet from the middle of the plate, seen from the catcher (plus is the first-base
// side), z feet above the ground. Spray in degrees from straightaway center, plus toward right field.
// Every function reads the game but changes nothing except drawing from g.rng.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const MPH = 5280 / 3600, RAD = Math.PI / 180; // feet per second in one mph; radians in a degree

  function T() { return B3.tune; }
  function clamp(x, lo, hi) { return x < lo ? lo : x > hi ? hi : x; }

  // The players on this pitch: inputs for the batter, pitcher and catcher, the batter's side, and how many times this
  // batter has already faced this pitcher in the game (seen).
  function who(g) {
    const bat = g.teams[g.half], fld = g.teams[1 - g.half];
    const id = bat.lineup[bat.spot], live = fld.live[fld.pitcher];
    const b = bat.inp[id], p = fld.inp[fld.pitcher], c = fld.inp[fld.byPos.C];
    const throws = p.throws;
    const bats = b.bats === 'S' ? (throws === 'L' ? 'R' : 'L') : b.bats;
    const seen = live && live.seen && live.seen[id] ? live.seen[id] : 0;
    return { b: b, p: p, c: c, bats: bats, throws: throws, live: live, seen: seen };
  }

  // His fade this game, in rating points (Session 17): with x his pitches over his Stamina's (B3.ratings.stamina),
  // fade.points x x^fade.power, plus fade.past x (x - 1)^2 past his Stamina, at most fade.max (Session 20). One curve for
  // every role.
  function fade(p, live) {
    const F = T().PITCH.fade, x = (live ? live.pitches : 0) / p.pit.stamina;
    return Math.min(F.max, F.points * Math.pow(x, F.power) + (x > 1 ? F.past * (x - 1) * (x - 1) : 0));
  }

  // Familiarity (Session 17): his read and timing against a pitcher he has already faced `seen` times this game, as
  // multipliers on the share of pitches he doesn't pick up, his *when* spread and the exit speed he loses to a mishit.
  // R2.3j3a (docs/overhaul/phase2-r23.md 6.3 item 1a; every part off while its key is absent from B3.tune): y at x on the straight
  // lines through the knots (xs ascending), flat past the ends.
  function knots(xs, ys, x) {
    if (x <= xs[0]) return ys[0];
    const n = xs.length - 1;
    if (x >= xs[n]) return ys[n];
    let i = 1;
    while (xs[i] < x) i++;
    return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]);
  }
  // Contact depth (inches, MLB's intercept_ball_minus_batter_pos_y_inches: out front is large) from the *when* error tm (ms, late above 0),
  // by SWING.depthMap { tm: [ascending], depth: [descending] }, the engine's and MLB's balls-in-play quantiles.
  function depthOf(tm) { const D = T().SWING.depthMap; return knots(D.tm, D.depth, tm); }

  function familiar(w) {
    const F = T().PITCH.familiar, pts = F.points * (w.seen || 0);
    return { unread: Math.pow(F.unread, pts), timingSd: Math.pow(F.timingSd, pts), square: Math.pow(F.square, pts) };
  }

  // Flight time in ms from release to the ideal contact point, for a release speed in mph and his extension in feet (R2.1b: the
  // release is 60.5 ft less his extension; without one, MLB's median, B3.tune.PIT.ext).
  function flightMs(speed, ext) {
    const P = T().PITCH;
    return 1000 * (60.5 - (ext === undefined ? T().PIT.ext : ext) - P.contactFt) / (speed * P.avgSpeedShare * MPH);
  }

  // The fastball this pitcher throws now, mph (what a hitter times by default): his Velocity's, plus his speed today (R2.1b,
  // drawn at his first pitch of the game, PITCH.daySd), less his fade in points.
  function fastball(w, d) { return w.p.pit.velo + (w.live && w.live.day ? w.live.day : 0) - T().PITCH.fade.velo * (d || 0); }

  // The share of release speed this hitter feels from this pitcher (R2.1b: perceived speed, his extension; B3.tune.releaseOf).
  function feel(w) { return w.p.pit.perc === undefined ? 1 : w.p.pit.perc; }

  // How far a pitch lands off its target (R2.4 steps 4b10b and 4b10e, B3.tune.PITCH.miss): feet, two normals on an axis of his arm angle +
  // miss.axis degrees (high goes with his arm side), long along it and short across it by type; Command, his own draws and a little tiredness
  // scale both. onAxis turns a pair (along, across) into feet to his arm side and up; the CPU's aim scatters on the same axis.
  // M.regular narrows what sets a starter apart (Command round starters' usual, the own draws, and the places aimed at, B3.manager's placeOf):
  // a stand-in until clubs drop wild pitchers. M.three is the share left with three balls.
  function missSize(M, type, pit, d, balls) {
    const G = pit.relief ? null : M.regular, c0 = Math.log(pit.commandSd / T().PIT.commandSd) - M.commandAt, c = G ? G.at + G.share * (c0 - G.at) : c0, g = G ? G.share : 1;
    const w = pit.own, o = w && w.type[type] ? w.type[type].miss : [0, 0], f = M.fade * (d || 0), h = balls === 3 ? M.three : 1;
    return M.size[type].map((s, i) => s * Math.exp(h * (M.command[i] * c + g * ((w ? M.all[i] * w.miss[i] : 0) + M.own[i] * o[i])) + f));
  }
  function onAxis(pit, axis, u, v) {
    const th = ((pit.armAngle === undefined ? normRelease().armAngle : pit.armAngle) + axis) * RAD, c = Math.cos(th), s = Math.sin(th);
    return { arm: u * c - v * s, up: u * s + v * c };
  }
  function missOf(r, M, type, pit, d, throws, balls) {
    const s = missSize(M, type, pit, d, balls), q = onAxis(pit, M.axis, r.normal(0, s[0]), r.normal(0, s[1]));
    return { x: throws === 'L' ? q.arm : -q.arm, z: q.up };
  }

  function throwPitch(g, a) {
    const r = g.rng, P = T().PITCH, w = who(g);
    // His fade wears down all three (the owner's choice, Session 16): speed, Command's scatter and the pitch's movement (its grade until R2.1c).
    const d = fade(w.p, w.live);
    // A draw nothing reads since 4b10's port (B3.tune.PITCH.wild says why it is still made).
    const sd = w.p.pit.commandSd * Math.exp(P.fade.command * d);
    const wild = P.wild && P.wild.share && sd > T().PIT.commandSd ? Math.min(P.wild.max, P.wild.share * Math.pow(sd / T().PIT.commandSd - 1, P.wild.power)) : 0;
    if (wild > 0) r.chance(wild);
    const off = missOf(r, P.miss, a.type, w.p.pit, d, w.throws, g.balls);
    const H = T().PLATOON.hand; // he misses wider to a hitter of the opposite hand (R2.4 step 4c)
    if (H) { const k = Math.exp(H.place * (w.bats !== w.throws ? 0.5 : -0.5) + (H.left.place || 0) * ((w.throws === 'L' ? 1 : 0) - H.lefties)); off.x *= k; off.z *= k; }
    const x = a.x + off.x, z = a.z + off.z;
    // A change-up with its own speed gap (Session 34) comes in that many mph under his fastball; other pitches at their type's share.
    const gap = w.p.pit.gaps ? w.p.pit.gaps[a.type] : undefined;
    // R2.1c: the type's own speed for him (MOVE.speedSd, a fixed offset from his id: the league's slider and curve speeds spread).
    const own = w.p.pit.resid ? w.p.pit.resid[a.type] : undefined;
    const spd = T().ownSpeed(a.type, own);
    const speed = Math.round(((gap === undefined ? fastball(w, d) * T().shareOf(a.type) : fastball(w, d) - gap) + spd + r.normal(0, T().speedSdOf(a.type))) * 10) / 10;
    // The movement (R2.1c): q0 inches against the type's norm from the ratings (Mastery's and Spin's, less the fade's).
    // R2.1d: the hooks read the break as thrown against the type's norm (B3.tune.moveHook): Spin, Mastery, his own draws and the air.
    const q0 = (w.p.pit.q[a.type] || 0) - P.fade.mastery * T().moveType(a.type).step * d;
    // R2.1f: this throw's own break scatter (B3.tune.MOVE.scatter, tightened by his Mastery: pit.scat), the hung pitch and the sharp one.
    const sc = scatter(r, a.type, w.p.pit.scat ? w.p.pit.scat[a.type] : undefined);
    const br = breakOf(g, w, a.type, speed, q0, d, own, sc);
    const q = br.q, move = T().moveOf(a.type, q);
    const mirror = w.throws === 'L' ? -1 : 1;
    // Does the hitter pick this pitch up? (step 1.5 task 4: one read per pitch, his read share being the chance.) The same
    // read sets his swing choice (look), his timing (cpuTiming) and where his bat goes (expect), so a breaking ball he chases
    // because he took it for a fastball is the one he misses.
    // R2.3j3a (off unless PITCH.devRead is set): Gate 1's read per pitch, the unread share grows with how far this throw's break
    // strays from his usual for the type (the scatter draw's size, inches; docs/overhaul/phase2-r23.md 6.3 item 1a, round 2).
    const dev = sc ? Math.hypot(sc.v, sc.h) : null;
    const read = r.chance(readChance(w, move, dev, a.type));
    // The approach angles (R2.1d): as thrown, and the type's norm's at this speed and spot (what the hitter expects; dvaa above 0: flatter).
    const ap = approach(speed, w.p.pit.ext, w.p.pit.relZ, -mirror * w.p.pit.relX, x, z, br.ivb, -mirror * br.hb);
    const nr = normRelease(), nb = T().MOVE.model[a.type] ? T().moveModel(a.type, speed, nr.armAngle, nr.ext) : [0, 0];
    const an = approach(speed, nr.ext, nr.relZ, -mirror * nr.relX, x, z, nb[0], -mirror * nb[1]);
    return {
      type: a.type, speed: speed, x: x, z: z, zone: B3.data.inZone(x, z),
      ms: Math.round(flightMs(speed, w.p.pit.ext)),
      // Movement as thrown (R2.1c): induced vertical break up and horizontal break, inches (hx minus to his arm side for a
      // right-hander, as seen from the catcher), rpm and spin efficiency; q and move as the hooks read them.
      hx: -mirror * br.hb, vz: br.ivb, rpm: br.rpm, eff: br.eff, q: q,
      move: move, shape: w.p.pit.shapes[a.type] || 0, throws: w.throws, fade: d, read: read,
      ...(T().PITCH.devRead && dev !== null ? { dev: Math.round(dev * 1000) / 1000 } : {}), // R2.3j3a: this throw's break off his usual (in)
      // Approach angles (R2.1d), degrees: vaa below 0 (downward), haa toward his glove side + (flipped for a left-hander, as
      // Statcast's); dvaa the vaa against his type's norm's at this speed and spot (above 0: flatter).
      vaa: ap.vaa, haa: mirror * ap.haa, dvaa: ap.vaa - an.vaa,
      // The release (R2.1b): extension ft, height ft, side ft to the catcher's right (a right-hander's arm side is minus x).
      ext: w.p.pit.ext, rz: w.p.pit.relZ, rx: -mirror * w.p.pit.relX
    };
  }

  // The approach angles (R2.1d), degrees, at the plate's front: from the release (ext ft, rz up, rx catcher's right), to where the
  // pitch crosses (x, z), its induced break (ivb up, hx catcher's right, inches) built over PITCH.approach.breakFt feet and gravity
  // over the flight, at the flight's mean speed (PITCH.avgSpeedShare) and its end speed for the forward part. { vaa, haa }.
  function approach(speed, ext, rz, rx, x, z, ivb, hx) {
    const P = T().PITCH, A = P.approach, e = ext === undefined ? T().PIT.ext : ext;
    const D = 60.5 - e - A.frontFt, v0 = speed * MPH, t = D / (v0 * P.avgSpeedShare), vy = v0 * (2 * P.avgSpeedShare - 1);
    const tb = t * Math.min(1, (A.breakFt - A.frontFt) / D);
    const az = -A.g + 2 * (ivb / 12) / (tb * tb), ax = 2 * (hx / 12) / (tb * tb);
    const vz = (z - (rz === undefined ? 0 : rz)) / t + 0.5 * az * t, vx = (x - (rx || 0)) / t + 0.5 * ax * t;
    return { vaa: Math.atan(vz / vy) * 180 / Math.PI, haa: Math.atan(vx / vy) * 180 / Math.PI };
  }
  let normRel = null;
  function normRelease() { return normRel || (normRel = T().releaseOf(50, 50, 0)); } // MLB's median extension and arm angle

  // A throw's own break scatter (R2.1f, B3.tune.MOVE.scatter): { v, h } inches, a correlated normal pair x his Mastery's multiplier
  // m (B3.tune.scatterOf); null (and no draw) for a type without one or a pitcher without the multiplier (the bridge's norm).
  function scatter(r, type, m) {
    const S = T().MOVE.scatter[type];
    if (!S || m === undefined) return null;
    const z1 = r.normal(0, 1), z2 = r.normal(0, 1);
    return { v: m * S.v * z1, h: m * S.h * (S.r * z1 + Math.sqrt(1 - S.r * S.r) * z2) };
  }

  // A pitch's break and spin as thrown (R2.1c, B3.tune.MOVE): its type's model at this speed and his arm angle and extension,
  // Spin's share of the type's break, Mastery's inches (q less Spin's part) on the quality line, his own draws (R2.1f: his own spin
  // efficiency's part with them, B3.tune.effBreak), this throw's scatter sc ({ v, h } inches, optional: none is his usual pitch),
  // and the park's air. { ivb, hb (inches to his arm side), rpm, eff (his own, R2.1f), q (R2.1d: the thrown break against the
  // type's norm on its line, what the hooks read; B3.tune.moveHook) }. Draws nothing.
  function breakOf(g, w, type, speed, q, d, own, sc) {
    const M = T().MOVE, K = T().moveType(type), pit = w.p.pit;
    if (!M.model[type]) return { ivb: 0, hb: 0, rpm: 0, eff: 0, q: q };
    const b = T().moveModel(type, speed, pit.armAngle, pit.ext), o = own || { v: 0, h: 0, s: 0 };
    const sp = K.spinRel * (pit.spin || 0), qm = q - K.spinQ * (pit.spin || 0), air = T().airBreak(g.park ? g.park.elevation : undefined);
    const e = T().effBreak(type, o), s = sc || { v: 0, h: 0 };
    // R2.3s3: Spin's norm part on the quality line x MOVE.spinType (B3.tune.spinExtra; 0 at 1, today's), its off-line part as before.
    const so = T().spinExtra(type, sp);
    return {
      ivb: air * (b[0] * (1 + sp) + (qm + so) * K.dv + K.ev * (o.v || 0) + e[0] + s.v),
      hb: air * (b[1] * (1 + sp) + (qm + so) * K.dh + K.eh * (o.h || 0) + e[1] + s.h),
      rpm: Math.max(M.rpmFloor || 0, b[2] * (1 + sp) + K.es * (o.s || 0) - M.fadeSpin * d), // R2.2s: MOVE.rpmFloor
      eff: T().effOf(type, o),
      q: T().moveHook(type, b, qm, sp, o, air, sc)
    };
  }

  // Feet from the zone with its corners rounded to radius r (R2.4 step 4b4; r 0: the box, B3.data.zoneEdge). Off or just inside two
  // edges at once a pitch is farther out than off one of them, as MLB's hitters treat it.
  function roundEdge(x, z, r) {
    const Z = B3.data.ZONE, a = Math.abs(x) - Z.halfWidth, b = Math.max(Z.bottom - z, z - Z.top);
    return r > 0 && a > -r && b > -r ? Math.hypot(a + r, b + r) - r : B3.data.zoneEdge(x, z);
  }

  // Feet from the edge the umpire calls in this count: round corners, and an edge that moves out a step a ball and a step a strike
  // (R2.4 step 4b5). WAR's framing sorts takes by it too, so that a catcher isn't credited for the count or the corner.
  // R2.4 step 4b10c (PITCH.callAt): each edge has its own place and its own softness, for MLB's umpires are sharp and tight at the sides and
  // softer up and down. side, low, high: [feet the edge sits out, its logistic's scale in feet]; ball, strike: the count's steps; the three odds
  // of a ball add up as powers of 1 / corner, which rounds the corners (a bigger corner, rounder). In feet of callWidth's softness.
  function callEdge(x, z, balls, strikes) {
    const P = T().PITCH, A = P.callAt;
    const Z = B3.data.ZONE, c = A.ball * balls + A.strike * strikes, o = (d, k) => Math.exp((d - k[0] - c) / k[1] / A.corner);
    return P.callWidth * A.corner * Math.log(o(Math.abs(x) - Z.halfWidth, A.side) + o(Z.bottom - z, A.low) + o(z - Z.top, A.high));
  }

  // The umpire's call on a taken pitch. Borderline pitches go either way; Framing moves the edge.
  function call(g, pitch) {
    const P = T().PITCH, w = who(g);
    const frame = clamp(w.c.fld.framing, -P.framingCap, P.framingCap);
    const d = callEdge(pitch.x, pitch.z, g.balls, g.strikes) - frame;
    const pStrike = 1 / (1 + Math.exp(d / P.callWidth));
    return g.rng.chance(pStrike) ? 'C' : 'B';
  }

  // The hitter's read of this pitch: recognition against the pitcher's deception, plus the platoon edge and familiarity.
  // R2.4b (G-PLAT): the edge x the pitch type's TYPE.side (1 without one, or without a type).
  function readOf(w, type) {
    const L = T().PLATOON, k = type ? T().TYPE[type].side : 1;
    const opp = (w.bats !== w.throws ? 1 : -1) * (k === undefined ? 1 : k);
    return {
      // Having faced this pitcher already this game multiplies the share not read (Session 17: familiarity, a few points of
      // Recognition a time). R2.3j3b: the pinned pit.deception hook (1 since R2.0b) is deleted; Gate 1's read is the throw's
      // break off the pitcher's usual (readChance, PITCH.devRead).
      rec: clamp(1 - (1 - w.b.bat.recognition) * familiar(w).unread + L.recognition * opp, 0, 0.98),
      contactSd: w.b.bat.contactSd * (1 - L.contactSd * opp)
    };
  }

  // The chance he picks up a pitch of this move (its movement against its type's norm, 1 at the norm; R2.1c, was the grade). A
  // better pitch is harder to pick up (Session 13, step 1.5 task 4): the share he doesn't read grows by PITCH.moveHide of itself
  // per 1 of move (a straight line, so a population of mixed pitches averages out about as an average one does).
  // R2.3j3a (off unless PITCH.devRead is set; round 2, centred): the unread share x (1 + devRead x (dev - PITCH.devMean[type])), dev
  // this throw's break off his usual (inches), devMean the league's mean for the type, so the league's unread level is kept. A throw
  // with no scatter draw (dev null) is read as before.
  function readChance(w, move, dev, type) {
    const g = move === undefined ? 1 : move, P = T().PITCH, dr = P.devRead;
    const by = dr && dev !== null && dev !== undefined ? Math.max(0, 1 + dr * (dev - ((P.devMean && P.devMean[type]) || 0))) : 1;
    return clamp(1 - (1 - readOf(w, type).rec) * Math.max(0, 1 + P.moveHide * (g - 1)) * by, 0, 0.98);
  }

  // How far an unread pitch of this move fools him, against an average one: 1 + PITCH.moveSurprise x (move - 1), at
  // least 0 (Session 13: a straight line through average; step 1.4 had it in step with the grade below average, a flat
  // slider hanging, and no more than average above it). It scales both errors an unread pitch brings: where the bat goes
  // (expect), the timing of a change-up or splitter (cpuTiming, TYPE.foolTime), and how much harder it is to hit off the plate (chaseMove).
  function fool(move) {
    const g = move === undefined ? 1 : move;
    return Math.max(0, 1 + T().PITCH.moveSurprise * (g - 1));
  }

  // How much of this pitch he misses reading: 1 if he didn't pick it up (he takes it for a fastball), 0 if he did. A pitch
  // without a read (a test's hand-made pitch) counts as his average: the share he doesn't read.
  function unread(w, pitch) {
    return pitch.read === undefined ? 1 - readChance(w, pitch.move, undefined, pitch.type) : pitch.read ? 0 : 1;
  }

  // How much this pitch is each of the eight types, by its own speed (mph under this pitcher's fastball) and movement, not by its name
  // (R2.4 step 4b21, SWING.near): shares that sum to 1. A pitch between two types is hit between them, and one that slides from a type
  // to another never jumps. near(w, pitch, k): SWING.near.by[k] in those shares.
  let nearP = null, nearA = null, nearW = null;
  function shares(w, pitch) {
    const N = T().SWING.near, gap = fastball(w, pitch.fade) - pitch.speed, h = pitch.hx * (w.throws === 'R' ? 1 : -1), D = {};
    let s = 0, m = 1e9;
    nearW = {}; nearP = pitch; nearA = w.p;
    for (const t in N.at) {
      const c = N.at[t], a = (gap - c[0]) / N.sd[0], b = (pitch.vz - c[1]) / N.sd[1], e = (h - c[2]) / N.sd[2];
      D[t] = (a * a + b * b + e * e) / (2 * N.tau * N.tau);
      if (D[t] < m) m = D[t];
    }
    for (const t in D) s += nearW[t] = Math.exp(m - D[t]);
    for (const t in D) nearW[t] /= s;
  }
  function near(w, pitch, k, table) {
    if (nearP !== pitch || nearA !== w.p) shares(w, pitch);
    const V = table || T().SWING.near.by[k];
    let o = 0;
    for (const t in V) o += nearW[t] * V[t];
    return o;
  }

  // What the pitcher's hand does to part k of this swing (R2.4 step 4c, PLATOON.hand): half the table's gap for the opposite hand, half taken
  // off for the same, and a left-hander's own share. 0 with the lever off.
  function hand(w, pitch, k) {
    const H = T().PLATOON.hand;
    if (!H) return 0;
    return (typeof H[k] === 'number' ? H[k] : near(w, pitch, k, H[k])) * (w.bats !== w.throws ? 0.5 : -0.5) + (H.left[k] || 0) * ((w.throws === 'L' ? 1 : 0) - H.lefties);
  }

  // Feet off the edge as a miss counts them (R2.4 step 4b9, SWING.missAt): each edge moved by its own feet and by type (below 0: a bat
  // reaches that side better), the corners rounded.
  function missEdge(w, pitch) {
    const M = T().SWING.missAt, Z = B3.data.ZONE, x = pitch.x, z = pitch.z, up = z > (Z.bottom + Z.top) / 2;
    const a = Math.abs(x) - Z.halfWidth + ((w.bats === 'R' ? -x : x) > 0 ? M.inside + near(w, pitch, 'inside') : M.outside + near(w, pitch, 'outside'));
    const b = Math.max(Z.bottom - z, z - Z.top) + (up ? near(w, pitch, 'up') : near(w, pitch, 'low')) + (up ? M.up : M.low), r = M.round;
    return a > -r && b > -r ? Math.hypot(a + r, b + r) - r : Math.max(a, b);
  }

  // The *where* error's mean and spread for this pitch, in inches (above 0: the bat passes over the ball).
  function expect(g, pitch) {
    const w = who(g), S = T().SWING, kind = T().TYPE[pitch.type];
    const read = readOf(w, pitch.type);
    // A pitch he doesn't read he expects to move like a fastball. The pitch's real movement against that is the
    // surprise; only its vertical part moves the bat's height.
    // The surprise is the type's own movement (step 1.4: not the move's extra, which would only move the
    // launch angle; the move acts through the bite below and through how the pitch looks, B3.pitch.look).
    const type = B3.data.PITCH[pitch.type], ff = B3.data.PITCH.FF;
    // A change-up's speed gap (Session 34, step 2.1e item 8): the slower it comes in under his fastball, the farther it drops below
    // where he expected one, TYPE.gapDrop inches a mph of gap beyond the type's usual (its share of an average fastball).
    const gd = kind.gapDrop ? kind.gapDrop * (fastball(w, pitch.fade) - pitch.speed - (1 - T().shareOf(pitch.type)) * T().PIT.velo) : 0;
    const surprise = unread(w, pitch) * (ff.vz - type.vz + gd); // above 0: the ball ends lower than he thought, so the bat is over it
    // The approach angle (R2.1d, SWING.vaa): a fastball flatter than its norm's ends above his bat (additive, X3).
    const V = S.vaa, va = V && V.types[pitch.type] && pitch.dvaa ? -V.in * pitch.dvaa : 0;
    // Where the bat passes (R2.4 step 4b9b, SWING.meet): it comes through on one path, so under a high ball and over a low one, and under a
    // pitch that rises more; by type too (near's mid and slope).
    const M = S.meet, up = pitch.z - 2.55;
    const meet = M.at - M.height * up - M.rise * (pitch.vz - 8) + near(w, pitch, 'mid') - near(w, pitch, 'slope') * up;
    const mean = kind.surprise * surprise * fool(pitch.move) + va + meet;
    // Spread: Contact, the type's bite (move makes it bigger), and distance from the middle of the zone.
    const edge = missEdge(w, pitch);
    // Off the plate an off-speed pitch keeps breaking away from the bat (TYPE.chase); from Session 13 the move (the grade until R2.1c) scales
    // that extra (fool: a better pitch breaks away more, a flat one hangs) when S.chaseMove is on.
    const ch = kind.chase === undefined ? 1 : kind.chase;
    const chase = S.chaseMove && ch > 1 ? 1 + (ch - 1) * fool(pitch.move) : ch;
    const loc = S.edgeSd * Math.max(0, edge + S.edgeFrom) + S.chaseSd * Math.max(0, chase + near(w, pitch, 'off')) * Math.max(0, edge);
    const bite = kind.bite * pitch.move * (kind.breaking ? w.b.bat.breakRead : 1); // Recognition tracks the break (Session 12)
    // The shape's counterweight (step 1.4, owner's choice: a value-neutral tilt): a ground-ball shape is
    // easier to square up, a fly-ball shape harder (SWING.shapeSd per unit of shape).
    const s = (pitch.shape || 0) / T().RATE.shape;
    const tilt = 1 - (s > 0 ? S.shapeSd[0] : S.shapeSd[1]) * s;
    // A faster bat costs accuracy (step 1.5, owner's choice, Session 10): the whole spread grows by speedCost per mph
    // of his average bat speed above an average hitter's (BAT.batSpeed), so Raw Power brings swing and miss, as in MLB.
    const cost = Math.exp(S.speedCost * (w.b.bat.batSpeed - T().BAT.batSpeed));
    // Contact also scales the location and movement parts (step 1.5 task 4: bat control; contactAll is the power on
    // his spread against an average hitter's, 0 for his own part only), so the best contact hitters reach real zone contact.
    const m = Math.pow(w.b.bat.contactSd / T().BAT.contactSd, S.contactAll); // his own Contact, not the platoon edge
    // Swing path (Session 11, owner's choice; R2.4 step 4b14, SWING.pathMiss): a Lift swing crosses the zone more steeply, so it misses
    // more, most of all up in the zone against fastballs. And some hitters are high-ball hitters, some low-ball hitters (SWING.highLow;
    // hidden, from the id). evenH: a wider spread costs a little more than a tighter one saves.
    const PM = S.pathMiss, HL = S.highLow, flat = pitch.type === 'FF' || pitch.type === 'SI' || pitch.type === 'FC';
    const byH = (w.b.bat.swingPath || 0) * knots(PM.at, flat ? PM.fast : PM.slow, pitch.z) + HL.sd * (w.b.bat.highLow || 0) * clamp(pitch.z - HL.mid, -HL.most, HL.most);
    const own = byH ? Math.exp(byH - S.evenH * byH * byH) : 1;
    // A harder thrower's pitches are harder to put the bat on (Session 13: Velocity brings whiffs, not weak contact): the whole
    // spread grows as (his fastball today / an average fastball, PIT.velo)^SWING.veloSd, his off-speed pitches too. R2.1b: his
    // fastball as the hitter feels it (perceived: his extension).
    // His speed today over his usual (PITCH.daySd's draw) counts a little more (R2.1b, G-SEP: the speed gap a hitter is set
    // for, MLB's secondaries +1.7 whiff points a mph of the day's fastball): x exp(SWING.todaySd x mph).
    const today = w.live && w.live.day ? Math.exp(S.todaySd * w.live.day) : 1;
    const velo = Math.pow(fastball(w, pitch.fade) * feel(w) / T().PIT.velo, S.veloSd) * today;
    // A better four-seamer or sinker is harder to put the bat on (Session 19: its ride or sink beats the bat, so MLB's four-seam
    // whiffs spread far more than velocity explains): the whole spread x its move^TYPE.moveSd; a flat one is easier.
    // [below average, above average]: an elite fastball stands out more than a flat one falls behind (MLB's four-seam whiffs
    // spread further above the median than below it).
    const gr = pitch.move === undefined ? 1 : pitch.move;
    const life = kind.moveSd ? Math.pow(gr, kind.moveSd[gr < 1 ? 0 : 1]) : 1;
    // Session 33 (step 2.1d item 2, owner's choice: Contact's parts split up): an off-speed pitch's late break is tracked by
    // Recognition (bat.track), not Contact; Contact keeps the location part and the fastballs' bite.
    const mb = kind.breaking ? w.b.bat.track : m;
    const sd = velo * life * cost * tilt * Math.sqrt(read.contactSd * read.contactSd + m * m * loc * loc + mb * mb * bite * bite) * own;
    // own (R2.4 step 4b10f; SWING.mistime.own and SWING.pass.own read it): his spread over an average hitter's for this very pitch, so
    // what his Contact, his Vision, his bat speed and his swing's path make of it.
    const B = T().BAT, r0 = read.contactSd * B.contactSd / w.b.bat.contactSd, b0 = kind.breaking ? bite / w.b.bat.breakRead * B.breakRead * B.track : bite;
    const mine = cost * own * Math.sqrt((read.contactSd * read.contactSd + m * m * loc * loc + mb * mb * bite * bite) / (r0 * r0 + loc * loc + b0 * b0));
    return { mean: mean, sd: sd, rec: read.rec, bats: w.bats, own: mine };
  }

  // Does a taken pitch hit the batter (Session 37, step 2.1h item 1, owner's choice C-b)? Only one crossing more than the zone's
  // half-width inside, by how far inside and how high (PITCH.hbp, MLB's chance from Statcast). Draws from g.rng only then.
  function hits(g, pitch) {
    const H = T().PITCH.hbp;
    if (!H) return false;
    const inside = (who(g).bats === 'R' ? -pitch.x : pitch.x) - B3.data.ZONE.halfWidth;
    if (inside <= 0) return false;
    const s = H.base + H.perFt * (inside + B3.data.ZONE.halfWidth) + (pitch.z < H.lowZ ? H.low : 0) + (pitch.z >= H.highZ ? H.high : 0);
    return g.rng.chance(1 / (1 + Math.exp(-s)));
  }

  // One collision of a round bat and a round ball (R2.4 steps 4b15c and 4b15e, SWING.hit). tilt: how far off the line the two close on
  // the ball is met, radians (+: the bat under it); vb, va: the ball's and the bat's speed, mph; down, up: how far the ball falls and the
  // bat climbs, degrees; spin: the ball's surface speed, mph. Along the line of centers the ball bounces back; across it the bat
  // drags the surface along, up to its grip. Launch (degrees) and exit speed.
  function collide(tilt, vb, va, down, up, spin) {
    const H = T().SWING.hit, c = Math.cos(tilt), n = Math.sin(tilt);
    const bx = -vb * Math.cos(down * RAD), bz = -vb * Math.sin(down * RAD), ax = va * Math.cos(up * RAD), az = va * Math.sin(up * RAD);
    const bn = bx * c + bz * n, bt = -bx * n + bz * c, an = ax * c + az * n, at = -ax * n + az * c, w = Math.max(0, an - bn);
    // whole (7b2c, null: off; state.md 536): the bounce softens with the whole speed they close at, not only its part along the line of centers.
    const out = (1 + H.q + H.qs * (160 - (H.whole ? Math.hypot(ax - bx, az - bz) : w))) * w, grip = H.grip * (at - bt - spin), slip = clamp(grip, -H.fric * out, H.fric * out);
    const vn = bn + out, vt = bt + slip, ox = vn * c - vt * n, oz = vn * n + vt * c;
    return { la: Math.atan2(oz, ox) / RAD, ev: Math.hypot(ox, oz) };
  }
  // How far the way ball and bat close on each other falls, radians.
  function closing(vb, va, down, up) {
    return Math.atan2(vb * Math.sin(down * RAD) + va * Math.sin(up * RAD), vb * Math.cos(down * RAD) + va * Math.cos(up * RAD));
  }
  // Where a swing that reaches the ball meets it: a share of the two radii together, + with the bat under. Its *where* error keeps its
  // place inside the reach, quantile for quantile, turned onto MLB's own miss (Savant's, square to the closing line): a bell round the
  // swing's usual miss, tighter for a better Launch rating. more: inches the bat passes farther over it; wider: x the bell's spread. Draws nothing.
  // usual: the swing's usual miss, where `mean` is the middle of the draw that decided whether it reached the ball (SWING.pass makes them differ;
  // left out, they are the same).
  function place(w, pitch, off, mean, sd, reach, more, wider, usual) {
    const H = T().SWING.hit, L = B3.league, up = mean > 0, F = (v) => (up ? L.pnorm(-(v - mean) / sd) : L.pnorm((v - mean) / sd));
    const a = F(-reach), b = F(reach), B = H.broad || [1, 0], // broad (7b2b, null: off; state.md 535): the bell's spread x this, its middle this many inches farther under
      m = H.c1 * ((usual === undefined ? mean : usual) + near(w, pitch, 'aim')) + more - B[1], s = H.s * wider * B[0] * w.b.bat.launchK / T().BAT.launchK;
    const A = L.pnorm((-H.R - m) / s), Z = L.pnorm((H.R - m) / s), q = Math.abs(b - a) < 1e-9 ? 0.5 : clamp((F(off) - a) / (b - a), 0, 1);
    let v = m + s * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9));
    const D = H.draw;
    if (D && Math.abs(v) > D.from) {
      const k = Math.pow(w.b.bat.contactSd / T().BAT.contactSd / D.mid, D.pow), t = Math.min(1, (Math.abs(v) - D.from) / (H.R - D.from));
      v = (v < 0 ? -1 : 1) * (D.from + (H.R - D.from) * k * t / (1 + (k - 1) * t));
    }
    return clamp(-v / H.R, -0.9995, 0.9995);
  }

  // Which way a ball leaves the bat, degrees toward the pull side (7b2a, SWING.steer; state.md 534). b: the bat's direction (ad), feet inside, the
  // turn (u: launch the bat's climb didn't give), launch, exit speed (7b2e), left-handed, the share of its best speed the ball lost, the hitter's own pull and scatter.
  function steer(C, r, b) {
    const soft = (x) => 3 * Math.log(1 + Math.exp(x / 3)), t = Math.min(40, Math.max(0, -b.u)) / 20, q = b.u * b.u / 1600;
    // The bat gives a bell: its middle follows the bat, an undercut ball goes the other way more than a topped one to the pull side; a big turn
    // and a mishit scatter it more.
    const mid = C.A + C.bat * b.ad + C.inside * b.inside - C.topped * b.u - (C.under - C.topped) * soft(b.u) + b.path;
    const y = mid + r.normal(0, b.wild * Math.exp(C.sd + C.lost * b.lost + C.turned * q / (1 + q)));
    // Few balls go anywhere, more of them the worse they were hit.
    const Y = C.stray;
    let p, air = 1 / (1 + Math.exp((10 - b.la) / 2));
    if (r.chance(1 / (1 + Math.exp(-(Y.at + Y.turned * t + Y.lost * b.lost))))) p = r.normal(Y.mid, Y.sd);
    else {
      // The curved map from there to the field, one for the ground and one for the air: what the bat aims `ground` or `air` [i] lands at field[i].
      // Balls gather toward both sides and thin out over the middle.
      const F = C.field, n = F.length - 1;
      let over = C.air;
      if (C.open) {
        // open (7b2e, left out: off; state.md 538): a ball that leaves far from where the bat points was met obliquely and has lost speed, so the
        // hardest balls seldom get there: each stretch of the air's map is e^open[i] wider for every 10 mph over 90, measured from center (field 0).
        const e = clamp((b.ev - 90) / 10, -3, 3), c = F.indexOf(0);
        over = [0];
        for (let i = 0; i < n; i++) over.push(over[i] + (C.air[i + 1] - C.air[i]) * Math.exp(C.open[i] * e));
        const mid0 = over[c] - C.air[c];
        over = over.map((v) => v - mid0);
      }
      const k = (i) => (1 - air) * C.ground[i] + air * over[i];
      if (y <= k(0)) p = F[0] + y - k(0);
      else if (y >= k(n)) p = F[n] + y - k(n);
      else { let i = 1; while (k(i) < y) i++; p = F[i - 1] + (F[i] - F[i - 1]) * (y - k(i - 1)) / (k(i) - k(i - 1)); }
      p += (b.L ? 0.5 : -0.5) * ((1 - air) * C.left[0] + air * C.left[1]); // left-handed batters pull more, on the ground most of all
    }
    // That is where it is picked up or comes down; its spin turns it on the way (B3.ball.flight), so it leaves the bat by that much less: the
    // direction q whose turn, by[launch] x v / sqrt(1 + v^2) with v = (q - at) / W, brings it to p (three steps of Newton's are enough).
    const D = C.turn;
    let j = 1; while (j < D.la.length - 1 && D.la[j] < b.la) j++;
    const f = clamp((b.la - D.la[j - 1]) / (D.la[j] - D.la[j - 1]), 0, 1);
    // turn.pow (7b2e, left out: off): the flight turns a hard ball farther, as its speed over 90 mph to this power, by launch.
    const T1 = (D.by[j - 1] + f * (D.by[j] - D.by[j - 1])) * (D.pow ? Math.pow(clamp(b.ev, 50, 120) / 90, D.pow[j - 1] + f * (D.pow[j] - D.pow[j - 1])) : 1);
    let q0 = p;
    for (let i = 0; i < 3; i++) { const v = (q0 - D.at) / D.W, h = Math.sqrt(1 + v * v); q0 -= (q0 + T1 * v / h - p) / (1 + T1 / (D.W * h * h * h)); }
    return q0;
  }

  function resolve(g, pitch, swing) {
    if (!swing.swing) return { r: hits(g, pitch) ? 'H' : call(g, pitch) };
    const r = g.rng, S = T().SWING, H = S.hit, w = who(g), hitter = w.b.bat;
    const tm = swing.timing;
    const e = expect(g, pitch);
    // With two strikes he shortens up (step 1.4): a smaller *where* error, a slower swing (SWING.slow.two).
    // R2.4 step 4b8: he starts to with one strike, and with none he is a little less accurate than his Contact says (SWING.noStrike).
    const two = g.strikes >= 2;
    const short = two ? S.twoStrike : g.strikes === 1 ? S.oneStrike : S.noStrike;
    // This swing's bat speed (step 1.5, Savant's units): his average, varying swing to swing.
    const z = Math.min(S.batCap, r.normal(0, 1)); // he can't swing faster than his ceiling
    // Slow swings (R2.4 step 4b19, SWING.slow): one that is late, very early, reaching off the plate or with two strikes is slower, and a
    // swing slowed a lot is slowed more still (the tail). dv: mph over his usual; some hitters' own swings differ more (steady: hidden, from the id).
    const W = S.slow, i = pitch.type === 'FF' || pitch.type === 'SI' || pitch.type === 'FC' ? 0 : 1;
    const soft = (x) => W.soft * (x / W.soft > 30 ? x / W.soft : Math.log(1 + Math.exp(x / W.soft)));
    // Early, back and up are [fastballs, slow pitches] (4b10g): a bat far ahead of a slow pitch is slower in MLB.
    const lost = W.late[i] * soft(tm - W.from[i]) + W.early[i] * soft(W.back[i] - tm + W.from[i]) +
      W.reach * Math.pow(Math.max(0, B3.data.zoneEdge(pitch.x, pitch.z) + W.near), W.pow) + (two ? W.two : 0);
    const over = (y) => Math.exp(W.own * (hitter.steady || 0)) * (W.up[i] + y - W.tail * Math.pow(Math.max(0, -y - W.tip), W.bend));
    const dv = over(S.batSd * z - lost) + hand(w, pitch, 'swing');
    const bat = hitter.batSpeed + dv;
    // R2.4 steps 4b10d and 4b10f (SWING.pass, [fastballs, slow pitches]): since his timing decides many of the misses (SWING.mistime, below), what
    // decides the rest is `share` of the *where* error's middle, moved `mid` inches up, and a spread that differs more from place to place (its
    // size against the group's usual `sd`, to the power 1 + wider) and from hitter to hitter (the hitter's part, e.own, to the power `own`).
    // `strikes` are the fastballs' own shares with no, one and two strikes, in place of SWING.noStrike to twoStrike.
    const P = S.pass, kind = i === 0 ? 0 : pitch.type === 'CH' || pitch.type === 'FS' ? 2 : 1, mean = P.mid[i] + P.share[i] * e.mean;
    const wide = e.sd * (i === 0 ? P.strikes[two ? 2 : g.strikes] : short) * (Math.pow(e.sd / P.sd[kind], P.wider[i]) * Math.pow(e.own, P.own - 1 - P.wider[i])), off = r.normal(mean, wide);
    // A harder swing misses more (4b10g, SWING.push): mph over his usual, at most `top`, where MLB's curve goes flat. MLB's price was read at the
    // same place and strikes, so what reaching and two strikes cost his speed is left out.
    const U = S.push, push = Math.min(U.top, over(S.batSd * z - W.late[i] * soft(tm - W.from[i]) - W.early[i] * soft(W.back[i] - tm + W.from[i])));
    const out = { r: 'S', off: Math.round(off * 100) / 100, bat: Math.round(bat * 10) / 10 };
    // A mistimed swing meets the ball with less of the bat in its path (the arc is off), so it misses more (4b10d, SWING.mistime): what being `at`
    // ms away costs the reach, as MLB's misses show; a bat far ahead of a slow pitch misses nearly every time. It depends on who swings too
    // (4b10f), as in MLB, where hitters differ more the worse they are timed: x (e.own)^own, and x e^(path x his Swing Path) for a steep swing.
    // R2.3j3b (s2's reach per type, state.md 257): the bat's reach x TYPE[t].reach; R2.4 step 4b21: and by how near the pitch is to each type.
    const O = T().TIMING.off, G0 = O ? gapOff(w, pitch) : 0, L = S.mistime, at = O ? O.at : L.at[i], cost = O ? (tm < at ? knots(O.gap, O.early, G0) : O.lateCost) : L.cost[i], u0 = (tm - at) / S.missMs, late = Math.exp(U.late[i] * push) * (Math.pow(e.own, L.own[i]) * Math.exp(L.path[i] * (hitter.swingPath || 0)));
    const reach = S.radius * T().TYPE[pitch.type].reach * Math.exp(near(w, pitch, 'reach') + hand(w, pitch, 'miss')) * Math.exp(-cost * late * u0 * u0);
    if (Math.abs(tm) > S.missMs || Math.abs(off) > reach) return out; // whiff
    // The contact (R2.4's joint build, state.md 509 to 516). First how far out front it is met: MLB's depth for this *when* error, fewer
    // inches a ms for a faster pitch; farther out for an inside pitch and, by type, a low one (hit.deep); less what our contact reads too
    // far out (hit.back).
    const inside = w.bats === 'R' ? -pitch.x : pitch.x; // feet toward the batter
    const A = S.along, depth = depthOf(tm), met0 = 30 + (depth - 30) * A.reach.share * Math.pow(86 / pitch.speed, A.reach.pow) + A.reach.inside * inside;
    const front = met0 - H.back - A.reach.low * H.deep[pitch.type] * clamp(pitch.z - 2.4, -1.2, 1.2), out0 = front + H.back;
    // Where the bat meets it for its two angles, and which way it points there (7b2g1, SWING.bat, null: off; state.md 546). A ms is worth more
    // inches on a slow pitch than `reach` gives, each type is met at its own place (by a hitter of the pitcher's own hand, then the other; a
    // left-hander's more), farther out the slower, lower and more inside it is (left out: no more than `reach` has it), a hitter leans early or
    // late by habit, and the bat's direction scatters by itself. Misses and the place along the bat keep `front`.
    const J = S.bat, lefty = w.bats === 'L';
    const meets = !J ? front : front + (depth - 30) * A.reach.share * (J.ms * Math.pow(86 / pitch.speed, J.pow) - Math.pow(86 / pitch.speed, A.reach.pow)) +
      near(w, pitch, '', w.bats === w.throws ? J.same : J.other) + (lefty ? near(w, pitch, '', J.left) : 0) + (!J.slower ? 0 :
      near(w, pitch, '', J.slower) * clamp(88 - pitch.speed, -15, 15) + near(w, pitch, '', J.higher) * clamp(pitch.z - 2.4, -1.2, 1.2) + near(w, pitch, '', J.inside) * clamp(inside, -1.2, 1.2));
    // 7b2g1n (state.md 581, 586): the bat turns more an inch on inside and on high balls (`side`, `high`: [fastballs, cutters, slow pitches], a share a
    // foot), farther to the pull side on a pitch that rises (`rise`), and its own draw of direction lifts its climb (`tie`).
    const m = pitch.type === 'FC' ? 1 : i === 0 ? 0 : 2, turn = !J || !J.side ? 1 : 1 + J.side[m] * clamp(inside, -1.5, 1.5) + J.high[m] * clamp(pitch.z - 2.4, -1.5, 1.5);
    const swung = J ? r.normal(0, J.sd) : 0;
    const points = !J ? 0 : J.per * turn * Math.pow(pitch.speed / 88, J.fast) * (meets - S.dir.at) + J.foot * inside + J.up * (pitch.z - 2.4) + J.mean +
      (J.rise ? knots(J.rise.x, J.rise.y, pitch.vz) : 0) - J.lean * (hitter.timingLean || 0) + swung;
    // Then where along the bat, inches from the body (516, SWING.along): an early bat has turned past the ball and meets it toward its end,
    // a late one toward the hands. One draw, for exit speed, miss and direction together. end: how far into the bat's end, 0 to 1.
    const zA = r.normal(0, 1), spot = A.at + A.per * (out0 - 30) - A.foot * inside - A.up * (pitch.z - 2.4) + A.sd * zA, end = 1 / (1 + Math.exp(-(spot - A.end[0]) / A.end[1]));
    // The bat passes farther over the ball at its end and past climb.from inches out front, where it has begun to climb over it.
    const out1 = J ? meets + H.back : out0, past = A.over * end + A.climb.fall * Math.max(0, out1 - A.climb.from) - A.climb.rise * clamp(out1 - 30, -20, 20);
    // Where on the bat's round side. A ball met near the center stays in front; one glanced goes back or away (hit.keep).
    const x = place(w, pitch, off, mean, wide, reach, past - hand(w, pitch, 'over'), (1 + A.wide * end) * Math.exp(-hand(w, pitch, 'meet')), e.mean);
    const K = H.keep, side = K.length > 3 && x * H.R < K[0] ? 3 : 1; // a topped ball (the bat over it) can have a cut of its own (7b2b)
    const glanced = !r.chance(1 / (1 + Math.pow(Math.abs((x * H.R - K[0]) / K[side]), K[side + 1])));
    // The bat's climb there, degrees: more out front, for a higher pitch, a harder swing, a Lift swing and a hitter who lofts the ball
    // (loft: hidden, from the id), less for a ground-ball shape (step 1.3); the rest is his Launch rating's noise.
    const path = hitter.swingPath || 0; // Swing path (Session 11): Lift raises his launch angle and pulls more
    const G = J ? J.climb : H; // `foot`: a foot inside; `noise`: the share of his Launch rating's noise that is left (7b2g1)
    const climb = G.at + (J ? (J.tie || 0) * swung + (J.rise ? J.rise.climb * (pitch.vz - 6) : 0) : 0) + G.per * (meets - 30) + G.up * (pitch.z - 2.55) + (J ? G.foot * inside : 0) + H.own * clamp(dv, -16, 8) + S.pathLA * path + (hitter.loft || 0) * S.loft -
      (pitch.shape || 0) + r.normal(0, hitter.launchSd * (J ? G.noise : 1));
    const vb = 0.915 * pitch.speed, fall = -pitch.vaa, spin = H.spin * pitch.vz, line = closing(vb, bat, fall, climb);
    const met = collide(Math.asin(x) + line, vb, bat, fall, climb, spin), square = collide(line, vb, bat, fall, climb, spin);
    // Exit speed: bat speed and pitch speed (Savant's most a swing can give), less for an off-center hit and one met off the bat's middle.
    // A faster bat also meets the ball a little off the barrel's sweet spot more often (step 1.5, owner's choice, Session 10:
    // a faster bat costs accuracy along the bat too): barrelCost of the exit speed per mph of his average bat speed.
    const along = Math.exp(-S.barrelCost * (hitter.batSpeed - T().BAT.batSpeed));
    const Y = S.hard, paid = Y ? bat - Y.rate * Y.soft * Math.log(1 + Math.exp((dv - Y.from) / Y.soft)) : bat;
    const top = H.top * along * (S.collision * pitch.speed * S.plateShare + (1 + S.collision) * paid);
    // Timing squares it up (Session 11, owner's choice): bat.square scales the losses (1 for an average hitter),
    // and a hitter who has faced him already squares him up a little better. pit.soft was Deception's contact skill (Session 19);
    // Deception is retired (spec section 3, owner's choice), so since R2.0b it is one league-wide constant (B3.tune.PIT.soft), a
    // level, not a skill; its removal waits for R2.3's second half with Gate 1 (state.md 223, 231)
    // R2.4 step 4b10h (SWING.barrelSlip): in MLB a faster bat loses little on its best-hit balls and more on the middling ones, so a
    // part of its price multiplies what a mishit loses, e^(barrelSlip x mph of his average bat speed above BAT.batSpeed).
    const sq = hitter.square * familiar(w).square * w.p.pit.soft * Math.exp(S.barrelSlip * (hitter.batSpeed - T().BAT.batSpeed));
    // Off center: a share (hit.off) of what the collision itself loses against a square hit, to hit.edge.lose; a ball met on its upper half
    // (the bat over it) loses more, growing with the inches (hit.edge: state.md 512).
    const E = H.edge, offCenter = Math.min(0.95, sq * H.off * Math.pow(Math.max(0, 1 - met.ev / square.ev), E.lose));
    const lossOver = x < 0 ? 1 - Math.min(E.most, sq * E.over * Math.pow(-x * H.R, E.pow)) : 1;
    const lossOff = clamp(1 - (1 - offCenter) * lossOver, 0, 0.95);
    // Along the bat (Session 23, owner's choice: a kind of weak contact; 516, MLB's bat tracking): a ball met short of `hand.from` inches
    // is jammed, one met at the end is soft too. It makes soft line drives and bloopers as well as soft grounders and fly balls; Timing
    // squares it up (sq), as for the other mishits.
    const lossBar = Math.min(0.9, sq * (A.hand.size * Math.pow(Math.max(0, A.hand.from - spot) / 10, A.hand.pow) + A.lose * end));
    // nEv: the exit speed's own noise.
    // slip (7b2c, null: off; state.md 536): a topped ball slips off the bat, and how much varies from swing to swing: it keeps e^(-size x
    // inches^pow x a draw), the draw a gamma of shape 2 around 1. It takes edge.over's place, whose loss was the same every time. Drawn below.
    let slip = 1;
    const evOf = (nEv) => top * (1 - lossOff) * (1 - lossBar) * slip + nEv;
    // A foul back or away (Session 33, step 2.1d item 1: squared-up % counted as Savant counts it, per bat contact with fouls)
    // gets its exit speed too, without the noise, and since 4b24 (520) its launch angle, as Savant's have: one that goes on backward
    // has its angle turned over. It has no direction. Kept apart from contact (out.ev, out.la), as it never goes to B3.ball. One that leaves backward is always one.
    if (glanced || Math.abs(met.la) >= 90) {
      out.r = 'F';
      // 7b2b (SWING.hit.graze, null: off; state.md 535): the bat's barrel hangs under the hands, so a ball sent up and back off it rolls over to the
      // side and leaves lower (graze: degrees the roll varies), at the speed the collision itself gave it. Read only: no play hangs on it.
      const roll = H.graze ? Math.cos((clamp(S.dir.tilt[0] - S.dir.tilt[1] * (pitch.z - 2.25), 15, 45) + r.normal(0, H.graze)) * RAD) : 0;
      out.ev = Math.round(Math.max(20, H.graze ? met.ev : evOf(0)) * 10) / 10;
      out.la = Math.round(clamp(H.graze ? Math.asin(clamp(Math.sin(met.la * RAD) * roll, -1, 1)) / RAD : met.la > 90 ? 180 - met.la : met.la < -90 ? -180 - met.la : met.la, -89, 89) * 10) / 10;
      return out;
    }
    if (H.slip && x < 0) slip = Math.exp(sq * H.slip[0] * Math.pow(-x * H.R, H.slip[1]) * Math.log((1 - r.next()) * (1 - r.next())) / 2);
    const ev = evOf(r.normal(0, S.evSd));
    const la = clamp(met.la, -89, 89), lift = met.la - climb; // lift: the launch the bat's path didn't give
    // The direction (R2.4 steps 4b15d and 4b15e, SWING.dir), degrees toward the pull side: where the bat points (farther around the farther
    // out front it meets the ball), a pitch inside, a Lift swing; and the bat's tilt, barrel under the hands, sends a ball met under
    // its center the other way and one topped to the pull side. At the bat's end the ball stops following the bat: its direction moves to
    // along.to and scatters along.loose more (516). The noise grows with the lift and with the speed lost to the mishit;
    // spray control (the Launch rating) narrows it.
    const Q = S.dir, u = clamp(lift, -70, 70), kept = clamp(1 - ev / met.ev, 0, 0.7), tilt = clamp(Q.tilt[0] - Q.tilt[1] * (pitch.z - 2.25), 15, 45) * RAD;
    const mid = Q.A - Math.tan(tilt) * u + Q.bat * (Q.per * (front - Q.at) + Q.foot * inside + Q.mean) + Q.in * inside + S.pathPull * path, aim = mid - end * (mid - A.to) + A.turn * zA * (1 - end);
    const noise = hitter.sprayNoise / T().BAT.sprayNoise * Math.hypot(Q.bat * Q.batSd * (1 - end), A.loose * end, (Q.sd + Q.wide * u * u / 1000) * (1 + Q.soft * kept * kept), Q.tilt[2] * RAD / Math.pow(Math.cos(tilt), 2) * u);
    // 7b2a (SWING.steer, null: off; state.md 534): MLB's rule in place of all that, fitted on fair and foul balls together.
    const pull = S.steer ? -steer(S.steer, r, { ad: J ? points : S.steer.per * (front - Q.at) + S.steer.foot * inside + S.steer.mean, inside: inside, u: u, la: la, ev: ev, L: w.bats === 'L',
      lost: clamp(1 - ev / (1.23 * bat + 0.2116 * pitch.speed), 0, 0.7), path: S.pathPull * path, wild: hitter.sprayNoise / T().BAT.sprayNoise }) : -aim + r.normal(0, noise), sp = w.bats === 'R' ? pull : -pull;
    const draw = () => Math.round(r.normal(0, 1) * 1000) / 1000;
    // sp: degrees from center, plus toward right field; pull: toward the pull side (minus: the opposite field).
    out.contact = { ev: Math.round(Math.max(20, ev) * 10) / 10, la: Math.round(clamp(la, -80, 89) * 10) / 10, sp: Math.round(sp * 10) / 10,
      pull: Math.round(-pull * 10) / 10, L: w.bats === 'L',
      depth: Math.round(depth * 10) / 10, // R2.3j3a: the contact depth (inches)
      // R2.3f5 (owner's choice, Dec 14: a mishit slows the batter out of the box): mis, the share of this swing's most exit speed
      // (top) the ball lost to the mishit (off center, along the bat, timing, the noise), 0 to 1. B3.ball reads it for the
      // batter's start (BALL.mishitBox); a real ball with no swing maps its exit speed over BALL.mishitTop instead.
      mis: Math.round(clamp(1 - ev / top, 0, 1) * 1000) / 1000,
      // For the ball's flight (B3.ball.flight): the launch the bat's path alone gave, this ball's draws of backspin, sidespin and drag
      // (R2.3c3 and R2.4's joint build), and the day's air, the game's one draw (B3.game). Drawn here, so the same contact always flies the same.
      aa: Math.round((la - lift) * 10) / 10, spinZ: draw(), cutZ: draw(), dragZ: draw(), airZ: g.airZ || 0 };
    // Fair or foul is B3.ball's, by the lines; only a ball beaten down behind the plate is a foul here.
    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';
    return out;
  }

  // 7b2g1n (TIMING.off, null: off; the working bat m9, state.md 581 and 586): a hitter is set for this pitcher's usual fastballs, so how many mph
  // under them the pitch is (gap) sets the middle of his *when* error and its spread, whether he picked the pitch up or not.
  function gapOff(w, pitch) { return (w.p.pit.usual === undefined ? w.p.pit.velo : w.p.pit.usual) - pitch.speed; }
  function offTiming(g, pitch, w, O) {
    const M = T().TIMING, bat = w.b.bat, G = gapOff(w, pitch), right = w.bats === 'R', k = pitch.type === 'FF' || pitch.type === 'SI' ? 0 : pitch.type === 'FC' ? 1 : pitch.type === 'CH' || pitch.type === 'FS' ? 3 : 2;
    const inside = right ? -pitch.x : pitch.x, toward = right ? -pitch.hx : pitch.hx, side = right ? -pitch.rx : pitch.rx, slow = clamp((G - 1.5) / 5, 0, 1), mix = (q) => q[0] + slow * (q[1] - q[0]);
    // What this pitcher's fastball makes him late by, over an average hitter's against 94 mph, less what he gears up for.
    const lateAt = (mph) => { const x = mph / M.lateSoft; return M.latePerMph * M.lateSoft * (x > 30 ? x : Math.log(1 + Math.exp(x))); };
    const late = (lateAt((pitch.speed + G + (w.throws === 'L' ? O.left : 0)) * feel(w) - bat.timingTop) - lateAt(2)) * (1 - M.gearUp);
    // The way the ball comes, degrees toward the hitter: from the release, and what its break adds.
    const line = Math.atan(-side / (60.5 - pitch.ext - 17 / 12)) / RAD;
    const mid = knots(O.gap, O.mid, G) + O.late * late + mix(O.up) * (pitch.vz - 8) + mix(O.toward) * toward + mix(O.side) * side -
      (O.angle * (line + O.bend * toward) + O.slow * line * G) * inside + (k === 3 ? O.change : 0) + (bat.timingLean || 0) +
      O.count[k] * M.wait[Math.min(g.balls, 3)][Math.min(g.strikes, 2)] + O.keep[k];
    const sd = knots(O.gap, O.sd, G) * bat.timingSd * (bat.timingCons || 1) / T().BAT.timingSd * familiar(w).timingSd;
    return Math.round((mid + g.rng.normal(0, sd)) * 100) / 100;
  }

  // A CPU hitter's *when* error. He times the fastball unless he reads the pitch, so slower pitches he
  // doesn't read make him early; faster pitches make him late and widen his spread (Velocity against Timing).
  function cpuTiming(g, pitch) {
    const w = who(g), M = T().TIMING;
    if (M.off) return offTiming(g, pitch, w, M.off); // 7b2g1n: set for this pitcher's fastballs
    const ff = fastball(w, pitch.fade), fe = feel(w), ext = w.p.pit.ext;
    const expected = pitch.speed + unread(w, pitch) * (Math.max(pitch.speed, ff) - pitch.speed);
    // ms early: he swings for a faster pitch. Measured against a fastball at refMph (step 1.4), so the speed
    // change counts as a share: a soft-tossing pitcher's change-up doesn't fool more than a hard thrower's.
    const early = M.readShare * (flightMs(pitch.speed, ext) - flightMs(expected, ext)) * ff / M.refMph * (T().TYPE[pitch.type].foolTime ? fool(pitch.move) : 1);
    // Late: rising smoothly with the pitch's speed over his timingTop (step 1.4: a soft step, so every mph of
    // Velocity counts, not only those past timingTop). The spread grows with speed as a power of it.
    // He also gears up for this pitcher's fastball: he starts earlier by `gearUp` of the lateness that
    // fastball would give him, on every pitch, so a harder thrower makes him early on the slower ones.
    const lateAt = (mph) => { const x = (mph - w.b.bat.timingTop) / M.lateSoft; return M.latePerMph * M.lateSoft * (x > 30 ? x : Math.log(1 + Math.exp(x))); };
    // R2.1b: the speeds he feels (perceived: the pitcher's extension), not the gun's.
    const late = lateAt(pitch.speed * fe) - M.gearUp * lateAt(ff * fe);
    // R2.2c: his hidden consistency (timingCons) widens or narrows the spread, and his hidden lean (timingLean) shifts it.
    const sd = w.b.bat.timingSd * (w.b.bat.timingCons || 1) * familiar(w).timingSd * Math.pow(pitch.speed * fe / M.refMph, M.sdPow); // familiarity: times him better
    // R2.4 step 4b10d (TIMING.wait): he looks for a fastball early and waits with two strikes: ms by count, [balls][strikes].
    const wait = M.wait[Math.min(g.balls, 3)][Math.min(g.strikes, 2)];
    return Math.round(late - early + (w.b.bat.timingLean || 0) + wait + g.rng.normal(0, sd));
  }

  // Feet a type falls on its way at an average pitcher's speed (4b10c): gravity over its flight, less its own lift.
  function fallOf(type) {
    const D = B3.data.PITCH[type], t = flightMs(T().PIT.velo * T().shareOf(type), T().PIT.ext) / 1000;
    return 0.5 * T().PITCH.approach.g * t * t - D.vz / 12;
  }

  // A CPU hitter's read of where the pitch will cross, for swing or take. He reads a share of the
  // pitch's movement (Recognition against Deception) and takes the rest for a fastball's, so a slider
  // off the plate or a curve in the dirt can look like a strike; then his judgment (Discipline) adds
  // noise and a lean toward seeing balls as strikes (poor Discipline shows mostly as chasing). Returns
  // the spot he sees { x, z } and edge, its distance from the zone's edge in feet as he judges it
  // (below 0: it looks like a strike).
  function look(g, pitch) {
    const w = who(g), C = T().CPU.swing;
    const u = unread(w, pitch);
    const type = B3.data.PITCH[pitch.type], ff = B3.data.PITCH.FF;
    const mirror = pitch.throws === 'L' ? -1 : 1;
    const hx = mirror * (type.hx + u * (ff.hx - type.hx));
    // Only movement beyond the type's average fools him (step 1.4): a below-average pitch looks like what it is.
    // A below-average one fools him less (the error shrinks with the move).
    const g1 = pitch.move || 1, gm = Math.max(1, g1), k = C.lookShare * Math.min(1, g1) / 12;
    let x = pitch.x + k * (hx - mirror * type.hx * gm);
    // A misread draws his eye toward the zone, never away from it (step 1.5 task 4, lookCloser): a pitch he takes for a
    // fastball looks like a strike, so being fooled shows as chasing (MLB 2024: hitters swing at off-speed strikes as
    // often as at fastball strikes, 68.6% and 67.3%, and chase off-speed balls more, 32.3% against 24.8%).
    if (C.lookCloser && Math.abs(x) > Math.abs(pitch.x)) x = pitch.x;
    // Its height (R2.4 step 4b10c, CPU.swing.seem): he must choose before the pitch is done falling, so it seems headed higher than it
    // ends by a share (by strikes) of what its type falls past what he expects of any pitch (at), and lower if it falls less. The type's own
    // fall, not this throw's: MLB's hitters aren't fooled more by a curve that falls more than others'. One he didn't pick up seems so by unread
    // more. Below the zone each foot counts for less, by strikes (low); his upper edge moves by strikes (high, feet lower) and for a type (top).
    const E = C.seem, Z = B3.data.ZONE, n = Math.min(g.strikes, 2);
    let z = pitch.z + (E.share[n] + E.unread * u) * (fallOf(pitch.type) - E.at);
    if (z < Z.bottom) z = Z.bottom - (Z.bottom - z) * E.low[n];
    else if (z > (Z.bottom + Z.top) / 2) z += E.high[n] + (E.top[pitch.type] || 0);
    // An early read helps him lay off a breaking ball (Session 33, step 2.1d item 4, owner's choice): an off-speed pitch he picked
    // up that is headed off the plate looks farther off by his Recognition's bat.layOff (a poor recognizer's, below 0, closer).
    const lay = T().TYPE[pitch.type].breaking && B3.data.zoneEdge(pitch.x, pitch.z) > 0 ? (1 - u) * (w.b.bat.layOff || 0) : 0;
    // With two strikes he commits sooner, so he judges more roughly (Session 18, CPU.swing.twoSd).
    let sd = g.strikes >= 2 ? Math.hypot(w.b.bat.judgeSd, C.twoSd) : w.b.bat.judgeSd;
    // A harder thrower rushes his decision (Session 36, step 2.1g item 2, V1, owner's choice): he must start sooner for this
    // pitcher's fastball, so on every pitch he judges more roughly and leans toward swinging, by the mph of the fastball he
    // gears up for (as cpuTiming's gearUp) over the average's: his noise x exp(rush.sd x mph), his line rush.lean feet a mph
    // toward a strike. A soft-tosser's the other way. MLB's same pitcher a mph faster: chase +0.70, walks -0.27.
    let rush = 0;
    if (C.rush) {
      const v = fastball(w, pitch.fade) * feel(w) - T().PIT.velo; // R2.1b: as he feels it (perceived)
      sd *= Math.exp(C.rush.sd * v);
      rush = C.rush.lean * v;
    }
    // Off the plate across, inside and away aren't alike (Session 37, step 2.1h item 1; Claude's default): a pitch off the inside
    // edge looks side.inside feet nearer a strike (he protects his body's side of the plate), one off the outside edge side.away
    // feet farther (MLB 12 Statcast days, at the zone's heights: swing % 0.83-1.0 / 1.0-1.2 / 1.2-1.4 ft from the middle 55 / 43
    // / 30 inside, 44 / 32 / 22 away; the engine had them alike, 49 / 36 / 24 and 48 / 36 / 23).
    let side = 0;
    if (C.side && Math.abs(pitch.x) > B3.data.ZONE.halfWidth) side = ((w.bats === 'R' ? -pitch.x : pitch.x) > 0 ? C.side.inside : -C.side.away);
    return { x: x, z: z, edge: roundEdge(x, z, C.eyeRound) + lay - w.b.bat.judgeLean - rush - side - C.eyeOut + g.rng.normal(0, sd) };
  }

  B3.pitch = {
    look: look,
    throw: throwPitch,
    missSize: missSize,
    missOf: missOf,
    onAxis: onAxis,
    call: call,
    callEdge: callEdge,
    resolve: resolve,
    cpuTiming: cpuTiming,
    expect: expect,
    place: place,
    breakOf: breakOf,
    scatter: scatter,
    approach: approach,
    fade: fade,
    flightMs: flightMs,
    who: who
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
