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
//           ball). Its spread comes from Contact, the pitch type's bite and how far from the middle the
//           pitch is; its mean from movement the hitter doesn't read (Recognition against Deception and
//           the pitch's move, its movement against its type's norm). Past the bat's radius it is a whiff, near it a foul; otherwise it sets the
//           launch angle (over the ball is a ground ball) and costs exit speed.
// Your own batting is timing only: the UI gives the *when*, and your hitter's ratings roll the *where*.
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

  const MPH = 5280 / 3600; // feet per second in one mph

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
  // by SWING.depthMap { tm: [ascending], depth: [descending] }, the engine's and MLB's balls-in-play quantiles; null with no table.
  function depthOf(tm) {
    const D = T().SWING.depthMap;
    return D ? knots(D.tm, D.depth, tm) : null;
  }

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

  // A pitch's early path (R2.3k2, the tunnel; docs/overhaul/phase2-r23.md 6.3 item 3b): where it is 20 ft past the 50 ft mark (y = 30
  // ft from the plate's point, as MLB's H3), [x, z] feet, from the release (ext ft out, rz up, rx catcher's right), the spot where
  // it crosses (x, z) and its break (ivb up, hx catcher's right, inches), on the engine's own flight (approach: the break built over
  // PITCH.approach.breakFt feet, so its steady push over the whole flight is the break x (flight / that part)^2, and gravity; the
  // mean speed): with a steady push the path bends off the straight line by -push x s(1 - s) at the share s of the distance (Claude's
  // default; R2.3k1's hook had the break without the flight's factor). Draws no random numbers.
  function earlyPath(speed, ext, rz, rx, x, z, ivb, hx) {
    const A = T().PITCH.approach, yr = 60.5 - (ext === undefined ? T().PIT.ext : ext), D = yr - A.frontFt;
    const t = D / (speed * MPH * T().PITCH.avgSpeedShare), s = (yr - 30) / D, f = 1 / Math.pow(Math.min(1, (A.breakFt - A.frontFt) / D), 2);
    const bx = f * hx / 12, bv = f * ivb / 12 - 0.5 * A.g * t * t;
    return [rx + s * (x - rx) - bx * s * (1 - s), rz + s * (z - rz) - bv * s * (1 - s)];
  }
  // How closely an early path matches the PA's previous pitch's (R2.3k2): max(0, 1 - distance / PITCH.tunnelCut), 0 for the PA's
  // first pitch or the same type (MLB's H3 grouped tunnels by different-type pairs). prev = g.tun: { type, ep } of the last pitch
  // thrown, kept only within the PA (a PA's first pitch comes at 0-0, and every pitch after it moves the count or ends the PA).
  function matchOf(g, type, ep) {
    const pv = g.balls === 0 && g.strikes === 0 ? null : g.tun;
    if (!pv || !ep || pv.type === type) return 0;
    return Math.max(0, 1 - Math.hypot(ep[0] - pv.ep[0], ep[1] - pv.ep[1]) / T().PITCH.tunnelCut);
  }
  // A pitch's PLANNED early path (R2.3k2, the CPU's choice): to the target (a.x, a.z) at his speed for the type with the type's norm
  // break at his arm angle and extension (B3.tune.moveModel), as R2.3k1's hook. null for a type with no model.
  function plannedPath(w, a) {
    const pit = w.p.pit, type = B3.data.PITCH[a.type];
    if (!type || !T().MOVE.model[a.type]) return null;
    const mirror = w.throws === 'L' ? -1 : 1, ext = pit.ext === undefined ? T().PIT.ext : pit.ext;
    const gap = pit.gaps ? pit.gaps[a.type] : undefined, speed = gap === undefined ? pit.velo * type.v : pit.velo - gap;
    const b = T().moveModel(a.type, speed, pit.armAngle, ext);
    return earlyPath(speed, ext, pit.relZ === undefined ? 6 : pit.relZ, -mirror * (pit.relX || 0), a.x, a.z, b[0], -mirror * b[1]);
  }

  // Craftiness and Game Calling as the engine reads them (R2.3k2; read from the stored ratings at the pitch, not the inputs, so
  // the rating contract is untouched while they're off): { z, low } the pitcher's Craftiness z = (rating - 50) / RATE.tend.sd and
  // whether it's under 50, call the catcher's Game Calling z (0 without one: a non-catcher behind the plate calls as a 50).
  function craftOf(g) {
    const f = g.teams[1 - g.half], sd = T().RATE.tend.sd, rt = (id) => (f.players[id] && f.players[id].ratings) || {};
    const p = rt(f.pitcher), c = rt(f.byPos.C), has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
    const cr = has(p, 'craftiness') ? p.craftiness : 50;
    return { z: (cr - 50) / sd, low: cr < 50, call: has(c, 'gameCalling') ? (c.gameCalling - 50) / sd : 0 };
  }

  function throwPitch(g, a) {
    const r = g.rng, P = T().PITCH, w = who(g);
    const type = B3.data.PITCH[a.type];
    // His fade wears down all three (the owner's choice, Session 16): speed, Command's scatter and the pitch's movement (its grade until R2.1c).
    const d = fade(w.p, w.live);
    let sd = w.p.pit.commandSd * Math.exp(P.fade.command * d);
    // Now and then a wild pitcher badly misses his spot (Session 34): the chance grows with how much wider his scatter is than average.
    const wild = P.wild && P.wild.share && sd > T().PIT.commandSd ? Math.min(P.wild.max, P.wild.share * Math.pow(sd / T().PIT.commandSd - 1, P.wild.power)) : 0;
    if (wild > 0 && r.chance(wild)) sd *= P.wild.size;
    const x = a.x + r.normal(0, sd), z = a.z + r.normal(0, sd);
    // A change-up with its own speed gap (Session 34) comes in that many mph under his fastball; other pitches at their type's share.
    const gap = w.p.pit.gaps ? w.p.pit.gaps[a.type] : undefined;
    // R2.1c: the type's own speed for him (MOVE.speedSd, a fixed offset from his id: the league's slider and curve speeds spread).
    const own = w.p.pit.resid ? w.p.pit.resid[a.type] : undefined;
    const spd = own && T().MOVE.speedSd[a.type] ? T().MOVE.speedSd[a.type] * own.spd : 0;
    const speed = Math.round(((gap === undefined ? fastball(w, d) * type.v : fastball(w, d) - gap) + spd + r.normal(0, P.speedSd)) * 10) / 10;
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
    // The tunnel (R2.3k2): this throw's early path and its match with the PA's previous pitch's; then it becomes the previous.
    const ep = earlyPath(speed, w.p.pit.ext, w.p.pit.relZ, -mirror * w.p.pit.relX, x, z, br.ivb, -mirror * br.hb);
    const tm = matchOf(g, a.type, ep); // the game keeps this pitch as the previous one (game.js pitchDone: g.tun)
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
      ext: w.p.pit.ext, rz: w.p.pit.relZ, rx: -mirror * w.p.pit.relX,
      ep: ep, tm: tm // R2.3k2: the early path [x, z] ft and its match with the previous pitch's (0 to 1)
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

  // The umpire's call on a taken pitch. Borderline pitches go either way; Framing moves the edge.
  function call(g, pitch) {
    const P = T().PITCH, w = who(g);
    const frame = clamp(w.c.fld.framing, -P.framingCap, P.framingCap);
    const d = B3.data.zoneEdge(pitch.x, pitch.z) - frame;
    const pStrike = 1 / (1 + Math.exp(d / P.callWidth));
    return g.rng.chance(pStrike) ? 'C' : 'B';
  }

  // The hitter's read of this pitch: recognition against the pitcher's deception, plus the platoon edge and familiarity.
  function readOf(w) {
    const L = T().PLATOON;
    const opp = w.bats !== w.throws ? 1 : -1;
    return {
      // Deception multiplies the share he doesn't read (step 1.4: the mirror of Recognition, which shrinks it), and so does
      // having faced him already this game (Session 17: familiarity, a few points of Recognition a time).
      rec: clamp(1 - (1 - w.b.bat.recognition) * w.p.pit.deception * familiar(w).unread + L.recognition * opp, 0, 0.98),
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
    return clamp(1 - (1 - readOf(w).rec) * Math.max(0, 1 + P.moveHide * (g - 1)) * by, 0, 0.98);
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
    return pitch.read === undefined ? 1 - readChance(w, pitch.move) : pitch.read ? 0 : 1;
  }

  // The *where* error's mean and spread for this pitch, in inches (above 0: the bat passes over the ball).
  function expect(g, pitch) {
    const w = who(g), S = T().SWING, kind = T().TYPE[pitch.type];
    const read = readOf(w);
    // A pitch he doesn't read he expects to move like a fastball. The pitch's real movement against that is the
    // surprise; only its vertical part moves the bat's height.
    // The surprise is the type's own movement (step 1.4: not the move's extra, which would only move the
    // launch angle; the move acts through the bite below and through how the pitch looks, B3.pitch.look).
    const type = B3.data.PITCH[pitch.type], ff = B3.data.PITCH.FF;
    // A change-up's speed gap (Session 34, step 2.1e item 8): the slower it comes in under his fastball, the farther it drops below
    // where he expected one, TYPE.gapDrop inches a mph of gap beyond the type's usual (its share of an average fastball).
    const gd = kind.gapDrop ? kind.gapDrop * (fastball(w, pitch.fade) - pitch.speed - (1 - type.v) * T().PIT.velo) : 0;
    const surprise = unread(w, pitch) * (ff.vz - type.vz + gd); // above 0: the ball ends lower than he thought, so the bat is over it
    // The approach angle (R2.1d, SWING.vaa): a fastball flatter than its norm's ends above his bat (additive, X3).
    const V = S.vaa, va = V && V.types[pitch.type] && pitch.dvaa ? -V.in * pitch.dvaa : 0;
    const mean = kind.surprise * surprise * fool(pitch.move) + va;
    // Spread: Contact, the type's bite (move makes it bigger), and distance from the middle of the zone.
    const edge = B3.data.zoneEdge(pitch.x, pitch.z);
    // Off the plate an off-speed pitch keeps breaking away from the bat (TYPE.chase); from Session 13 the move (the grade until R2.1c) scales
    // that extra (fool: a better pitch breaks away more, a flat one hangs) when S.chaseMove is on.
    const ch = kind.chase === undefined ? 1 : kind.chase;
    const chase = S.chaseMove && ch > 1 ? 1 + (ch - 1) * fool(pitch.move) : ch;
    const loc = S.edgeSd * Math.max(0, edge + S.edgeFrom) + S.chaseSd * chase * Math.max(0, edge);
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
    // Swing path (Session 11, owner's choice): a Lift swing crosses the zone more steeply and misses a little more.
    const sp = w.b.bat.swingPath || 0;
    const path = 1 + (sp < 0 ? S.pathSd[0] : S.pathSd[1]) * sp;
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
    const sdOf = (cs, mm, mbb) => velo * life * cost * tilt * path * Math.sqrt(cs * cs + mm * mm * loc * loc + mbb * mbb * bite * bite);
    const sd = sdOf(read.contactSd, m, mb);
    // R2.2s (plan check item 1): the same swing with his Contact at 50, for the quality offset (resolve): both of Contact's terms swapped
    // (his own spread, read.contactSd with the platoon factor kept, and m), every other part of the spread kept (velocity, life, bite,
    // location, the bat-speed cost, Vision's track). A Contact-50 hitter's is his own (sd50 === sd, so the map short-circuits).
    const sd50 = w.b.bat.contactSd === T().BAT.contactSd ? sd : sdOf(read.contactSd * (T().BAT.contactSd / w.b.bat.contactSd), 1, kind.breaking ? w.b.bat.track : 1);
    return { mean: mean, sd: sd, sd50: sd50, rec: read.rec, bats: w.bats, cost: cost };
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

  // The quality offset (R2.2s, plan check item 1, the architect's mechanism; Claude's default in its details): the *where* error off, drawn
  // from N(mean, sd), decided whiff, foul or fair; inside the band it landed in ([lo, hi]: the fair core, or one side's foul ring) it maps
  // by its quantile onto the same quantile of the same swing with Contact at 50, N(mean, sd50). So Contact moves whiffs, fouls and balls
  // in play only, and the quality of the contact (exit speed, launch angle, the spray's mishit noise) is the league's for that band;
  // Barrel acts through bat.square alone. Draws no random numbers. A band with almost no mass (under 1e-9) keeps the raw offset.
  function quality(off, mean, sd, sd50, lo, hi) {
    if (sd50 === sd || !(hi > lo)) return off;
    const L = B3.league, up = (lo + hi) / 2 > mean; // work in the tail the band sits in, for precision
    const cdf = (x, s) => (up ? L.pnorm(-(x - mean) / s) : L.pnorm((x - mean) / s));
    const a = cdf(lo, sd), b = cdf(hi, sd), a5 = cdf(lo, sd50), b5 = cdf(hi, sd50);
    if (Math.abs(b - a) < 1e-9 || Math.abs(b5 - a5) < 1e-9) return off;
    const t = a5 + (cdf(off, sd) - a) / (b - a) * (b5 - a5);
    const x = mean + sd50 * (up ? -L.qnorm(t) : L.qnorm(t));
    return x < lo ? lo : x > hi ? hi : x;
  }

  function resolve(g, pitch, swing) {
    if (!swing.swing) return { r: hits(g, pitch) ? 'H' : call(g, pitch) };
    const r = g.rng, S = T().SWING, w = who(g);
    const tm = swing.timing;
    const e = expect(g, pitch);
    // With two strikes he shortens up (step 1.4): a smaller *where* error, less exit speed.
    const two = g.strikes >= 2;
    // This swing's bat speed (step 1.5, Savant's units): his average, varying swing to swing, slower with two strikes.
    // A swing harder than his usual is a little less accurate (step 1.5: effort), a softer one a little more.
    const z = Math.min(S.batCap, r.normal(0, 1)); // he can't swing faster than his ceiling
    const bat = w.b.bat.batSpeed + S.batSd * z - (two ? S.twoStrike[1] : 0);
    const off = r.normal(e.mean, e.sd * (two ? S.twoStrike[0] : 1) * Math.max(0.5, 1 + S.effort * z));
    const out = { r: 'S', off: Math.round(off * 100) / 100, bat: Math.round(bat * 10) / 10 };
    // A mistimed swing meets the ball with less of the bat in its path (the arc is off), so it misses more.
    const v = tm / S.missMs;
    const radius = S.radius * Math.max(0, 1 - S.timeRadius * v * v);
    if (Math.abs(tm) > S.missMs || Math.abs(off) > radius) return out; // whiff
    // Glancing contact is fouled back. The faster the pitch, the more of it goes back (step 1.5 task 4: on a glancing hit the
    // ball keeps much of its own speed toward the catcher), so the fair core narrows as (foulRef / speed)^foulPow.
    // Session 13: the speed is the type's typical one (its share of an average fastball, PIT.velo), blended with this pitch's
    // by S.foulSpeedShare (0: the type's only): MLB's fastball/off-speed foul split stays, but a pitcher's own velocity no
    // longer moves his BABIP (with this pitch's speed a slow thrower's glancing hits stayed fair as pop-ups and topped balls).
    const typical = T().PIT.velo * B3.data.PITCH[pitch.type].v;
    const fair = radius * S.foulBack * Math.pow(S.foulRef / (typical + S.foulSpeedShare * (pitch.speed - typical)), S.foulPow);
    // A mistimed swing that still reaches the ball meets it at an angle, so more of it is fouled away (Session 25, owner's choice: fix
    // Velocity's exit-speed miss): the fair core narrows by timeFoul x the square of the *when* error's share of missMs. A harder
    // thrower's late swings end as fouls and strikeouts more than as weak balls in play, as in MLB.
    const core = fair * Math.max(0, 1 - S.timeFoul * v * v);
    // R2.2s: the quality offset (quality, above) inside the band the ball landed in; it, not off, sets the contact's quality below.
    // SWING.qualityBand 'band' (the plan's, built): off decides foul or fair, then maps inside its band. 'contact' (the variant, off by
    // default; for the architect's review): off maps inside the whole reach [-radius, radius] first and that decides foul or fair too,
    // so Contact moves whiffs only and the foul share of a hitter's contact is Contact 50's.
    const ef = (two ? S.twoStrike[0] : 1) * Math.max(0.5, 1 + S.effort * z);
    const whole = S.qualityBand === 'contact' && e.sd50 !== e.sd;
    const offC = whole ? quality(off, e.mean, e.sd * ef, e.sd50 * ef, -radius, radius) : off;
    const foul = Math.abs(offC) > core;
    const offQ = e.sd50 === e.sd ? off : whole ? offC : quality(off, e.mean, e.sd * ef, e.sd50 * ef,
      foul ? (off > 0 ? core : -radius) : -core, foul ? (off > 0 ? radius : -core) : core);
    // Exit speed: bat speed and pitch speed (Savant's most a swing can give), less for an off-center hit and for bad timing.
    const u = offQ / fair;
    // A faster bat also meets the ball a little off the barrel's sweet spot more often (step 1.5, owner's choice, Session 10:
    // a faster bat costs accuracy along the bat too): barrelCost of the exit speed per mph of his average bat speed.
    const along = Math.exp(-S.barrelCost * (w.b.bat.batSpeed - T().BAT.batSpeed));
    const top = along * (S.collision * pitch.speed * S.plateShare + (1 + S.collision) * bat);
    // A pitch away from the middle is hit off the end of the bat or jammed: less exit speed (step 1.3).
    const away = Math.max(0, B3.data.zoneEdge(pitch.x, pitch.z) + S.edgeFrom);
    // Off center (step 1.5): the loss grows with the *where* error to offPow, a little less under the ball than over it.
    // Timing squares it up (Session 11, owner's choice): bat.square scales both losses (1 for an average hitter).
    // and a hitter who has faced him already squares him up a little better. pit.soft was Deception's contact skill (Session 19);
    // Deception is retired (spec section 3, owner's choice), so since R2.0b it is one league-wide constant (B3.tune.PIT.soft), a
    // level, not a skill; its removal waits for R2.3's second half with Gate 1 (state.md 223, 231)
    const sq = w.b.bat.square * familiar(w).square * w.p.pit.soft;
    // Off the plate (Session 21) an off-center hit loses more: x (1 + chaseOff x feet outside the zone), so a chased pitch is
    // mostly met weakly while a squared-up one still comes off hard (Statcast 2024: 0.4-0.7 ft off, 74.3 mph on average and
    // 11% hit 95+).
    const outside = Math.max(0, B3.data.zoneEdge(pitch.x, pitch.z));
    // Contact quality from Contact to Timing (Session 37, step 2.1h item 3, H-a, the owner's idea): the loss per inch off center x
    // (his Contact's spread / an average hitter's)^-(contactLoss x offPow), so a good-contact hitter's smaller misses buy him less exit
    // speed than before (his whiffs and fouls, which only ask whether the bat reaches the ball, are unchanged) and Timing's
    // square (bat.square, a wider table) carries more of it. MLB 2024-2026: squared-up % per zone-contact point at the same bat speed
    // 0.226 (the engine had 0.508).
    const cl = S.contactLoss ? Math.pow(w.b.bat.contactSd / T().BAT.contactSd, -S.contactLoss * S.offPow) : 1;
    // R2.2e (Claude's default, the architect's R2.2s tails): a foul's off-center loss x SWING.foulLoss, so fouls are squared up at MLB's
    // share of fair balls' rate (a foul's exit speed is only counted, never played: no game changes).
    const lossOff = Math.min(0.9, (foul ? S.foulLoss : 1) * cl * sq * S.offLoss * (1 + S.chaseOff * outside) * Math.pow(Math.abs(u), S.offPow) * (u < 0 ? S.offUnder : 1));
    // Along the bat (Session 23, owner's choice: a new kind of weak contact): where on the barrel the bat meets the ball, inches from its
    // sweet spot toward the handle (above 0: jammed) or the end (below 0). A pitch inside and a late swing jam him, a pitch away and
    // an early swing catch the end; the rest is noise. It costs exit speed but not launch angle, so it makes soft line drives and
    // bloopers as well as soft grounders and fly balls; Timing squares it up and Deception makes it worse (sq), as for the other
    // mishits. Statcast 2024's bat tracking: with the bat square to the ball, exit speed peaks where the ball meets the bat 44-52
    // inches from the batter and falls off both ways (B3.tune.SWING.bar).
    const inside = w.bats === 'R' ? -pitch.x : pitch.x; // feet toward the batter
    const B = S.bar;
    // R2.3j3a: this contact's depth, and the exit speed it keeps (SWING.depthLoss { at: [depths ascending], mul: [...] }, 1 out front).
    const depth = depthOf(tm), dLoss = depth !== null && S.depthLoss ? knots(S.depthLoss.at, S.depthLoss.mul, depth) : 1;
    // nBar and nEv are this contact's two random parts (where on the barrel, and the exit speed's own noise).
    const evOf = (nBar, nEv) => {
      const barErr = B.perFt * inside + B.perMs * tm + nBar;
      const lossBar = Math.min(0.9, sq * B.loss * Math.pow(Math.abs(barErr) / 10, B.pow) * (barErr > 0 ? B.jam : 1));
      return top * (1 - lossOff) * (1 - lossBar) * (1 - sq * S.timeLoss * v * v * (v > 0 ? 1 + S.lateLoss : 1)) * (1 - S.locLoss * away) * dLoss + nEv;
    };
    // A foul back or away (Session 33, step 2.1d item 1: squared-up % counted as Savant counts it, per bat contact with fouls)
    // gets its exit speed too, worked out with both random parts at their middle (no extra random draws, so games play out
    // the same); it has no launch angle or direction. Kept apart from contact (out.ev), as it never goes to B3.ball.
    if (foul) { out.r = 'F'; out.ev = Math.round(Math.max(20, evOf(0, 0)) * 10) / 10; return out; }
    // R2.2b (Claude's default, B3's effort): a swing harder than his usual meets the ball off the barrel's sweet spot more often (the
    // bar's noise x (1 + effortBar x z)), so it gains less exit speed than its bat speed alone gives (MLB within a hitter: +0.62 mph a
    // mph of the swing's own bat speed) while its *where* error, and so its whiffs, barely moves (effort).
    const ev = evOf(r.normal(0, B.sd * Math.max(0.5, 1 + (S.effortBar || 0) * z)), r.normal(0, S.evSd));
    // Launch angle: over the ball drives it down; high pitches go up. Launch sets the band.
    // The pitch's shape tilts it: a ground-ball shape (above 0) lowers the launch angle (step 1.3: a tilt,
    // not a quality, so it adds no movement for the hitter to misread).
    // The *where* error's part bends steeper toward the bat's edge (step 1.5): pop-ups and chopped grounders.
    // R2.2b (Claude's default, B3): a faster bat's extra *where* spread (speedCost) moves contact and misses but not the launch angle's
    // spread (MLB: LA spread +0.09 a mph of bat speed across hitters, attack angle held): the launch angle reads the *where* error
    // scaled back by costLA's share of the cost factor (1: all of it; e.cost is 1 for an average bat, so an average hitter is as before).
    const offLA = offQ / Math.pow(e.cost, S.costLA || 0), uLA = offLA / fair; // R2.2s: the quality offset
    const lift = -w.b.bat.launchK * offLA * (1 + (offLA < 0 && S.launchCurveUnder !== undefined ? S.launchCurveUnder : S.launchCurve) * offLA * offLA); // degrees from hitting under (+) or over (-) the center
    const path = w.b.bat.swingPath || 0; // Swing path (Session 11): Lift raises his launch angle and pulls more
    // A squared-up ball leaves near the swing's plane; a mishit's angle scatters more (Session 23: SWING.launchBase, the share of his
    // launch noise on a dead-center hit, growing to all of it at the glancing edge, as the spray's sprayBase).
    const lq = S.launchBase + (1 - S.launchBase) * Math.min(1, Math.abs(uLA));
    const la = S.attack + S.pathLA * path + T().TYPE[pitch.type].lift - (pitch.shape || 0) + lift + S.heightLA * (pitch.z - 2.55) + r.normal(0, w.b.bat.launchSd * lq);
    // Spray: worked out for the pull side (minus), then turned for the batter's side.
    // A ball hit under the center drifts the other way (step 1.5); one topped over it is pulled (Session 21: sprayTop), as off a
    // tilted bat, up to sprayCap degrees of lift either way (Session 22: the spray fit, B3.tune.SWING).
    // A squared-up ball goes where the bat points (timing); a mishit squirts more (step 1.5: sprayBase).
    const noise = w.b.bat.sprayNoise * (S.sprayBase + (1 - S.sprayBase) * Math.min(1, Math.abs(u)));
    // R2.3j3a: with a depth table and SWING.depthPull { at: [depths ascending], deg: [...] }, the depth curve sends the ball (degrees
    // toward the opposite field) in place of sprayPerMs x tm.
    const byTime = depth !== null && S.depthPull ? knots(S.depthPull.at, S.depthPull.deg, depth) : S.sprayPerMs * tm;
    const pull = S.pullAt0 - S.pathPull * path + byTime - S.insidePull * inside + S.sprayLA * clamp(lift, 0, S.sprayCap) + S.sprayTop * clamp(lift, -S.sprayCap, 0) +
      S.sprayAng * clamp(la - S.sprayMid, -30, 30) + r.normal(0, noise);
    const sp = w.bats === 'R' ? pull : -pull;
    // pull: degrees toward his pull side (minus: the opposite field); a sliced ball's sidespin costs it some carry and a low pulled
    // one's topspin makes it dive (B3.ball.flight; step 1.5 and Session 23; it was slice, the opposite-field part only).
    out.contact = { ev: Math.round(Math.max(20, ev) * 10) / 10, la: Math.round(clamp(la, -80, 89) * 10) / 10, sp: Math.round(sp * 10) / 10,
      pull: Math.round(-pull * 10) / 10,
      // R2.3j3a: the contact depth (inches), only with the depth table on.
      ...(depth !== null ? { depth: Math.round(depth * 10) / 10 } : {}),
      // R2.3f5 (owner's choice, Dec 14: a mishit slows the batter out of the box): mis, the share of this swing's most exit speed
      // (top) the ball lost to the mishit (off center, along the bat, timing, location, the noise), 0 to 1. B3.ball reads it for the
      // batter's start (BALL.mishitBox); a real ball with no swing maps its exit speed over BALL.mishitTop instead.
      mis: Math.round(clamp(1 - ev / top, 0, 1) * 1000) / 1000,
      // R2.3c3 (the architect's choice, state.md 202): the carry spread, drawn into the contact so B3.ball.flight stays the same
      // for a given contact. spinZ: this ball's backspin draw (BALL.spinSd; Claude's default: no draw, so no random number, when
      // spinSd is 0); airZ: the day's air, the game's one draw (B3.game).
      spinZ: T().BALL.spinSd ? Math.round(r.normal(0, 1) * 1000) / 1000 : 0, airZ: g.airZ || 0 };
    // A ground ball outside the lines is a foul; a ball in the air goes to B3.ball, which may catch it.
    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';
    return out;
  }

  // A CPU hitter's *when* error. He times the fastball unless he reads the pitch, so slower pitches he
  // doesn't read make him early; faster pitches make him late and widen his spread (Velocity against Timing).
  function cpuTiming(g, pitch) {
    const w = who(g), M = T().TIMING;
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
    return Math.round(late - early + (w.b.bat.timingLean || 0) + g.rng.normal(0, sd));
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
    const hx = mirror * (type.hx + u * (ff.hx - type.hx)), vz = type.vz + u * (ff.vz - type.vz);
    // Only movement beyond the type's average fools him (step 1.4): a below-average pitch looks like what it is.
    // A below-average one fools him less (the error shrinks with the move).
    const g1 = pitch.move || 1, gm = Math.max(1, g1), k = C.lookShare * Math.min(1, g1) / 12;
    let x = pitch.x + k * (hx - mirror * type.hx * gm), z = pitch.z + k * (vz - type.vz * gm);
    // A misread draws his eye toward the zone, never away from it (step 1.5 task 4, lookCloser): a pitch he takes for a
    // fastball looks like a strike, so being fooled shows as chasing (MLB 2024: hitters swing at off-speed strikes as
    // often as at fastball strikes, 68.6% and 67.3%, and chase off-speed balls more, 32.3% against 24.8%).
    // Each axis on its own: across the plate and up or down.
    if (C.lookCloser) {
      const Z = B3.data.ZONE, up = (h) => Math.max(Z.bottom - h, h - Z.top);
      if (Math.abs(x) > Math.abs(pitch.x)) x = pitch.x;
      if (up(z) > up(pitch.z)) z = pitch.z;
    }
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
    const mean = B3.data.zoneEdge(x, z) + lay - w.b.bat.judgeLean - rush - side;
    return { x: x, z: z, edge: mean + g.rng.normal(0, sd), mean: mean, sd: sd }; // R2.3k2: mean and sd for the tunnel's chase
  }

  B3.pitch = {
    look: look,
    throw: throwPitch,
    earlyPath: earlyPath, plannedPath: plannedPath, matchOf: matchOf, craftOf: craftOf,
    call: call,
    resolve: resolve,
    quality: quality,
    cpuTiming: cpuTiming,
    expect: expect,
    breakOf: breakOf,
    scatter: scatter,
    approach: approach,
    fade: fade,
    flightMs: flightMs,
    who: who
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
