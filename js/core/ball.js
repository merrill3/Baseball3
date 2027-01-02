// Balls in play, steals and tag-ups: the ball's flight, fielders, throws and runners. Logic file: no DOM.
//
//   B3.ball.inPlay(g, contact, steal)  a play for B3.game (shape in game.js "Balls in play") plus
//                                      script, or { foul: true, script } for a foul nobody caught.
//                                      contact is { ev, la, sp, pull, L, aa, mis, the four draws } from B3.pitch; steal lists the runners
//                                      who were going on the pitch ([{ from, runner }] or null).
//   B3.ball.steal(g, from, pitch)      true if the runner stealing from base `from` (1 or 2) is safe
//   B3.ball.stealOdds(g, from, err)    his chance before the pitch (err: his misjudgment, s), for the CPU (step 1.4)
//   B3.ball.tagup(g, play, from)       true if the runner tagging from `from` is safe; adds to the script
//   B3.ball.tagupOdds(g, play, from, err)  his chance (err: his judgment's error, s), for the CPU (step 1.4)
//   B3.ball.flight(contact, park)      the ball's path: { pts: [[t, x, y, z]], land, hr, wall, stop } (park optional)
//                                      (its bend comes from aa, the bat's climb, and pull; L: a left-handed batter; spinZ, cutZ, dragZ and
//                                      airZ are the ball's draws of backspin, sidespin, drag and the day's air: 0 when absent)
//
// Every rating hook it uses is an input from B3.ratings.inputs (B3.tune.inputs): fielders' Range (react, route), Hands
// (hands, release), Arm (arm) and catchers' arm and release on steals; runners' Speed (speed) and
// Baserunning (read, jump, judge). Times are seconds from contact; positions are
// feet on the field (B3.data.FIELD: home at 0, 0; y toward center; x toward first base).
//
// The play script (for the field view in M4): timed positions for the ball, every fielder and every
// runner, plus events, all from the same times that decide the play:
//   { t, ball: [[t, x, y, z]], fielders: { pos: [[t, x, y]] }, runners: [{ id, from, end, path: [[t, x, y]] }],
//     events: [{ t, e, pos?, id?, base?, dive? }] }
// Between two points everything moves in a straight line, and a track holds its last point until the
// script's end t. Runners' `from` is 0 for the batter, `end` is the base they end on (4 scored) or 0 (out);
// on an uncaught foul, `end` is null. Events: contact, catch, field (dive: true on a diving catch or
// stop), throw (pos, base), out (id, base), safe, score, error, wall, land, hr, foul. What
// tools/tests/script.test.js checks on every play: times only go forward; nobody runs faster than his
// top speed and the ball never beats its exit speed or the thrower's arm; every runner ends where the
// play says (after a tag-up too); at each out the ball and a fielder are on that base and the runner is
// on the base path short of it; at each catch or stop the fielder is within his glove's reach of the
// ball (plus BALL.diveReach on a dive).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const MPH = 5280 / 3600, G = 32.174, D2R = Math.PI / 180;

  function T() { return B3.tune; }
  function dist(a, b) { const x = a[0] - b[0], y = a[1] - b[1]; return Math.sqrt(x * x + y * y); }
  function len(x, y) { return Math.sqrt(x * x + y * y); }
  function lerp(a, b, u) { return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; }
  function base(n) { return B3.data.FIELD.bases[n % 4]; } // 1 first, 2 second, 3 third, 0 or 4 home
  function r2(x) { return Math.round(x * 100) / 100; }
  function r1(x) { return Math.round(x * 10) / 10; }
  function logistic(x) { return 1 / (1 + Math.exp(-x)); }
  function isNum(x) { return typeof x === 'number'; }

  // Seconds to cover d feet, reaching top speed v at the accel rate, starting at speed v0.
  function runTime(d, v, v0) {
    if (d <= 0) return 0;
    const a = T().BALL.accel;
    v0 = Math.min(v0 || 0, v);
    const dAcc = (v * v - v0 * v0) / (2 * a);
    if (d <= dAcc) return (Math.sqrt(v0 * v0 + 2 * a * d) - v0) / a;
    return (v - v0) / a + (d - dAcc) / v;
  }

  // Feet covered in t seconds, starting at speed v0 (the inverse of runTime).
  function runDist(t, v, v0) {
    if (t <= 0) return 0;
    const a = T().BALL.accel;
    v0 = Math.min(v0 || 0, v);
    const tA = (v - v0) / a;
    return t <= tA ? v0 * t + a * t * t / 2 : (v * v - v0 * v0) / (2 * a) + v * (t - tA);
  }

  // Seconds for a throw of d feet at arm mph. Long throws arc, bounce or go through a cutoff man, so
  // their average speed falls smoothly from throwShort (up to 100 ft) to throwLong (300 ft and more).
  function throwTime(d, arm) {
    const B = T().BALL;
    const u = Math.min(1, Math.max(0, (d - 100) / (B.throwFar - 100)));
    return 0.05 + d / (arm * MPH * (B.throwShort + (B.throwLong - B.throwShort) * u));
  }

  // ---- The ball's flight ----

  // Integrates the batted ball in the air (drag, and the lift and the sideways turn of its spin) and through its bounces; once it
  // rolls, it slows at a steady rate (worked out exactly). It is kept every BALL.sample seconds as [t, x, y, z, r] (r: feet from home
  // plate; raw numbers, which the script rounds).
  // The spin comes from how the bat met the ball (R2.4's joint build, state.md 507 and 512; BALL.bend): the farther the launch is over
  // the bat's own path the more backspin, the farther the ball goes toward either side the more sidespin. So a ball hooks toward the
  // line on the pull side and slices toward the other one. What the contact carries for it:
  //   la, pull   launch and degrees toward the batter's pull side;   L  a left-handed batter (B3.ball.inPlay sets it)
  //   aa         the launch the bat's path alone gave (without one, an average swing's for that launch)
  //   spinZ, cutZ, dragZ, airZ   this ball's draws of backspin, sidespin and drag, and the day's air (none: 0)
  // Fair and foul are the rule book's: past the bases by where the ball comes down, short of them by where it passes the base or stops.
  // fair: how it ends if nobody touches it. short: it came down short of the bases, so it is decided at `decided`.
  // park (M2 step 2.1b, Session 31): the home team's park ({ fence, wall, elevation }, B3.teams), or none for the standard
  // park, which is the league's average (its air is the league's mean elevation's).
  function inFair(x, y) { return Math.abs(x) <= y + 0.17; } // a ball any part of which is over the line is fair (its radius .12 ft, off to the side)
  function pastBase(x, y) { return (y + Math.abs(x)) / Math.SQRT2 >= 90; }
  function dirOf(x, y) { return Math.atan2(x, y) / D2R; } // degrees from center, plus toward right field
  function fenceOf(path, p) { return B3.data.fenceAt(dirOf(p[1], p[2]), path.park); }
  const BALL_R = 0.121; // feet: a ball's radius
  // One hop with the spin kept (BALL.ground): [speed forward, speed up, rim speed] after it. vh: the speed into the ground; rim: the topspin's
  // speed at the ball's rim. If friction can stop the slip the ball grips, and a solid ball's grip takes 2/7 of the slip; else it slides.
  // far: feet from home. BALL.ground's words by, circle and rim (563; each left out: off) are told in tune.js.
  function bounceOf(B, x, y) {
    const U = B.way && B.way.up; if (!U) return B.bounceUp;
    const m = Math.hypot(x, y - 60.5), a = (x + y) / Math.SQRT2, b = (y - x) / Math.SQRT2;
    if (B.way.home !== undefined && Math.hypot(x, y) < 13) return B.way.home;
    return Math.hypot(x, y) < 13 || m < 9 || (m < 95 && !(a > 3 && a < 87 && b > 3 && b < 87)) ? U[0] : U[1];
  }
  function hop(B, vr, vh, rim, far, e) {
    if (e === undefined) e = B.bounceUp;
    const Q = B.ground, up = 1 + (B.way && B.way.up && B.way.up[2] ? B.bounceUp : e), slip = vr - rim, PU = slip < 0 ? B.push : null;
    let d = Math.sign(slip) * Math.min(2 / 7 * Math.abs(slip), B.bounceFric * up * vh);
    if (PU) {
      if (PU.rim !== undefined) d = Math.max(d, Math.min(0, 2 / 7 * (vr - PU.rim)));
      if (PU.grip !== undefined) d = Math.max(d, -PU.grip * up * vh);
      if (PU.fwd !== undefined) d = Math.max(d, -PU.fwd * Math.abs(vr));
      if (PU.share !== undefined) d *= PU.share;
    }
    let loss = Q.loss;
    if (Q.by) loss *= (vr / Q.by) * (vr / Q.by);
    if (Q.circle && far < Q.circle[0]) loss += Q.circle[1];
    const on = vr - d - Math.sign(vr) * Math.min(loss * up * vh, Math.abs(vr) / 2), spun = rim + 2.5 * d;
    return [on, vh * e, Q.rim && on >= 0 && spun > on ? on : spun];
  }
  function flight(c, park) {
    const B = T().BALL, V = B.bend, dt = B.dt, every = B.sample;
    const v = c.ev * MPH, la = c.la * D2R;
    let psi = c.sp * D2R, sn = Math.sin(psi), cs = Math.cos(psi), x = 0, y = 0; // its heading and its place
    // thinner air: less drag and less lift, both in step with the air's density; times the day's air (R2.3c3: the game's draw,
    // carried in the contact as airZ, density x (1 + BALL.airSd z); none, z = 0, when the contact has no draw)
    const air = (park ? airOf(park) : 1) * (1 + B.airSd * (c.airZ || 0));
    // Back: degrees of launch the spin counts as backspin (below 0: topspin). cut: the same to the side. Lift, turn and drag grow with
    // them and level off (V.W), as spin does.
    const side = c.pull !== undefined ? c.pull : 0;
    const back = c.la - V.u0 - V.a * ((c.aa === undefined ? 4 + 0.3 * c.la : c.aa) - 9) + V.sd * (c.spinZ || 0);
    const cut = V.k * (side - V.at + V.sd * (c.cutZ || 0)), S = Math.sqrt(back * back + cut * cut), g = Math.sqrt(S * S + V.W * V.W);
    // The lift levels off again the farther under the ball it was hit (V.sat), so high balls come down in time; sidespin drags more
    // than backspin (V.m). state.md 515.
    const level = back > 0 ? 1 / Math.sqrt(1 + V.sat * V.sat * back * back / 900) : 1, rough = Math.sqrt(back * back + V.m * V.m * cut * cut);
    // B.share: the ball's own draw of drag moves its lift as well: a ball the air holds back more, it also holds up more (0: off).
    const low = B.low, held = B.share ? 1 + B.share * B.dragSd * (c.dragZ || 0) : 1, lift = c.la > 0 || (low && low.spin) ? B.lift * air * level * back / g * held : 0, turn = (c.L ? 1 : -1) * B.lift * air * cut / g;
    const drag = B.drag * air * B.live * ((1 + V.drag * rough / g) * (1 + B.dragSd * (c.dragZ || 0)));
    let vr = v * Math.cos(la), vh = v * Math.sin(la), h = low && low.height ? low.height + (B.startHeight - low.height) * Math.min(1, Math.max(0, (c.la - low.over[0]) / (low.over[1] - low.over[0]))) : B.startHeight, t = 0;
    let fair = null, short = false, decided = null, land = null, hr = null, wall = null, stop = null, dead = false;
    const Q = B.ground; // BALL.ground: the ball's topspin off the bat, as its rim's speed in ft/s
    let rim = Q ? Math.max(Q.spinEnds[0], Math.min(Q.spinEnds[1], Q.spin[0] + Q.spin[1] * (B.way && B.way.spinTo ? Math.max(B.way.spinTo[0], c.la) : c.la) + Q.spin[2] * (c.aa === undefined ? 4 + 0.3 * c.la : c.aa) + Q.spin[3] * c.ev, B.way && B.way.spinTo && c.la < B.way.spinTo[0] ? B.way.spinTo[1] : 1e9)) * Math.PI / 30 * BALL_R : 0;
    const pts = [[0, 0, 0, h, 0]];
    let next = every;
    const keep = () => pts.push([t, x, y, h, len(x, y)]);
    // A ball that came down short of the bases is fair or foul as it passes one.
    const rule = () => { if (pastBase(x, y)) { fair = inFair(x, y); decided = t; if (!fair) dead = true; } };
    const sideWall = () => land && fair && !inFair(x, y) && (Math.abs(x) - y) / Math.SQRT2 > B.foulRoom; // the stands beside the line
    const near = B3.data.fenceNearest(park), near2 = near * near, limit = B.maxTime, dragRef = B.dragRef; // nearer than `near` no fence is looked up
    let pushR = null, pushH = 0; // the last step's push, none at contact and after a bounce
    // In the air and bouncing.
    while (t < limit) {
      // Drag and spin both count for more as the ball slows: (dragRef / speed)^(1/8), three square roots (515). After the first bounce the
      // spin's lift and turn are gone and the drag is plain.
      const s = Math.sqrt(vr * vr + vh * vh), slow = land ? 1 : Math.sqrt(Math.sqrt(Math.sqrt(dragRef / (s > 20 ? s : 20)))), up = land ? 0 : lift * slow, pull = drag * slow;
      // Each step leans on the last one's push and moves the ball at its middle speed (Adams-Bashforth): plain steps lost 2.5 ft and
      // .03 s on a fly (515).
      const ar = -pull * s * vr - up * s * vh, ah = -pull * s * vh + up * s * vr - G, vr0 = vr, vh0 = vh;
      if (pushR === null) { pushR = ar; pushH = ah; }
      vr += (1.5 * ar - 0.5 * pushR) * dt; vh += (1.5 * ah - 0.5 * pushH) * dt; pushR = ar; pushH = ah;
      const mr = (vr0 + vr) / 2, mh = (vh0 + vh) / 2;
      if (!wall && !land) { // the heading turns by d (its sine and cosine by hand: d is small)
        const d = turn * slow * s * dt, e = 1 - d * d / 2, q = sn * e + cs * d;
        psi += d; cs = cs * e - sn * d; sn = q;
      }
      x += mr * sn * dt; y += mr * cs * dt; h += mh * dt; t += dt;
      if (!hr && !wall && y > 0 && x * x + y * y > near2 && (fair || (fair === null && inFair(x, y)))) {
        const r = len(x, y), dg = dirOf(x, y), fence = B3.data.fenceAt(dg, park);
        if (r >= fence) {
          if (h > B3.data.wallAt(dg, park) && !land) { hr = { t: t, h: h, x: x, y: y }; fair = true; decided = t; }
          else {
            if (fair === null) { fair = true; decided = t; }
            wall = { t: t, h: h }; x *= fence / r; y *= fence / r; vr = -Math.abs(vr) * B.wallBack; vh = Math.min(vh, 0);
          }
        }
      }
      if (land && !wall && sideWall()) { wall = { t: t, h: h }; vr = -Math.abs(vr) * B.wallBack; vh = Math.min(vh, 0); }
      if (h <= 0) {
        h = 0; pushR = null;
        const first = !land, r = len(x, y);
        if (first) {
          land = { t: t, r: r, x: x, y: y };
          if (y < 0) { fair = false; dead = true; } // behind the plate (a pop-up straight up drifts back on its backspin)
          else if (fair === null) { if (pastBase(x, y)) { fair = inFair(x, y); decided = t; } else short = true; }
        }
        if (hr || fair === false) { keep(); dead = true; break; } // out of play
        // A bounce's friction takes forward speed in step with the downward speed, at most down to the rolling limit
        // (bounceOn; Session 21: every bounce took that share, so a skimming grounder slowed as much as a steep chop). An air ball's
        // first bounce on the outfield grass has a floor and a friction of its own (BALL.grassOn, grassFric; launched at 10+ degrees,
        // BALL.grassFrom ft or more out): a flat liner keeps more of its speed than a steep one (521).
        // With BALL.ground.first on, that bounce goes by the ground's rule like every other (559, 560).
        const grass = first && c.la >= 10 && r >= B.grassFrom && !(Q && Q.first), floor = grass ? B.grassOn : B.bounceOn;
        const kept = Math.max(floor, 1 - (grass ? B.grassFric : B.bounceFric) * (1 + B.bounceUp) * Math.abs(vh) / Math.max(1, Math.abs(vr)));
        if (Q && !grass) { const o = hop(B, vr, Math.abs(vh), wall ? 0 : rim, r, bounceOf(B, x, y)); vr = o[0]; vh = o[1]; rim = o[2]; }
        else { if (Q) rim += 2.5 * vr * (1 - kept); vh = -vh * B.bounceUp; vr *= kept; } // on the grass its own rule takes the speed, and that friction turns the ball
        if (vh < B.rolling) break; // it rolls from here
      }
      if (land && fair === null) { rule(); if (dead) { keep(); break; } }
      if (t >= next - 1e-9) { keep(); next += every; }
    }
    if (!dead && !hr) {
      // Rolling until it stops (or reaches the wall and dies there): in the infield its speed falls at rollDecel; past it the grass takes
      // turf and the air its drag, so a fast ball slows sooner than a slow one (521).
      const a = B.rollDecel, v0 = Math.abs(vr), sg = vr < 0 ? -1 : 1, x0 = x, y0 = y, t0 = t, tStop = v0 / a, sx = sg * Math.sin(psi), sy = sg * Math.cos(psi);
      let run = (u) => v0 * u - a * u * u / 2, tEnd = tStop;
      const out = Math.max(0, B.infield - len(x0, y0)), go = v0 * v0 - 2 * a * out; // out: feet of infield left to cross
      if (v0 > 0 && go > 0 && sg > 0) {
        const v1 = Math.sqrt(go), u1 = (v0 - v1) / a, w = Math.sqrt(B.turf * drag), q0 = Math.atan(v1 * Math.sqrt(drag / B.turf)), c0 = Math.cos(q0);
        tEnd = u1 + q0 / w; run = (u) => (u <= u1 ? v0 * u - a * u * u / 2 : out + Math.log(Math.cos(q0 - w * (u - u1)) / c0) / drag);
      }
      if (Q && v0 > 0) { // BALL.ground: one roll everywhere, and the air
        const w = Math.sqrt(Q.roll * drag), q0 = Math.atan(v0 * Math.sqrt(drag / Q.roll)), c0 = Math.cos(q0);
        tEnd = q0 / w; run = (u) => Math.log(Math.cos(q0 - w * u) / c0) / drag;
      }
      const put = (u) => { const d = run(u); x = x0 + d * sx; y = y0 + d * sy; t = t0 + u; };
      const hits = () => (y > 0 && len(x, y) > near && len(x, y) > B3.data.fenceAt(dirOf(x, y), park) + 1e-6) || sideWall();
      let u = 0, done = false;
      h = 0;
      while (!done) {
        const lastU = u;
        u = Math.min(tEnd, next - t0); done = u >= tEnd - 1e-9; put(u);
        if (!wall && hits()) { // where along this stretch it reached the wall
          let lo = lastU, hi = u;
          for (let k = 0; k < 12; k++) { const m = (lo + hi) / 2; put(m); if (hits()) hi = m; else lo = m; }
          put(lo); wall = { t: t, h: 0 }; done = true;
        }
        if (land && fair === null) rule();
        if (dead) done = true;
        if (!done) { keep(); next += every; }
      }
      if (fair === null) { fair = inFair(x, y); decided = t; }
      if (!dead) stop = { t: t, r: len(x, y) };
      keep();
    }
    return { park: park, pts: pts, land: land, hr: hr, wall: wall, stop: stop, fair: !!fair, short: short, decided: decided, every: every, v: v, near: near };
  }

  // A park's air density against the standard park's (BALL.air: the density falls about 3.6% a 1,000 ft; k scales it to the
  // owner's size for the thin-air parks, ref is the league's mean elevation, so the standard park is the average).
  function airOf(park) {
    const A = T().BALL.air;
    return Math.exp(-A.k * ((park.elevation || 0) - A.ref) / A.height);
  }

  // ---- The players on this play ----

  // The fielders, where they stand for this batter (shaded toward his pull side), and their inputs.
  function defense(g, bats) {
    const f = g.teams[1 - g.half], B = T().BALL, POS = T().POS;
    const pull = bats === 'L' ? 1 : -1; // right-handed batters pull to left field (minus spray)
    // Where MLB's fielders stand by the batter's side and who is on (BALL.spots: nobody, a runner on first only, any other).
    const spots = B.spots[!g.bases[1] && !g.bases[2] ? (g.bases[0] ? 'first' : 'empty') : 'other'][bats === 'L' ? 'L' : 'R'];
    const path = B3.pitch.who(g).b.bat.swingPath || 0;
    const out = {};
    for (const pos of B3.data.FIELDERS) {
      const id = pos === 'P' ? f.pitcher : f.byPos[pos];
      const inp = f.inp[id];
      let at = B3.data.FIELD.pos[pos];
      if (spots[pos]) {
        // They also lean the way this hitter's own swing pulls the ball (BALL.own), a share of its degrees.
        const o = OUTF[pos], own = o ? B.own.of * (B.own.air * path) : B.own.inf * (B.own.gb * path), a = spots[pos][1] + own * pull;
        let r = spots[pos][0];
        // In a park, outfielders play a share of the fence's difference from the standard park's deeper or shallower
        // (Session 31, Claude's default: BALL.parkDepth, capped at parkDepthMax feet).
        if (g.park && o) {
          const dd = B.parkDepth * (B3.data.fenceAt(a, g.park) - B3.data.fenceAt(a));
          r += Math.max(-B.parkDepthMax, Math.min(B.parkDepthMax, dd));
        }
        at = B3.data.polar(r, a);
      }
      const P = POS[pos];
      out[pos] = {
        pos: pos, id: id, at: at,
        react: (isNum(inp.fld.react) ? inp.fld.react : P[0]) * (isNum(inp.fld.first) ? inp.fld.first : 1),
        // Speed in the field (Session 20): a share (BALL.fieldSpeed) of his sprint speed's edge over the placeholder Speed
        speed: (T().RUN.speed + T().BALL.fieldSpeed * (inp.run.speed - T().RUN.speed)) * inp.fld.route,
        arm: (isNum(inp.fld.arm) ? inp.fld.arm : P[1]) + (isNum(inp.fld.armPlus) ? inp.fld.armPlus : 0),
        // The arm runners judge him by: they see only part of how far his arm is from his position's (step 1.4).
        armSeen: (isNum(inp.fld.arm) ? inp.fld.arm : P[1]) + (1 - T().BALL.armBlind) * (isNum(inp.fld.armPlus) ? inp.fld.armPlus : 0),
        xfer: Math.max(0.2, P[2] - inp.fld.release),
        release: inp.fld.release,
        hands: inp.fld.hands
      };
      // Outfielders run at their own top speed, MLB's (BALL.legs, state.md 515), better or worse by the same share as above.
      if (OUTF[pos]) { out[pos].legs = B.legs; out[pos].park = g.park; out[pos].speed = B.legs.top * out[pos].speed / (T().RUN.speed * T().FLD.route); }
    }
    return out;
  }

  // Seconds for a fielder to get the ball at a point: he runs until it is within his glove's reach.
  function legT(fd, d) { // seconds to cover d feet by an exponential start (Newton)
    if (d <= 0) return 0;
    const k = fd.tau, v = fd.speed; let t = d / v + k * (1 - Math.exp(-d / (v * k))) * 0.8;
    for (let i = 0; i < 6; i++) t -= (v * (t - k * (1 - Math.exp(-t / k))) - d) / Math.max(1e-3, v * (1 - Math.exp(-t / k)));
    return t;
  }
  function backOf(fd, pt) { const K = fd.back; if (!K) return 0; const a = (fd.at[0] * pt[1] - fd.at[1] * pt[0]) / Math.max(1, Math.hypot(pt[0], pt[1])); return Math.max(0, Math.min(1, a / K.ft)); }
  function reachT(fd, pt) { return fd.back ? reachT0(fd, pt) + fd.back.s * backOf(fd, pt) : reachT0(fd, pt); }
  function reachT0(fd, pt) { if (fd.tau) return fd.react + legT(fd, (dist(fd.at, pt) - T().BALL.glove) * sideways(fd, pt)); return fd.react + wayT(fd, pt) + runTime((dist(fd.at, pt) - T().BALL.glove) * sideways(fd, pt), fd.speed, 0); }

  // How many feet a foot toward pt counts as: 1 straight in or back, fd.side straight across (BALL.after; 1 without it).
  function sideways(fd, pt) {
    if (!fd.side) return 1;
    const x = pt[0] - fd.at[0], y = pt[1] - fd.at[1], a = x * fd.at[1] - y * fd.at[0], q = (x * x + y * y) * (fd.at[0] * fd.at[0] + fd.at[1] * fd.at[1]);
    const s = a > 0 && fd.sideF ? fd.sideF : fd.side; return q > 0 ? Math.sqrt(1 + (s * s - 1) * a * a / q) : 1;
  }

  // Seconds more an outfielder needs (BALL.legs, state.md 515): for a way straight back or straight in, less the more it goes sideways, and
  // for slowing down near the fence.
  function wayT(fd, pt) {
    const W = fd.legs;
    if (!W) return 0;
    const r = len(pt[0], pt[1]), room = r > B3.data.fenceNearest(fd.park) - W.near ? B3.data.fenceAt(dirOf(pt[0], pt[1]), fd.park) - r : W.near;
    const wall = room < W.near ? W.wall * Math.min(1, 1 - room / W.near) : 0;
    const x = pt[0] - fd.at[0], y = pt[1] - fd.at[1], d = Math.sqrt(x * x + y * y);
    if (d < 1) return wall;
    const c = (x * fd.at[0] + y * fd.at[1]) / (d * len(fd.at[0], fd.at[1])), far = Math.min(1, d / 20); // c: 1 straight back, -1 straight in
    return wall + far * (c > 0 ? W.back * Math.pow(c, W.backPow) : W.in * Math.pow(-c, W.inPow));
  }

  // Where he stands when he gets it: on his line to the ball, a glove's reach short of it.
  function reachPt(fd, pt) {
    const d = dist(fd.at, pt), g = T().BALL.glove;
    return d <= g ? fd.at : lerp(fd.at, pt, (d - g) / d);
  }

  // How many of a path's points can be passed over before this fielder could have the ball, even diving and already at top speed: his
  // shortfall in seconds closes at most (1 + the ball's most speed / his) a second.
  function skip(fd, p, path, late) {
    const B = T().BALL, x = p[1] - fd.at[0], y = p[2] - fd.at[1], s = (Math.sqrt(x * x + y * y) - B.glove - B.diveReach) / fd.speed - Math.max(0, p[0] - fd.react - late);
    return s > 0 ? Math.floor(s / (path.every * (1 + path.v / fd.speed)) - 0.5) : 0; // the half: the points aren't quite evenly spaced (BALL.dt)
  }
  // Feet a fielder is still short of a glove's reach from pt at time t (0 if he is there): a dive
  // covers up to BALL.diveReach more.
  function diveGap(fd, pt, t) {
    const u = t - fd.react - wayT(fd, pt) - (fd.back ? fd.back.s * backOf(fd, pt) : 0), run = fd.tau ? (u <= 0 ? 0 : fd.speed * (u - fd.tau * (1 - Math.exp(-u / fd.tau)))) : runDist(u, fd.speed, 0);
    return Math.max(0, dist(fd.at, pt) - T().BALL.glove - run / sideways(fd, pt));
  }

  // The script: the fielder runs to the ball at pt and has it at time t. On a dive he hasn't got there
  // by t: he is as far as he could run, and the dive reaches the rest.
  function fieldAt(S, fd, pt, t) {
    const d = dist(fd.at, pt);
    const run = Math.min(Math.max(0, d - T().BALL.glove), runDist(t - fd.react - wayT(fd, pt), fd.speed, 0));
    const q = d > 0 ? lerp(fd.at, pt, run / d) : fd.at;
    S.fielder(fd.pos, Math.min(t, reachT(fd, pt)), q);
    S.fielder(fd.pos, t, q);
    return q;
  }

  // The script: a fielder covering base b is on the bag at time t.
  function coverAt(S, cv, b, t) {
    S.fielder(cv.fd.pos, cv.t, base(b));
    if (t !== undefined) S.fielder(cv.fd.pos, t, base(b));
  }

  // The batter and the runners at contact. Runners who were stealing are already on their way.
  function offense(g, steal, pitch, contact) {
    const B = T().BALL, bt = g.teams[g.half];
    const id = bt.lineup[bt.spot];
    const w = B3.pitch.who(g);
    const out = [];
    for (let i = 0; i < 3; i++) {
      const rn = g.bases[i];
      if (!rn) { out.push(null); continue; }
      const inp = bt.inp[rn.id].run;
      const going = !!(steal && steal.some((s) => s.from === i && s.runner === rn));
      const lead = B.lead[i] + (inp.lead || 0); // Baserunning: a bigger lead (step 1.4)
      // Not stealing: his secondary lead, still moving toward the next base as the ball is hit (Session 6).
      let s0 = lead + B.shuffle[i], v0 = B.shuffleV;
      // Milestone R, step 7b2r2 (BALL.contactLead, state.md 550; null: off): MLB's lead at release off first and second, plus his walk
      // until the bat meets the ball. A stealing runner's start and the steal itself (stealMargin) never read it.
      const CL = B.contactLead;
      if (CL && CL.at[i] !== undefined) s0 = CL.at[i] + CL.per[i] * (inp.lead || 0) + CL.walk[i];
      if (going) {
        // He broke with the pitcher's first move: by contact he is well down the line at full speed.
        const ST = T().STEAL, k = Math.min(i, 1), st = stealStart(inp), tRun = ST.delivery + stealHold(g) + (pitch ? pitch.ms / 1000 : 0.4) - stealBegin(k + 1, st) + (handed(g, i + 1) ? handedEarly(g, i + 1) : stealKnown(g)) - stealQuick((ST.lead ? ST.lead[k] : B.lead[i]) + (ST.run ? 0 : ST.secondLead[k]) + st.lead - stealShort(g, i + 1), inp.speed);
        s0 = Math.min(80, (ST.lead ? ST.lead[k] : B.lead[i]) + st.lead - stealShort(g, i + 1) + (ST.run ? 0 : ST.secondLead[k]) + (ST.clock ? clockDist(tRun, inp.speed, 0, B.clock.tau) : runDist(tRun, inp.speed)));
        v0 = ST.clock ? inp.speed * (1 - Math.exp(-Math.max(0, tRun) / B.clock.tau)) : inp.speed;
      }
      out.push({ from: i + 1, id: rn.id, run: inp, going: going, s0: s0, v0: v0 });
    }
    const inp = bt.inp[id].run;
    const late = mishitLate(contact);
    const batter = { from: 0, id: id, run: inp, going: false, s0: 0, v0: 0, box: boxTime(inp.speed, w.bats) + late, late: late, bats: w.bats };
    return { runners: out, batter: batter };
  }

  // Milestone R, step 7b2r2 (BALL.fullGo, state.md 550; off: false): with two out and a full count every forced runner goes with the pitch.
  // It costs nothing (a strikeout ends the inning, a walk moves them up), so it isn't a steal: only a ball in play sees it.
  function goers(g) {
    if (!T().BALL.fullGo || g.outs !== 2 || g.balls !== 3 || g.strikes !== 2) return g.steal;
    const out = (g.steal || []).slice(), f = forcedOn(g);
    for (let i = 0; i < 3; i++) if (g.bases[i] && f[i] && !out.some((s) => s.from === i)) out.push({ from: i, runner: g.bases[i] });
    return out.length ? out : g.steal;
  }

  // R2.3f5 (owner's choice, Dec 14): a mishit slows the batter out of the box. Seconds added to his start: BALL.mishitBox x (the
  // ball's mishit loss - BALL.mishitMid), so a jammed or topped swing leaves late and a squared-up one a little early, while a
  // ground ball of the average loss (MLB 2024-2026's, mapped) keeps BALL.batterBox (Savant's home to first). The loss is the
  // contact's own (contact.mis, B3.pitch); a ball with none (a real ball replayed) maps its exit speed: 1 - ev / BALL.mishitTop.
  function mishitOf(contact) {
    if (!contact) return null;
    if (contact.mis !== undefined) return contact.mis;
    return Math.min(1, Math.max(0, 1 - contact.ev / T().BALL.mishitTop));
  }
  function mishitLate(contact) {
    const B = T().BALL, m = mishitOf(contact);
    return m === null || !B.mishitBox ? 0 : B.mishitBox * (m - B.mishitMid);
  }

  // Seconds from contact until the batter leaves the box: a right-handed batter at the placeholder Speed takes
  // BALL.batterBox, a faster one less (BALL.boxPer a ft/s), and a left-handed one BALL.lefty less (Session 20).
  function boxTime(speed, bats) {
    const B = T().BALL;
    return B.batterBox - B.boxPer * (speed - T().RUN.speed) - (bats === 'L' ? B.lefty : 0);
  }

  // The runner's clock (BALL.clock; milestone R, step 7b2r5a, state.md 575; off: null). MLB's runners take longer to get up to speed than
  // The chance the man on second goes for third on a grounder he isn't forced on (BALL.second); late: the seconds the ball would beat him there by.
  function goThird(rn, pos, dir, late) {
    const N = T().BALL.second, inp = rn.run, own = pos === 'P' || pos === 'C';
    const x = (own ? knots(N.KP, N.P, dir) : knots(N.KI, N.I, dir)) + N.v * (inp.speed - 27.5) +
      N.br * Math.log(inp.judge / T().RUN.judge) / Math.log(T().RATE.run.judge[2]) + N.own * inp.daring +
      (N.clock && pos === 'SS' ? N.clock * late + knots(N.KI, N.turn, dir) : 0);
    return 1 / (1 + Math.exp(-x));
  }
  function knots(K, V, x) { // a line between knots, level past the ends
    if (x <= K[0]) return V[0];
    for (let i = 1; i < K.length; i++) if (x <= K[i]) return V[i - 1] + (V[i] - V[i - 1]) * (x - K[i - 1]) / (K[i] - K[i - 1]);
    return V[V.length - 1];
  }

  // runTime's steady push (state.md 561, 90-ft splits): speed grows along a curve of tau seconds from v0 toward v.
  // clockDist: feet covered in t seconds. clockRun: seconds for d feet, its inverse (no closed form: Newton's steps).
  function clockDist(t, v, v0, tau) { v0 = Math.min(v0 || 0, v); return t <= 0 ? 0 : v * t - tau * (v - v0) * (1 - Math.exp(-t / tau)); }
  function clockRun(d, v, v0, tau) {
    if (d <= 0) return 0;
    v0 = Math.min(v0 || 0, v);
    let t = d / v + tau * 0.8;
    for (let i = 0; i < 12; i++) t -= (clockDist(t, v, v0, tau) - d) / Math.max(1e-6, v - (v - v0) * Math.exp(-t / tau));
    return t;
  }
  // The seconds to spare a runner asks before he tries for base b: his error (sd seconds, with the play's own .12) times how sure he must be,
  // as a normal's z by outs. Third and home are BALL.breakEven's chances (73 73 90, 93 75 42 of 100); second's 72 is from the run table (561).
  const SURE = { 2: [0.583, 0.583, 0.583], 3: [0.613, 0.613, 1.282], 4: [1.476, 0.674, -0.202] };
  function clockAsk(b, outs, sd) { return Math.hypot(sd, 0.12) * SURE[b][Math.min(2, outs)]; }
  // His own error, seconds: sd for average Baserunning, more or less with his.
  function clockErr(run, sd) { return run.judge / T().RUN.judge * sd; }
  // An outfielder's turn before his throw, seconds: at his start, p where he has the ball, b the base he throws to, W the clock's `turn`.
  function clockTurn(at, p, b, W) { return W.least + (W.most - W.least) * turnShare(at, p, b, W); }

  // Seconds for a runner who starts at time t0 (at s feet past his base, moving at v0) to reach base b.
  function arrive(rn, b, t0, s, v0) {
    const B = T().BALL;
    const d = (b - rn.from) * 90 - s;
    const K = B.clock, H = K && K.hits;
    // The batter's way to first stays as long as it was (boxTime was fitted on it), so his tau - speed / (2 accel) comes off.
    if (H) return t0 + clockRun(d, rn.run.speed, v0, K.tau) - (rn.from ? 0 : K.tau - rn.run.speed / (2 * B.accel)) + Math.max(0, b - rn.from - 1) * H.round;
    return t0 + runTime(d, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn;
  }

  // A point s feet past base n toward the next one.
  function pathPt(n, s) {
    const k = Math.floor(s / 90), u = (s - 90 * k) / 90;
    return lerp(base(n + k), base(n + k + 1), u);
  }

  // ---- The play script ----

  function Script(fielders) {
    this.ball = [[0, 0, 0, T().BALL.startHeight]];
    this.fielders = {};
    for (const pos in fielders) this.fielders[pos] = [[0, r1(fielders[pos].at[0]), r1(fielders[pos].at[1])]];
    this.runners = [];
    this.events = [{ t: 0, e: 'contact' }];
    this.t = 0;
    this.dir = null; // degrees from center where the ball was fielded or left the park (play.sp)
  }
  Script.prototype = {
    // Adds a point to a track, keeping time in order.
    put: function (track, t, p) {
      const last = track[track.length - 1];
      t = r2(Math.max(t, last[0]));
      const q = [t, r1(p[0]), r1(p[1])];
      if (p.length > 2) q.push(r1(p[2]));
      if (last[0] === t && last[1] === q[1] && last[2] === q[2]) return;
      track.push(q);
      if (t > this.t) this.t = t;
    },
    fielder: function (pos, t, p) { this.put(this.fielders[pos], t, p); },
    ballAt: function (t, p, z) { this.put(this.ball, t, [p[0], p[1], z || 0]); },
    flight: function (path, until) {
      // About ten points a second are enough to draw, and always the last one, where a fielder has it.
      let next = 0, last = null;
      for (const p of path.pts) {
        if (p[0] > until + 1e-9) break;
        last = p;
        if (p[0] < next - 1e-9) continue;
        next += 0.1; this.put(this.ball, p[0], [p[1], p[2], p[3]]);
      }
      if (last) this.put(this.ball, last[0], [last[1], last[2], last[3]]);
      // One that stopped before anyone got there waits where it lies.
      if (last && until < Infinity && until > last[0]) this.put(this.ball, until, [last[1], last[2], last[3]]);
    },
    // The ball travels from its last point to p, arriving at time t (a throw or a carry).
    throwTo: function (t, p, z) { this.put(this.ball, t, [p[0], p[1], z || 4]); },
    event: function (t, e, extra) {
      const ev = { t: r2(t), e: e };
      for (const k in extra) ev[k] = extra[k];
      this.events.push(ev);
      if (ev.t > this.t) this.t = ev.t;
    },
    runner: function (rn, start) {
      const tr = { id: rn.id, from: rn.from, end: null, path: [[0, r1(start[0]), r1(start[1])]] };
      this.runners.push(tr);
      return tr;
    },
    done: function () {
      this.events.sort((a, b) => a.t - b.t);
      return { t: r2(this.t), ball: this.ball, fielders: this.fielders, runners: this.runners, events: this.events };
    }
  };

  // A runner moving forward at v0 who stops: the seconds and feet it takes him.
  function drift(rn, v0) {
    const a = T().BALL.accel, v = Math.min(v0 || 0, rn.run.speed);
    return { t: v / a, d: v * v / (2 * a) };
  }

  // Seconds for a runner s feet off his bag (moving away at v0) to stop, turn and get back to it.
  function backTime(rn, s, v0) {
    const dr = drift(rn, v0);
    const d = s + dr.d;
    if (d <= 0.5) return dr.t;
    return dr.t + 0.3 + Math.max(d / (0.8 * rn.run.speed), runTime(d, rn.run.speed, 0));
  }

  // Seconds of margin a runner on a hit wants before going on to base b with this many outs: the margin
  // at which his chance of being safe reaches the break-even rate for that base and out count (from run
  // expectancy, BALL.breakEven), or BALL.dare where there is none (Session 7, Claude's default).
  function dareFor(b, outs) {
    const B = T().BALL, be = B.breakEven && B.breakEven[b];
    if (!be) return B.dare;
    const p = be[Math.min(2, outs)];
    return B.dareShift + B.playSd * Math.log(p / (1 - p));
  }

  // A runner's track: from his start (s feet past his base, moving at v0, from time t0) to each base he
  // reaches, ending on base endBase, or put out on the way to base out.base at time out.t.
  function runTrack(S, rn, t0, times, endBase, out, s, v0) {
    s = s === undefined ? rn.s0 : s;
    v0 = v0 === undefined ? rn.v0 : v0;
    const begin = rn.from === 0 ? base(0) : pathPt(rn.from, rn.s0);
    const tr = S.runner(rn, begin);
    if (s !== rn.s0) S.put(tr.path, t0, pathPt(rn.from, s));
    else S.put(tr.path, t0, begin);
    let lastT = t0, lastS = s;
    for (let b = rn.from + 1; b <= endBase; b++) {
      lastT = times(b); lastS = (b - rn.from) * 90;
      S.put(tr.path, lastT, base(b));
    }
    if (!out && endBase === rn.from && s > 0.5) {
      // He holds: he stops (a runner still shuffling forward drifts a little farther), then goes back to his bag.
      const dr = drift(rn, v0);
      if (dr.d > 0) S.put(tr.path, t0 + dr.t, pathPt(rn.from, s + dr.d));
      S.put(tr.path, t0 + backTime(rn, s, v0), base(rn.from));
    }
    if (out) {
      // Where he is when the tag or force is made (never past the base).
      const cap = (out.base - rn.from) * 90 - 1.5;
      const moved = lastT === t0 ? (T().BALL.clock && T().BALL.clock.hits ? clockDist(out.t - t0, rn.run.speed, v0, T().BALL.clock.tau) : runDist(out.t - t0, rn.run.speed, v0)) : rn.run.speed * Math.max(0, out.t - lastT);
      S.put(tr.path, out.t, pathPt(rn.from, Math.max(lastS, Math.min(cap, lastS + moved))));
      tr.end = 0;
    } else {
      tr.end = endBase;
    }
    if (tr.end === 4 && endBase > rn.from) S.event(times(4), 'score', { id: rn.id });
    return tr;
  }

  // ---- Catching a ball in the air ----

  // Can a ball at this point be caught in foul ground?
  function foulCatchable(x, y) {
    const B = T().BALL;
    const r = len(x, y);
    if (y < 0) return r <= B.backstop;
    const off = Math.abs(Math.atan2(x, y)) / D2R - 45; // degrees past the line
    return off <= 0 || (r * Math.sin(off * D2R) <= B.foulRoom && r <= 330);
  }

  // The points of a path where a ball in the air can be caught at all, worked out once for the nine fielders: { k, p, o, i }, with o and i
  // whether it is low enough for an outfielder's or the catcher's reach, and for an infielder's leap (BALL.jumpReach); at the wall both leap.
  function catchable(path) {
    const B = T().BALL, pts = path.pts, landT = path.land ? path.land.t : Infinity, wallT = path.wall ? path.wall.t + 1e-9 : Infinity, out = [];
    const J = B.jumpReach, top = Math.max(B.wallReach, B.reach, J.reach);
    for (let k = 1; k < pts.length; k++) {
      const p = pts[k], h = p[3], r = p[4];
      if (p[0] > landT + 1e-9 || p[0] > wallT) break; // once it has touched the wall it is a live ball
      if (h > top) continue;
      const fence = r > path.near - 6 ? fenceOf(path, p) : Infinity, wall = path.fair && r > fence - 6;
      const o = h <= (wall ? B.wallReach : B.reach), i = h <= (wall ? B.wallReach : r >= J.from ? J.reach : B.reach);
      if (!o && !i) continue;
      if (r > fence + 1 && inFair(p[1], p[2])) continue; // over the wall
      if (foulCatchable(p[1], p[2])) out.push({ k: k, p: p, o: o, i: i });
    }
    return out;
  }

  // The fielder with the best chance at the ball before it lands: { fd, margin, k } or null.
  function bestCatch(path, D) {
    const B = T().BALL, can = catchable(path);
    let best = null;
    for (const pos in D) {
      const fd = D[pos], inf = !OUTF[pos] && pos !== 'C', deep = inf ? len(fd.at[0], fd.at[1]) : 0;
      let m = -Infinity, at = -1, first = -1, from = 0;
      for (const c of can) {
        if (c.k < from || !(inf ? c.i : c.o)) continue;
        const p = c.p, j = skip(fd, p, path, 0);
        if (j > 1) { from = c.k + j; continue; }
        // An infielder going back turns (inTurn, whole from 10 ft back) and looks over the shoulder (inBack, by the foot).
        const over = inf ? Math.max(0, p[4] - deep) : 0, turn = over ? B.inBack * over + B.inTurn * Math.min(1, over / 10) : 0;
        const pt = [p[1], p[2]], mk = p[0] - turn - reachT(fd, pt);
        if (mk < 0 && diveGap(fd, pt, p[0] - turn) > B.diveReach) continue; // out of reach, even diving
        if (mk >= 0 && first < 0) first = c.k;
        if (mk > m) { m = mk; at = c.k; }
      }
      if (at < 0) continue;
      const pref = (OUTF[pos] ? 0.3 : 0) - (pos === 'P' ? 0.4 : 0) - (pos === 'C' ? 0.2 : 0);
      const cand = { fd: fd, margin: m, k: first >= 0 ? first : at, score: Math.min(m, 1.5) + pref };
      if (!best || cand.score > best.score) best = cand;
    }
    return best;
  }

  // The share of balls an outfielder misses though there was time to spare (BALL.miss, 521), more at the wall.
  function unsure(best, path) {
    const M = T().BALL.miss, m = Math.max(0, best.margin), l = path.land, W = T().BALL.legs.near;
    const w = path.wall && !(l && l.t < path.wall.t) ? 1 : l ? Math.max(0, Math.min(1, 1 - (B3.data.fenceAt(dirOf(l.x, l.y), path.park) - l.r) / W)) : 0;
    return (1 - w) * M.open[0] * Math.min(1, m / 0.3) * Math.exp(-m / M.open[1]) + w * M.wall[0] * Math.exp(-m / M.wall[1]);
  }

  // ---- Fielding the ball once it is on the ground ----

  // The first fielder to the ball after it lands (or as it rolls): { fd, t, p, k }. A fielder who
  // dove and missed, or tried to catch it, loses time (penalty).
  function firstToBall(path, D, penalty, minR) {
    const B = T().BALL;
    const startT = path.land ? path.land.t : 0, pts = path.pts;
    let best = null, k0 = 1;
    while (k0 < pts.length && (pts[k0][0] < startT - 1e-9 || (minR && pts[k0][4] < minR))) k0++; // the first point that counts
    for (const pos in D) {
      const fd = D[pos];
      const extra = penalty[pos] || 0;
      for (let k = k0; k < pts.length; k++) {
        const p = pts[k];
        if (best && p[0] >= best.t) break;
        if (p[3] > B.fieldHeight || (minR && p[4] < minR)) continue;
        const j = skip(fd, p, path, extra); if (j > 1) { k += j - 1; continue; }
        const need = reachT(fd, [p[1], p[2]]) + extra;
        if (need <= p[0]) {
          if (!best || p[0] < best.t) best = { fd: fd, t: p[0], p: [p[1], p[2]], k: k };
          break;
        }
      }
    }
    if (!best) {
      // Nobody beat the ball to a point: whoever gets to where it stopped first.
      const p = path.pts[path.pts.length - 1];
      for (const pos in D) {
        const fd = D[pos], t = Math.max(p[0], reachT(fd, [p[1], p[2]]) + (penalty[pos] || 0));
        if (!best || t < best.t) best = { fd: fd, t: t, p: [p[1], p[2]], k: path.pts.length - 1 };
      }
    }
    return best;
  }

  // A hard ball isn't always handled (BALL.hot): 0 handled, 1 knocked down, 2 by the glove. The chance grows with the ball's energy, its
  // speed over the ground just before the glove squared.
  function easeOf(path, fd) {
    const B = T().BALL; let e = -9, t = 0;
    for (let k = 1; k < path.pts.length; k++) {
      const p = path.pts[k]; if (p[4] > B.infield + 45) break; if (p[3] > B.fieldHeight) continue;
      const m = p[0] - reachT(fd, [p[1], p[2]]); if (m > e) { e = m; t = p[0]; }
    }
    return [e, t];
  }
  function hot(g, path, k, fd) {
    const B = T().BALL;
    if (OUTF[fd.pos] || fd.pos === 'C') return 0;
    if (B.quick) { // by the seconds he had (BALL.quick, state.md 543)
      const Q = B.quick.by && B.quick.by[fd.pos] ? Object.assign({}, B.quick, B.quick.by[fd.pos]) : B.quick;
      if (Q.edge) {
        const h = Math.min(Q.most, Q.at1 * Math.exp(-Q.fall * (path.pts[k][0] - 1))), me = after(fd), K = me.back ? Math.pow(me.back.k, backOf(me, [path.pts[k][1], path.pts[k][2]])) : 1, u = Math.min(0.95, K * Q.edge[0] * Math.exp(-Math.max(0, easeOf(path, after(fd))[0] - Q.edge[2]) / Q.edge[1]));
        return g.rng.chance(h) ? (g.rng.chance(Q.past) ? 2 : 1) : g.rng.chance(u) ? 1 : 0;
      }
      return g.rng.chance(Math.min(Q.most, Q.at1 * Math.exp(-Q.fall * (path.pts[k][0] - 1)))) ? (g.rng.chance(Q.past) ? 2 : 1) : 0;
    }
    const a = path.pts[Math.max(0, k - 1)], b = path.pts[k], w = Math.hypot(b[1] - a[1], b[2] - a[2]) / Math.max(1e-6, b[0] - a[0]) / MPH;
    return g.rng.chance(Math.min(0.6, B.hot * w * w / 6400)) ? (g.rng.chance(B.hotPast) ? 2 : 1) : 0;
  }
  // Knocked down: a hit, and everyone moves up a base.
  function knocked(g, c, D, off, S, path, fd, k) {
    const p = path.pts[k], at = [p[1], p[2]];
    S.flight(path, p[0]);
    fieldAt(S, fd, at, p[0]);
    S.event(p[0], 'field', { pos: fd.pos, dive: reachT(fd, at) > p[0] });
    S.dir = dirOf(p[1], p[2]);
    const play = errorPlay(g, c, D, off, S, fd, p[0] + 1, at, bbType(c.la), 1, true);
    play.code = '1B';
    return play;
  }
  // A grounder an infielder can get to before it leaves the infield: { fd, t, p, k, dive } or null. not: a fielder it already got by.
  const GLOVES = ['P', 'C', '1B', '2B', '3B', 'SS'];
  // How far a fielder gets for a grounder (BALL.after, state.md 543): his first step that much later, and each foot sideways counts as so many.
  function after(fd) {
    const A = T().BALL.after && T().BALL.after[fd.pos], W = T().BALL.way, S = W && W.start && fd.pos !== 'P' && fd.pos !== 'C' ? { tau: W.start[0] } : null;
    return A ? Object.assign({}, fd, { react: fd.react + A[0] - (W && W.early && W.early[fd.pos] || 0) + (S ? W.start[1] : 0), side: A[1] }, S, W && W.toFirst && W.toFirst[fd.pos] ? { sideF: W.toFirst[fd.pos] } : null, W && W.back && W.back.of.indexOf(fd.pos) >= 0 ? { back: W.back.by && W.back.by[fd.pos] ? Object.assign({}, W.back, W.back.by[fd.pos]) : W.back } : null) : fd;
  }
  function infieldStop(g, path, D, not, la) {
    const s = firstStop(g, path, D, not);
    if (s) s.fd = D[s.fd.pos]; // once he has it he is himself again
    return s;
  }
  // From the first point their legs allow (j) on: the first one with enough to spare, never past where the most is.
  function keepAt(path, fd, j, K) {
    const B = T().BALL; let most = -9; const sp = [];
    for (let k = j; k < path.pts.length; k++) {
      const p = path.pts[k]; if (p[4] > B.infield + 45) break;
      if (p[3] > B.fieldHeight) { sp.push(-9); continue; }
      const m = p[0] - reachT(fd, [p[1], p[2]]); sp.push(m); if (m > most) most = m;
      if (p[4] > dist(fd.at, [0, 0])) break; // no deeper than they stood
    }
    const want = Math.min(K[0], K[1] * most);
    for (let i = 0; i < sp.length; i++) if (sp[i] >= want) return j + i;
    return j;
  }
  function firstStop(g, path, D, not) {
    const B = T().BALL, W = B.way || {}, dive = W.dive !== undefined ? W.dive : B.diveReach;
    let best = null, near = null;
    for (const pos of GLOVES) {
      if (not === pos) continue;
      const fd = after(D[pos]), top = W.high && W.high[pos] || B.fieldHeight;
      let first = null;
      for (let k = 1; k < path.pts.length; k++) {
        const p = path.pts[k];
        const r = p[4];
        if (r > B.infield + 45) break;
        if (p[3] > top) continue;
        if (pos === 'C' && r > 40) break;
        const j = skip(D[pos], p, path, 0); if (j > 1) { k += j - 1; continue; }
        let mk = p[0] - reachT(fd, [p[1], p[2]]);
        if (fd !== D[pos]) { // BALL.after: never sooner than his own legs
          const own = p[0] - reachT(D[pos], [p[1], p[2]]);
          if (first === null && own >= 0) first = k;
          mk = Math.min(mk, own);
        }
        if (mk >= 0) {
          let j = first === null ? k : first;
          if (W.keep && pos !== 'P' && pos !== 'C' && la >= (W.keep[2] === undefined ? -91 : W.keep[2])) j = keepAt(path, D[pos], j, W.keepOn && g.bases[0] && g.outs < 2 ? W.keepOn : W.keep);
          const q = path.pts[j]; // whether they have it goes by fd, when by their own run (BALL.after)
          const lag = pos === 'P' && W.yield || 0; if (!best || q[0] + lag < best.t + (best.fd.pos === 'P' && W.yield || 0)) best = { fd: fd, t: q[0], p: [q[1], q[2]], k: j, dive: false };
          break;
        }
        if (pos !== 'C' && pos !== 'P' && (!near || mk > near.m) && Math.max(diveGap(fd, [p[1], p[2]], p[0]), diveGap(D[pos], [p[1], p[2]], p[0])) <= dive) {
          near = { fd: fd, t: p[0], p: [p[1], p[2]], k: k, m: mk, dive: true };
        }
      }
    }
    if (best) return best;
    // One that stops in the infield before anyone reaches it: the first infielder there picks it up and plays it (state.md 508).
    const e = path.pts[path.pts.length - 1];
    if (path.fair && path.stop && !path.wall && e[4] <= B.infield) {
      for (const pos of GLOVES) {
        if (not === pos || (pos === 'C' && e[4] > 40)) continue;
        const fd = D[pos], t = Math.max(e[0], reachT(fd, [e[1], e[2]]));
        if (!best || t < best.t) best = { fd: fd, t: t, p: [e[1], e[2]], k: path.pts.length - 1, dive: false };
      }
      return best;
    }
    // A diving stop on a ball just out of reach.
    if (near && near.m > -0.35 && g.rng.chance(logistic((near.m + 0.12) / 0.06))) return near;
    return null;
  }

  // ---- Plays ----

  function bbType(la) { return la < 10 ? 'ground' : la < 25 ? 'line' : la <= 50 ? 'fly' : 'popup'; }

  // A close play at a base: true if the runner is safe. margin is ball time (+ tag) minus runner time.
  function safeBy(g, margin) { return g.rng.chance(logistic(margin / T().BALL.playSd)); }

  // Seconds for a fielder to get to base b (on the bag: no glove's reach).
  function toBase(fd, b) { return fd.react + runTime(dist(fd.at, base(b)), fd.speed, 0); }

  // The fielder who takes a throw at a base, and when: of those who cover it, whoever gets there first (state.md 508).
  const COVERS = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] };
  function cover(D, b, busy) {
    let best = null;
    for (const pos of COVERS[b]) {
      if (busy.indexOf(pos) >= 0) continue;
      const fd = D[pos], t = toBase(fd, b) - fd.react * 0.5; // the fielder moves on seeing the play
      if (!best || t < best.t) best = { fd: fd, t: t };
    }
    return best || { fd: D.P, t: toBase(D.P, b) };
  }

  function forcedOn(g) {
    const b = g.bases;
    return [!!b[0], !!(b[0] && b[1]), !!(b[0] && b[1] && b[2])];
  }

  // The result of a play: runners' end bases and the batter's.
  function result(code, bb, fd, caught, batter, runners, extra) {
    const p = { code: code, bb: bb, fielder: fd.pos, caught: caught, batter: batter, runners: runners };
    for (const k in extra) p[k] = extra[k];
    return p;
  }

  // A home run: everyone scores at a trot.
  function homeRun(g, c, path, D, off, S) {
    const B = T().BALL;
    S.flight(path, Infinity);
    S.event(path.hr.t, 'hr');
    const runners = [], trot = 22;
    for (let i = 0; i < 3; i++) {
      const rn = off.runners[i];
      if (!rn) { runners.push(null); continue; }
      runners.push(4);
      const t0 = B.batterBox + 0.5;
      runTrack(S, rn, t0, (b) => t0 + ((b - rn.from) * 90 - rn.s0) / trot, 4, null);
    }
    const bt = off.batter, t0 = bt.box;
    runTrack(S, bt, t0, (b) => t0 + b * 90 / trot, 4, null);
    const dir = dirOf(path.hr.x, path.hr.y), fd = dir < -15 ? D.LF : dir > 15 ? D.RF : D.CF;
    S.dir = dir;
    return result('HR', bbType(c.la), fd, false, 4, runners, {});
  }

  // A ball caught in the air. Runners who were going must get back (they can be doubled off).
  function caughtBall(g, c, path, D, off, S, best) {
    const B = T().BALL, E = T().ERR;
    const fd = best.fd, p = path.pts[best.k];
    const tc = p[0], at = [p[1], p[2]];
    S.dir = dirOf(at[0], at[1]);
    const hard = best.margin < 0.35;
    S.flight(path, tc);
    fieldAt(S, fd, at, tc);
    const bb = bbType(c.la);
    // A dropped routine fly is an error: the batter reaches, runners move up.
    // With ERR.drop (step 7b2y3c) any fair ball in the air can be dropped, by how hard it was.
    const DR = E.drop && c.la >= 10 && inFair(at[0], at[1]) ? E.drop : null;
    const run = DR && dist(fd.at, at) >= DR.far ? 1 : 0;
    if (DR ? g.rng.chance((OUTF[fd.pos] ? DR.out[run] * (DR.outBall ? DR.outBall[bb][run] : 1) : DR.inf[bb]) * fd.hands) : !hard && g.rng.chance(E.fly * fd.hands)) {
      S.event(tc, 'error', { pos: fd.pos });
      if (!inFair(at[0], at[1])) { // over foul ground: a foul, the batter still up, and an error to the fielder (state.md 517)
        S.ballAt(tc + 1, at, 1);
        return foulPlay(S, off, tc, { err: fd.pos });
      }
      return droppedBall(g, c, path, D, off, S, fd, tc, at, bb);
    }
    S.event(tc, 'catch', best.margin < 0 ? { pos: fd.pos, dive: true } : { pos: fd.pos });
    const code = bb === 'popup' ? 'PO' : bb === 'line' || bb === 'ground' ? 'LO' : 'FO';
    const runners = [], back = [null, null, null];
    let outs = g.outs + 1;
    let free = { t: tc, at: at, pos: fd.pos }; // who has the ball, where and since when (the next throw, a tag-up)
    for (let i = 2; i >= 0; i--) {
      const rn = off.runners[i];
      if (!rn) { runners[i] = null; continue; }
      // On a liner an infielder catches, a runner who isn't going freezes: he turns back BALL.freeze seconds after contact, each time a
      // little different, and must beat the ball to the bag, as a going runner does (state.md 514).
      const froze = !rn.going && bb === 'line' && !OUTF[fd.pos];
      const tOff = froze ? Math.min(tc, Math.max(0.15, B.freeze.at[rn.from - 1] + B.freeze.sd * spread(g))) : tc; // when he turns back
      if (!rn.going && !froze) {
        runners[i] = i + 1;
        // Back to the bag to tag (runTrack stops his shuffle and runs him back; never before the catch).
        // A tag-up leaves from the bag only once he is back on it.
        back[i] = Math.max(tc, backTime(rn, rn.s0, rn.v0));
        const tr = runTrack(S, rn, 0, null, rn.from, null);
        S.put(tr.path, back[i], base(rn.from));
        continue;
      }
      // He sees the catch, stops and turns back.
      const sAt = froze ? rn.s0 : Math.min(rn.s0 + rn.run.speed * Math.max(0, tc - rn.run.read), 88);
      const tBack = froze ? tOff + backTime(rn, sAt, rn.v0) : tc + 0.3 + runTime(sAt, rn.run.speed, 0);
      back[i] = tBack;
      const tr = S.runner(rn, pathPt(rn.from, rn.s0));
      S.put(tr.path, tOff, pathPt(rn.from, sAt));
      if (outs < 3) {
        const thrower = D[free.pos], tRel = free.t + thrower.xfer;
        const cv = cover(D, rn.from, [fd.pos, free.pos]);
        const tThrow = Math.max(tRel + throwTime(dist(free.at, base(rn.from)), thrower.arm), cv.t);
        // Whoever has a caught liner may beat a frozen runner to the bag alone.
        const tSelf = froze ? free.t + 0.1 + runTime(Math.max(0, dist(free.at, base(rn.from)) - 2), thrower.speed, 0) : Infinity;
        const self = tSelf < tThrow, tBall = self ? tSelf : tThrow, by = self ? thrower.pos : cv.fd.pos;
        if (tBall < tBack + 0.6 && !safeBy(g, tBall + B.tag - tBack)) {
          runners[i] = 0;
          outs++;
          const sOut = Math.max(1.5, sAt - runDist(tBall + B.tag - tOff - 0.3, rn.run.speed, 0));
          S.put(tr.path, tOff + 0.3, pathPt(rn.from, sAt));
          S.put(tr.path, tBall + B.tag, pathPt(rn.from, Math.min(sAt, sOut)));
          tr.end = 0;
          if (self) {
            S.ballAt(free.t, free.at, 4);
            S.throwTo(tBall, base(rn.from), 3);
            S.fielder(by, tBall, base(rn.from));
          } else {
            S.ballAt(tRel, free.at, 6);
            S.event(tRel, 'throw', { pos: thrower.pos, base: rn.from });
            S.throwTo(tBall, base(rn.from));
            coverAt(S, cv, rn.from, tBall + B.tag);
          }
          S.event(tBall + B.tag, 'out', { id: rn.id, base: rn.from, by: by });
          free = { t: tBall + B.tag, at: base(rn.from), pos: by };
          continue;
        }
      }
      runners[i] = i + 1;
      S.put(tr.path, tOff + 0.3, pathPt(rn.from, sAt));
      S.put(tr.path, tBack, base(rn.from));
      tr.end = rn.from;
    }
    // The batter runs toward first until the catch, then he's out.
    const bt = off.batter, tb = S.runner(bt, base(0));
    S.put(tb.path, bt.box, base(0));
    S.put(tb.path, tc, pathPt(0, Math.min(85, runDist(tc - bt.box, bt.run.speed, 0))));
    tb.end = 0;
    return result(code, bb, fd, true, 0, runners, {
      meta: { catchT: r2(tc), catchAt: at, fielder: fd.pos, back: back, dist: Math.round(len(at[0], at[1])), free: free }
    });
  }

  // An error on a ball in the air: the batter reaches, runners move up a base (two from second or
  // third on a ball dropped in the outfield).
  function droppedBall(g, c, path, D, off, S, fd, tc, at, bb) {
    const outfield = B3.data.OUTFIELD.indexOf(fd.pos) >= 0;
    const W = T().ERR.bases, L = W ? lostOutEnds(g, outfield ? W.dropOut : W.dropIn, off) : null;
    const bExtra = !L && outfield && g.rng.chance(0.35) ? 2 : 1;
    const runners = [];
    const taken = {};
    let last = 5;
    for (let i = 2; i >= 0; i--) {
      const rn = off.runners[i];
      if (!rn) { runners[i] = null; continue; }
      let to = Math.min(4, i + 1 + (outfield && i >= 1 ? 2 : 1));
      if (to < 4 && to >= last) to = last - 1;
      if (L) to = L.ends[i];
      runners[i] = to; last = to; taken[to] = true;
      const t0 = rn.going ? 0 : tc;
      runTrack(S, rn, t0, (b) => arrive(rn, b, t0, rn.s0, rn.v0), to, null);
    }
    let bTo = bExtra;
    if (L) bTo = L.batter; else while (bTo > 1 && (taken[bTo] || bTo >= last)) bTo--;
    const bt = off.batter;
    runTrack(S, bt, bt.box, (b) => arrive(bt, b, bt.box, 0, 0), bTo, null);
    S.ballAt(tc + 1, at, 1);
    return result('E', bb, fd, false, bTo, runners, {});
  }

  // A ground ball an infielder fields: throws to first, force plays, double plays, infield hits.
  function normTail(z) { // the two-sided share of a normal spread past z (Abramowitz and Stegun 7.1.26)
    const x = z / Math.SQRT2, t = 1 / (1 + 0.3275911 * x);
    return t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429)))) * Math.exp(-x * x);
  }
  function wildAt(E, fd, P0, d, hard) { // the chance a throw of d feet goes wild
    const F = E.far; let p = F ? (F.pow !== undefined ? F.at * Math.pow(d / 100, F.pow) : F.floor + normTail(1 / Math.max(1e-6, F.q * d / 100))) * fd.hands : E.throw * fd.hands * d / 100;
    if (E.throwBy && E.throwBy[fd.pos] !== undefined) p *= E.throwBy[fd.pos];
    if (E.throwIn && fd.pos === 'P' && Math.hypot(P0[0], P0[1]) < E.throwIn.ft) p *= E.throwIn.by;
    return p * hard;
  }
  function groundBall(g, c, path, D, off, S, stop) {
    if (T().BALL.nil) g.rng.next();
    const B = T().BALL, E = T().ERR;
    const fd = stop.fd, T0 = stop.t, P0 = stop.p;
    S.dir = dirOf(P0[0], P0[1]);
    const bb = bbType(c.la);
    S.flight(path, T0);
    const Q0 = fieldAt(S, fd, P0, T0); // where he stands when he has it
    S.event(T0, 'field', stop.dive ? { pos: fd.pos, dive: true } : { pos: fd.pos });
    const forced = forcedOn(g);
    const R = off.runners, bt = off.batter;
    const tb = arrive(bt, 1, bt.box, 0, 0); // batter to first
    // The infield adjusts to the runner (Session 20): against a batter faster than the average one (the same side, at the
    // placeholder Speed) infielders play in and hurry their throw to first, and against a slower one they take their time,
    // making up BALL.adapt of the difference.
    const avgT = arrive({ from: 0, run: { speed: T().RUN.speed } }, 1, boxTime(T().RUN.speed, bt.bats) + (bt.late || 0), 0, 0); // R2.3f5: the same start
    let hurry = B.adapt * (avgT - tb); const hurry0 = hurry;
    // A fumble: everyone safe, a base each.
    const M = B.misplay, F4 = M && M.four && M.four.at[fd.pos] !== undefined ? { at: M.four.at[fd.pos], ev: M.four.ev, err: typeof M.four.err === 'object' ? M.four.err[fd.pos] : M.four.err, time: M.time } : null, MY = F4 || (M && fd.pos === 'P' && M.P ? M.P : M), SL = !M ? undefined : fd.pos === 'P' ? M.P && M.P.slow : fd.pos === 'C' ? M.C && M.C.slow : undefined; let lost = 0;
    const kp = Math.max(1, stop.k), pa = path.pts[kp - 1], pb = path.pts[kp], hz = Math.hypot(pb[1] - pa[1], pb[2] - pa[2]), X9 = { la: c.la / 10, up: pb[3], fly: path.land && path.land.t < stop.t - 1e-9 ? 0 : 1, fall: Math.atan2(pa[3] - pb[3], Math.max(1e-6, hz)) * 18 / Math.PI };
    const BY = M && fd.pos === 'P' && M.P && M.P.by;
    if (M && (stop.lost || g.rng.chance(Math.min(0.9, (BY ? BY.at * Math.exp(BY.v * (c.ev - 90) / 10 + BY.h * X9[BY.x]) : SL !== undefined && c.ev < 60 ? SL : MY.at * Math.exp((F4 ? F4.ev : M.ev) * (c.ev - 90) / 10)) * fd.hands * (stop.dive ? E.hard : 1))))) lost = -MY.time * Math.log(1 - g.rng.next());
    // A stand-in (state.md 695): in MLB such a ball goes off the pitcher and away, often to another man. The game has no such play; the pitcher loses this long instead.
    if (stop.air && M && M.P && M.P.airLost) lost += M.P.airLost;
    if (!M && g.rng.chance(E.ground * fd.hands * (stop.dive ? E.hard : 1))) {
      S.event(T0, 'error', { pos: fd.pos });
      return errorPlay(g, c, D, off, S, fd, T0 + 1, P0, bb, 1, false, 'fumble');
    }
    let up = T0 + (stop.dive ? B.diveLoss : 0) + lost; if (lost && !M.keep) hurry = 0; // on their feet with the ball
    // Fielding on the run (Session 20): the farther he ran to the ball, the longer he takes to set his feet and throw
    // (a slow roller he charges, a ball deep in the hole), BALL.onRun seconds a foot past BALL.onRunFree, for at most
    // BALL.onRunCap feet (R2.3f4: an off-balance throw costs mostly a fixed amount).
    // The feed to second is quicker, and the run costs it less (BALL.two, state.md 514).
    const ran = B.onRun * Math.min(B.onRunCap, Math.max(0, dist(fd.at, Q0) - B.onRunFree)), W = B.two;
    const wy = B.way || {}, toF = [base(1)[0] - P0[0], base(1)[1] - P0[1]], mF = Math.max(1, len(toF[0], toF[1])), awayFt = -((Q0[0] - fd.at[0]) * toF[0] + (Q0[1] - fd.at[1]) * toF[1]) / mF;
    const more = (b) => (fd.pos === 'P' || fd.pos === 'C' ? 0 : (b === 1 && wy.away ? wy.away * awayFt : 0) + (b === 1 && wy.turn ? wy.turn * -((Q0[0] - fd.at[0]) * fd.at[1] - (Q0[1] - fd.at[1]) * fd.at[0]) / len(fd.at[0], fd.at[1]) : 0) - (wy.hands || 0));
    const wr = wy.run && (fd.pos === '2B' || fd.pos === '3B' || fd.pos === 'SS') ? wy.run : null, rq = wr ? Math.atan2((Q0[0] - fd.at[0]) * -fd.at[1] + (Q0[1] - fd.at[1]) * fd.at[0], -(Q0[0] - fd.at[0]) * fd.at[0] - (Q0[1] - fd.at[1]) * fd.at[1]) / D2R : 0;
    const byWay = wr ? ((Math.abs(rq) <= 45 ? wr.in : Math.abs(rq) >= 135 ? wr.back : rq < 0 ? wr.first : wr.third) - B.onRun) * Math.max(0, dist(fd.at, Q0) - B.onRunFree) : 0;
    const ready0 = (b) => (b === 2 ? up + Math.max(0.3, fd.xfer - W.feed) + W.run * ran : up + fd.xfer + ran + (b === 1 ? byWay : 0));
    const near = (fd.pos === '2B' || fd.pos === 'SS') && forced[0] && dist(P0, base(2)) < 22, NR = near && W.near || null;
    const ready = (b) => Math.max(up + (b === 2 && NR && NR.flip || 0.3), ready0(b) + more(b));
    let v36 = 0, fed36 = false;
    if (near) {
      const k2 = base(2), qx = Q0[0] - fd.at[0], qy = Q0[1] - fd.at[1], ql = len(qx, qy), tx = k2[0] - Q0[0], ty = k2[1] - Q0[1], tl = len(tx, ty);
      v36 = ql < 0.5 || T0 - reachT(fd, P0) >= 0.1 ? 0 : Math.max(0, Math.min(fd.speed, Math.sqrt(2 * B.accel * ql)) * (qx * tx + qy * ty) / (ql * Math.max(1, tl)));
      const fl = throwTime(dist(P0, k2), fd.arm), cv = cover(D, 2, [fd.pos]).t;
      fed36 = !!NR && Math.max(ready(2) + fl, cv) < up + runTime(tl, fd.speed, (NR.keep || 0) * v36);
    }
    // When the ball can be at base b: thrown, or carried if he is close to the bag (he runs it there).
    const carries = (b) => dist(P0, base(b)) < 22 && !(b === 2 && fed36);
    const ballAt = (b, seen) => (carries(b) ? up + runTime(dist(Q0, base(b)), fd.speed, b === 2 && NR ? (NR.keep || 0) * v36 : 0) :
      Math.max(ready(b) - (b === 1 ? hurry : 0) + throwTime(dist(P0, base(b)), seen ? fd.armSeen : fd.arm), cover(D, b, [fd.pos]).t));
    // Runners: forced runners go on contact; the rest go only if they can beat a throw.
    const tGo = (rn) => (rn.going ? 0 : rn.run.read);
    const runT = (rn, b) => arrive(rn, b, tGo(rn), rn.s0, rn.v0);
    const twoOut = g.outs === 2;
    const plan = [null, null, null]; // each runner's base if the play goes to first
    for (let i = 2; i >= 0; i--) {
      const rn = R[i];
      if (!rn) continue;
      if (forced[i] || twoOut || rn.going) { plan[i] = Math.min(4, i + 2); continue; }
      if (B.second && i === 1) { // by where the ball is hit, his legs, his Baserunning and his Daring (BALL.second)
        const lead = plan[2], way = lead === null || lead === 4;
        plan[1] = way && g.rng.chance(goThird(rn, fd.pos, S.dir, runT(rn, 3) - ballAt(3) - B.tag)) ? 3 : 2; continue;
      }
      // Not forced: he goes if he thinks he beats a throw to his next base.
      const est = ballAt(i + 2, true) + B.tag - runT(rn, i + 2) + g.rng.normal(0, rn.run.judge);
      const ahead = plan[i + 1];
      const open = i === 2 || ahead === null || ahead > i + 2 || ahead === 4;
      plan[i] = open && est > B.dare ? i + 2 : i + 1;
    }
    // The defense's choice: the lead forced runner (or a runner breaking for home) if it's a sure out,
    // with a relay to first for two; else the batter at first; with two outs, the easiest out.
    const F31 = fd.pos === '2B' || fd.pos === '3B' || fd.pos === 'SS';
    const rx = Q0[0] - fd.at[0], ry = Q0[1] - fd.at[1], rd = len(rx, ry), bx = P0[0] - base(2)[0], by2 = P0[1] - base(2)[1]; // their run; the line from second out to them
    const away = rd < 0.5 || T0 - reachT(fd, P0) >= 0.1 ? 0 : Math.max(0, Math.min(fd.speed, Math.sqrt(2 * B.accel * rd)) * (rx * bx + ry * by2) / (rd * Math.max(1, len(bx, by2))));
    const KN = F31 && !twoOut ? W.know : undefined, avgRun = T().RUN.speed;
    const OWN = near && W.own ? W.own[fd.pos] : undefined;
    if (near) {
      const k2 = base(2), k1 = base(1), d2 = dist(P0, k2), rn = R[0], pz = cover(D, 2, [fd.pos]), pv = pz.fd, d21 = dist(k2, k1);
      const ax = P0[0] - k2[0], ay = P0[1] - k2[1], cx = k1[0] - k2[0], cy = k1[1] - k2[1], bf = d2 * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;
      const tC = up + runTime(dist(Q0, k2), fd.speed, NR ? (NR.keep || 0) * v36 : 0), tF = Math.max(ready(2) + throwTime(d2, fd.arm), pz.t), rt = runT(rn, 2);
      const see = KN === undefined ? rt : arrive({ from: rn.from, run: { speed: avgRun + KN * (rn.run.speed - avgRun) } }, 2, tGo(rn), rn.s0, rn.v0);
      const ask = W.bar ? W.bar.at + (W.bar.feet || 0) * d2 / 10 : 0, trn = W.pivot + (W.back !== undefined ? W.back * bf : 0);
      const c1 = cover(D, 1, [fd.pos]).t, f1 = cover(D, 1, [fd.pos, pv.pos]).t, fC = throwTime(d21, fd.arm), fF = throwTime(d21, pv.arm);
      const rC = Math.max(tC + Math.max(0.2, (OWN === undefined ? trn : OWN) - fd.release) + fC, c1), rF = Math.max(tF + Math.max(0.2, trn - pv.release) + fF, f1);
      if (NR && NR.two && !twoOut && see - tC > ask && see - tF > ask) fed36 = rF < rC || (rF === rC && tF < tC);
    }
    const options = [];
    for (let i = 2; i >= 0; i--) {
      const rn = R[i];
      if (!rn || plan[i] !== i + 2) continue;
      const b = i + 2;
      const tBall = ballAt(b);
      const tag = forced[i] ? 0 : B.tag;
      options.push({ i: i, b: b, rn: rn, tBall: tBall, margin: runT(rn, b) - (tBall + tag), force: forced[i] });
      const op = options[options.length - 1];
      op.seen = KN === undefined || b !== 2 || !forced[i] ? op.margin : arrive({ from: rn.from, run: { speed: avgRun + KN * (rn.run.speed - avgRun) } }, b, tGo(rn), rn.s0, rn.v0) - (tBall + tag);
    }
    const t1 = ballAt(1);
    const first = { i: -1, b: 1, rn: bt, tBall: t1, margin: tb - t1, force: true };
    let choice = first;
    const O1 = fd.pos === '1B' && forced[0] && !twoOut ? W.own1 || {} : null, sec = O1 && options.find((o) => o.i === 0 && o.force);
    let two1 = null, pA = 0, pB = 0; // the throw to second after their own step on first: when they let go, its flight, the man at second
    if (sec) {
      const k2 = base(2), k1 = base(1), cz = cover(D, 2, ['1B']), pv = cz.fd, c1 = cover(D, 1, ['1B', pv.pos]).t, d2 = dist(P0, k2), d12 = dist(k2, k1);
      const ax = P0[0] - k2[0], ay = P0[1] - k2[1], cx = k1[0] - k2[0], cy = k1[1] - k2[1], bf = d2 * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;
      const trn = W.pivot + (W.back !== undefined ? W.back * bf : W.wide * Math.max(0, d2 - 40)), fl = throwTime(d12, pv.arm), av = E.adv ? E.adv * (E.advIn !== undefined ? E.advIn : 0.5) * pv.hands : 0, rt = runT(R[0], 2);
      if (carries(1)) two1 = { turn: W.pivot - fd.release, fl: throwTime(d12, fd.arm), cv: cz, rt: rt };
      const close = (m) => (m > -0.25 ? logistic(m / B.playSd) : 0);
      pA = logistic(sec.margin / B.playSd) * (1 - (W.fail || 0)) * (1 - av) * close(tb - Math.max(sec.tBall + Math.max(0.2, trn - pv.release) + (O1.late || 0) + fl, c1));
      pB = two1 && O1.tag !== undefined ? logistic(first.margin / B.playSd) * close(rt - Math.max(t1 + Math.max(0.2, two1.turn) + two1.fl, cz.t) - O1.tag) : 0;
    }
    if (twoOut) {
      for (const o of options) if (o.force && o.margin > choice.margin) choice = o;
    } else {
      const PK = W.pick, base0 = B.leadMargin !== undefined ? B.leadMargin : 0.12;
      const close = PK && g.inning >= 7 && Math.abs(g.score[0] - g.score[1]) <= 1;
      const askAt = (o) => {
        if (B.second && !o.force && o.i === 1) { // does this fielder look at him, and what does he ask?
          const N = B.second, look = fd.pos === 'SS' && S.dir < N.cut ? N.hole : N.look[fd.pos];
          return g.rng.chance(look) ? N.ask + N.sd * g.rng.normal(0, 1) : Infinity;
        }
        const BR = W.bar;
        if (BR && o.b === 2 && o.force && F31 && NR && NR.floor !== undefined) return Math.max(NR.floor, BR.at + (BR.feet || 0) * dist(P0, base(2)) / 10);
        if (BR && o.b === 2 && o.force && F31) return BR.at + (BR.feet || 0) * dist(P0, base(2)) / 10 + (BR.away || 0) * away + (BR.sd ? BR.sd * g.rng.normal(0, 1) : 0);
        if (fd.pos === 'C' && W.barC !== undefined && o.b === 2 && o.force) return W.barC;
        if (!PK || !o.force) return base0;
        if (o.b === 3) return carries(3) ? base0 : Infinity;
        if (o.b === 4) return Math.max(base0, PK.home - (close ? PK.late : 0) + PK.homeSd * g.rng.normal(0, 1));
        const x = PK.at[fd.pos];
        if (x && O1 && O1.bar && o.b === 2) return O1.bar.at + (O1.bar.feet || 0) * dist(P0, base(2)) / 10 + (O1.bar.bag || 0) * dist(P0, base(1)) / 10 + x[1] * g.rng.normal(0, 1);
        return x ? x[0] + x[1] * g.rng.normal(0, 1) : base0;
      };
      for (const o of options) if (o.seen > askAt(o) && (choice === first || o.b > choice.b)) choice = o; // R2.3n1: leadMargin, a test-only key (absent = 0.12)
    }
    if (sec && O1.choose) {
      if (choice === sec) { if (first.margin > 0 && pB > pA) choice = first; }
      else if (choice === first && first.margin <= 0 && sec.margin > first.margin) choice = sec;
    }
    let clean = 0; if (lost) { const h = hurry; up -= lost; hurry = hurry0; clean = tb - ballAt(1); up += lost; hurry = h; } // their margin at first had they held it
    // A wild throw: the out isn't made and everyone moves up.
    const throwD = dist(P0, base(choice.b));
    const flat = fd.pos === 'P' ? W.failP : F31 || fd.pos === '1B' ? W.fail : 0;
    const FE = W.err && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) ? (fd.pos === 'P' ? W.err.P : W.err.four) : null;
    if (!carries(choice.b) && !FE && g.rng.chance(wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1)))) {
      S.event(ready(choice.b), 'throw', { pos: fd.pos, base: choice.b });
      S.ballAt(ready(choice.b), P0, 4);
      coverAt(S, cover(D, choice.b, [fd.pos]), choice.b, choice.tBall);
      S.event(choice.tBall, 'error', { pos: fd.pos });
      return errorPlay(g, c, D, off, S, fd, choice.tBall, base(choice.b), bb, 1, false, 'wild');
    }
    const runners = [null, null, null];
    let outs = 0, batterTo = 1, outAt = null;
    const outsList = [];
    if (carries(choice.b)) {
      S.ballAt(up, P0, 3);
      S.throwTo(choice.tBall, base(choice.b), 3);
      S.fielder(fd.pos, choice.tBall, base(choice.b));
    } else {
      S.event(ready(choice.b), 'throw', { pos: fd.pos, base: choice.b });
      S.ballAt(ready(choice.b), P0, 4);
      S.throwTo(choice.tBall, base(choice.b));
      coverAt(S, cover(D, choice.b, [fd.pos]), choice.b, choice.tBall);
    }
    let firstOut = !safeBy(g, -choice.margin);
    const noOut = !!(firstOut && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) && g.rng.chance(flat)); // nothing came of it at the bag
    if (noOut) firstOut = false;
    // ERR.catch (step 7b2y3c): the throw was in time and the fielder covering doesn't hold it. A feed to second under BALL.two.err has its own share of these.
    if (E.catch && firstOut && !FE && !carries(choice.b)) {
      const cv = cover(D, choice.b, [fd.pos]).fd, K = E.catch[choice.b];
      if (g.rng.chance((typeof K === 'number' ? K : K[cv.pos]) * cv.hands)) {
        S.event(choice.tBall, 'error', { pos: cv.pos, miss: 1 });
        return errorPlay(g, c, D, off, S, cv, choice.tBall, base(choice.b), bb, 1, false, 'catch');
      }
    }
    let ferr = null, fbat = false; // the failed feed's error
    if (noOut && FE && g.rng.chance(FE[0])) {
      ferr = { pos: g.rng.chance(FE[1]) ? cover(D, 2, [fd.pos]).fd.pos : fd.pos, bases: 1, adv: [], scored: [], far: g.rng.chance(FE[2]) };
      fbat = ferr.far && g.rng.chance(FE[3]);
      S.event(choice.tBall, 'error', E.catch && ferr.pos !== fd.pos ? { pos: ferr.pos, feed: 1 } : { pos: ferr.pos });
    }
    const lostFC = !!(W.lostFC && !firstOut && !noOut && choice.b === 2 && choice.force && first.margin > 0); // the race lost, the batter was there to be had
    let relay = null, back1 = null;
    if (firstOut) {
      outs++;
      outsList.push({ who: choice.i, b: choice.b, t: choice.tBall + (choice.force ? 0 : B.tag) });
      // A relay to first for a double play (or a triple-play-free second out).
      if (choice !== first && g.outs + 1 < 3) {
        const piv = carries(choice.b) ? fd : cover(D, choice.b, [fd.pos]).fd;
        // The turn (BALL.two): slower off a feed from past 40 ft, never the same twice, and no quicker for a fast batter (MLB's isn't).
        const bk = base(choice.b), b1 = base(1), ax = P0[0] - bk[0], ay = P0[1] - bk[1], cx = b1[0] - bk[0], cy = b1[1] - bk[1], backFt = throwD * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;
        const turn = (OWN !== undefined && choice.b === 2 && carries(2) ? OWN : W.pivot + (W.back !== undefined ? W.back * backFt : W.wide * Math.max(0, throwD - 40))) + W.sd * spread(g);
        const release = choice.tBall + Math.max(0.2, turn - piv.release) + (fd.pos === 'P' && choice.b === 2 && W.lateP || 0) + (O1 && choice.b === 2 && O1.late || 0);
        const cv1 = cover(D, 1, [fd.pos, piv.pos]);
        const t1b = Math.max(release + throwTime(dist(base(choice.b), base(1)), piv.arm), cv1.t);
        relay = { t: t1b, release: release, piv: piv, cv1: cv1 };
        // R2.3r2: the relay goes astray with chance ERR.adv x ERR.advIn x the pivot's Hands. The first out stands; the
        // batter and the runners not out take one base more. Absent ERR.adv, no draw.
        if (E.adv && g.rng.chance(E.adv * (E.advIn !== undefined ? E.advIn : 0.5) * piv.hands)) {
          relay.err = { pos: piv.pos, bases: 1, adv: [], scored: [] };
        } else if (tb > t1b - 0.25 && !safeBy(g, t1b - tb)) {
          outs++;
          outsList.push({ who: -1, b: 1, t: t1b });
          batterTo = 0;
        }
      } else if (choice === first) {
        batterTo = 0;
        if (two1 && O1.tag !== undefined && g.outs + 1 < 3) { // the force is gone: a throw and a tag
          const rel = choice.tBall + Math.max(0.2, two1.turn + W.sd * spread(g)), at2 = Math.max(rel + two1.fl, two1.cv.t), tg = at2 + O1.tag;
          if (two1.rt > tg - 0.25) {
            back1 = { rel: rel, at: at2, t: tg, cv: two1.cv, out: !safeBy(g, tg - two1.rt) };
            if (back1.out) { outs++; outsList.push({ who: 0, b: 2, t: tg, by: two1.cv.fd.pos }); }
          }
        }
      }
    }
    // Where everyone ends.
    for (let i = 2; i >= 0; i--) {
      if (!R[i]) continue;
      runners[i] = plan[i];
      if (firstOut && choice.i === i) runners[i] = 0;
    }
    if (back1 && back1.out) runners[0] = 0;
    if (choice === first && !firstOut) batterTo = 1; // an infield hit
    const rerr = ferr || (relay && relay.err);
    if (ferr && E.bases) { // the failed feed's own row (ERR.bases.feed), in place of BALL.two.err's "goes far" and "the batter too"
      const r = lostOutEnds(g, E.bases.feed, off);
      ferr.adv = []; ferr.scored = []; // as below: who went past where the play without the error leaves them
      for (let i = 2; i >= 0; i--) if (r.ends[i] !== null) {
        if (r.ends[i] > runners[i]) { ferr.adv.push(i + 1); if (r.ends[i] === 4) ferr.scored.push(i + 1); }
        runners[i] = r.ends[i];
      }
      if (r.batter > 1) ferr.adv.push(0);
      batterTo = r.batter;
    } else if (rerr && (!ferr || ferr.far)) {
      let last = 5;
      for (let i = 2; i >= 0; i--) {
        const to = runners[i];
        if (to === null || to === 0) continue;
        if (to < 4) {
          const nt = to + 1 < last || to + 1 === 4 ? to + 1 : to;
          if (nt > to) { rerr.adv.push(i + 1); if (nt === 4) rerr.scored.push(i + 1); }
          runners[i] = nt;
        }
        last = runners[i];
      }
      if (2 < last && (!ferr || fbat)) { batterTo = 2; rerr.adv.push(0); }
    }
    if (ferr && ferr.adv.indexOf(1) < 0) ferr.adv.push(1);
    // Code.
    let code, bad = false;
    const runnerOut = runners.some((x) => x === 0);
    if (batterTo === 0 && runnerOut) code = 'DP';
    else if (batterTo === 0) code = 'GO';
    else if (runnerOut || noOut || lostFC) code = 'FC';
    else { bad = lost > 0 && clean > 0 && g.rng.chance(MY.err === undefined ? M.err : typeof MY.err === 'object' ? 1 / (1 + Math.exp(-(MY.err.at + MY.err.v * (c.ev - 90) / 10))) : MY.err); code = bad ? 'E' : '1B'; if (bad) S.event(T0, 'error', { pos: fd.pos });
      if (bad && E.bases) { const r = lostOutEnds(g, E.bases.fumble, off); batterTo = r.batter; for (let i = 0; i < 3; i++) runners[i] = r.ends[i]; } }
    // The third out on a force or on the batter: no runs count (game.js applies it). Runs never count
    // on these plays, so runsCount stays unset.
    // Script: the throw(s), the runners.
    if (relay) {
      S.fielder(relay.piv.pos, relay.release, base(choice.b));
      S.ballAt(relay.release, base(choice.b), 4);
      S.event(relay.release, 'throw', { pos: relay.piv.pos, base: 1 });
      S.throwTo(relay.t, base(1));
      if (rerr) S.event(relay.t, 'error', { pos: relay.piv.pos }); // R2.3r2: the relay gets away at first
      coverAt(S, relay.cv1, 1, relay.t);
    }
    if (back1) {
      S.event(back1.rel, 'throw', { pos: fd.pos, base: 2 });
      S.ballAt(back1.rel, base(1), 4);
      S.throwTo(back1.at, base(2));
      coverAt(S, back1.cv, 2, back1.at);
    }
    // Who makes each out (Session 38, for the putouts): the fielder who carried the ball there, or the cover man.
    const byAt = (o) => (o.who === -1 && relay ? relay.cv1.fd.pos : carries(choice.b) ? fd.pos : cover(D, choice.b, [fd.pos]).fd.pos);
    for (const o of outsList) S.event(o.t, 'out', { id: o.who < 0 ? bt.id : R[o.who].id, base: o.b, by: o.by || byAt(o) });
    for (let i = 2; i >= 0; i--) {
      const rn = R[i];
      if (!rn) continue;
      const o = outsList.find((x) => x.who === i);
      runTrack(S, rn, tGo(rn), (b) => runT(rn, b), o ? o.b - 1 : runners[i], o ? { base: o.b, t: o.t } : null);
    }
    const bo = outsList.find((x) => x.who === -1);
    runTrack(S, bt, bt.box, (b) => arrive(bt, b, bt.box, 0, 0), bo ? 0 : batterTo, bo ? { base: 1, t: bo.t } : null);
    if (code === '1B') S.event(tb, 'safe', { id: bt.id, base: 1 });
    // The tag as the third out isn't a force: a man who scored before it counts.
    if (back1 && back1.out && g.outs + outs >= 3) return result(code, bb, fd, false, batterTo, runners, { runsCount: [1, 2].every((i) => !R[i] || runners[i] !== 4 || runT(R[i], 4) < back1.t) });
    return result(code, bb, fd, false, batterTo, runners, ferr ? { err: ferr, noOut: true } : rerr ? { err: rerr } : noOut || lostFC ? { noOut: true } : {});
  }

  // An error: the batter is safe at first (or second), and runners move up `extra` bases past where they
  // were. kind: which row of ERR.bases says where they end instead, when that lever is set.
  function errorPlay(g, c, D, off, S, fd, t, at, bb, extra, single, kind) {
    const W = kind && T().ERR.bases, L = W ? lostOutEnds(g, W[kind], off) : null;
    const runners = [null, null, null];
    let last = 5;
    for (let i = 2; i >= 0; i--) {
      const rn = off.runners[i];
      if (!rn) continue;
      let to = Math.min(4, i + 1 + extra);
      if (to < 4 && to >= last) to = last - 1;
      if (L) to = L.ends[i];
      runners[i] = to; last = to;
      const t0 = rn.going ? 0 : rn.run.read;
      runTrack(S, rn, t0, (b) => arrive(rn, b, t0, rn.s0, rn.v0), to, null);
    }
    let bTo = L ? L.batter : g.rng.chance(0.25) ? 2 : 1;
    if (!L && (single || bTo >= last)) bTo = 1; // a knocked-down ball (knocked) is a single
    const bt = off.batter;
    runTrack(S, bt, bt.box, (b) => arrive(bt, b, bt.box, 0, 0), bTo, null);
    S.ballAt(t + 0.8, [at[0] + 15, at[1] + 10], 0);
    return result('E', bb, fd, false, bTo, runners, {});
  }

  // How much of the turn costs him (BALL.pickTurn): 0 while his run and the throw differ by `from` degrees or less, 1 from `to` on.
  function turnShare(at, p, b, W) {
    const x = p[0] - at[0], y = p[1] - at[1], u = b[0] - p[0], v = b[1] - p[1], m = len(x, y) * len(u, v);
    if (m < 1e-6) return 0;
    const a = Math.acos(Math.max(-1, Math.min(1, (x * u + y * v) / m))) / D2R;
    return Math.max(0, Math.min(1, (a - W.from) / (W.to - W.from)));
  }

  // Step 7b2y3b (ERR.onHit, state.md 730; null: off): MLB's errors on hits. Every number is MLB's measured share; what the words mean is in tune.js.
  const ON_HIT = ['miss', 'toss', 'inf', 'on', 'bat', 'run'];
  function pickShare(g, list, from) { // one draw: which of the shares
    const u = g.rng.next(); let s = 0;
    for (let i = 0; i < list.length - 1; i++) { s += list[i]; if (u < s) return from + i; }
    return from + list.length - 1;
  }
  // Who moves and how far. hb: the batter's base on the hit alone; ends: each runner's (0 out, null nobody). The batter stays only if a runner could
  // still move, and then one must have. Nobody passes: a player behind pushes the one ahead. Gives { batter, ends, adv, n, scored }.
  function afterError(g, W, kind, hb, ends) {
    const on = ends.some((e) => e !== null), able = ends.some((e) => e > 0 && e < 4), bat = W.bat[kind], row = on && bat.some[hb - 1];
    const stays = able && row ? g.rng.chance(row[0]) : false;
    const b = stays ? hb : Math.min(4, hb + pickShare(g, row ? row.slice(1) : on ? [1] : bat.none, 1));
    let out, moved = !stays;
    for (let k = 0; k < 40; k++) {
      out = ends.slice(); let behind = b;
      for (let i = 0; i < 3; i++) {
        const e = ends[i];
        if (e === null || e === 0) continue;
        let to = e;
        if (e < 4) to = Math.min(4, Math.max(e + (e > 1 ? pickShare(g, W.run[kind][stays ? 0 : 1][e - 2], 0) : 1), behind < 4 ? behind + 1 : 4));
        if (to > e) moved = true;
        out[i] = behind = to;
      }
      if (moved) break;
    }
    if (!moved) for (let i = 2; i >= 0; i--) if (out[i] > 0 && out[i] < 4) { out[i]++; break; }
    const r = { batter: b, ends: out, adv: [], n: [], scored: [] };
    for (let i = 2; i >= 0; i--) if (out[i] > ends[i]) { r.adv.push(i + 1); r.n.push(out[i] - ends[i]); if (out[i] === 4) r.scored.push(i + 1); }
    if (b > hb) { r.adv.push(0); r.n.push(b - hb); if (b === 4) r.scored.push(0); }
    return r;
  }
  // Step 7b2y3d (ERR.bases, state.md 744; null: off): where everyone ends after an error that lost an out, W one kind's row (tune.js). The batter first, then each
  // runner from behind: nobody passes, a player behind pushes the one ahead, so a forced runner moves. Gives { batter, ends } (4 home, null nobody).
  function lostOutEnds(g, W, off) {
    const bat = pickShare(g, W.bat, 1), ends = [null, null, null];
    let behind = bat, forced = true;
    for (let i = 0; i < 3; i++) {
      if (!off.runners[i]) { forced = false; continue; }
      const w = W.run[i][bat > 1 ? 1 : 0], row = Array.isArray(w[0]) ? w[(forced ? 2 : 0) + (g.outs === 2 ? 1 : 0)] : w;
      ends[i] = behind = Math.min(4, Math.max(i + 1 + pickShare(g, row, 0), behind < 4 ? behind + 1 : 4));
    }
    return { batter: bat, ends: ends };
  }
  // Which bases were taken before the hit, for tossOn and infOn (step 7b2y3b2): 1 second, whatever else; 2 third and not second; 0 first only.
  function basesOn(ends) { return ends[1] !== null ? 1 : ends[2] !== null ? 2 : 0; }
  function errorOf(pos, k, r) { return { pos: pos, k: k, bases: Math.max.apply(null, r.n), adv: r.adv, n: r.n, scored: r.scored }; }
  // An infielder's, the pitcher's or the catcher's throw that gets away on an infield hit on the ground. This is a chance per infield HIT, not per throw:
  // nobody has measured how often MLB's fielder throws at all on one (state.md 729a).
  function infieldHitError(g, W, c, play, D, off, S) {
    const hb = { '1B': 1, '2B': 2, '3B': 3 }[play.code], pos = play.fielder;
    if (!hb || c.la >= 10 || OUTF[pos] || play.err || play.batter !== hb || play.runners.indexOf(0) >= 0) return;
    const ends = [0, 1, 2].map((i) => (off.runners[i] ? play.runners[i] : null));
    const on = ends.some((e) => e !== null);
    if (!g.rng.chance(W.inf[pos] * (on ? W.on : 1) * D[pos].hands * (on && W.infOn ? W.infOn[pos][basesOn(ends)] : 1))) return;
    const r = afterError(g, W, 'inf', hb, ends), safe = S.events.find((e) => e.e === 'safe'), te = safe ? safe.t : S.t;
    S.event(te, 'error', { pos: pos });
    S.ballAt(te + 0.8, [base(1)[0] + 15, base(1)[1] - 10], 0);
    const run = (rn, from, to) => { // on from the base the hit gave
      const tr = S.runners.find((x) => x.from === rn.from && x.id === rn.id);
      if (!tr || to <= from) return;
      const t0 = Math.max(te + 0.5, tr.path[tr.path.length - 1][0]), at = (b) => t0 + (b - from) * 90 / rn.run.speed;
      for (let b = from + 1; b <= to; b++) S.put(tr.path, at(b), base(b));
      tr.end = to;
      if (to === 4) S.event(at(4), 'score', { id: rn.id });
    };
    for (let i = 2; i >= 0; i--) if (off.runners[i]) run(off.runners[i], ends[i], r.ends[i]);
    run(off.batter, hb, r.batter);
    play.batter = r.batter; play.runners = r.ends; play.err = errorOf(pos, 'throw', r);
  }

  // A hit to the outfield (or a ball that drops in): runners take what the throw allows.
  const OUTF = { LF: 1, CF: 1, RF: 1 };
  function hit(g, c, path, D, off, S, got, inAir, airMargin) {
    const B = T().BALL;
    const fd = got.fd, tp = got.t, pp = got.p, dir = S.dir = dirOf(pp[0], pp[1]);
    const bb = bbType(c.la);
    S.flight(path, tp);
    fieldAt(S, fd, pp, tp);
    S.event(tp, 'field', { pos: fd.pos });
    if (path.wall && path.wall.t < tp) S.event(path.wall.t, 'wall');
    // An outfielder who charged in to field it throws sooner than one who went back or to the wall (Session 6).
    const charged = OUTF[fd.pos] && dist(pp, base(0)) < dist(fd.at, base(0)) - B.chargeFt;
    const ready = tp + B.gather + fd.xfer - (charged ? B.chargeGain : 0);
    // Milestone R, step 7b2f2 (BALL.pickTurn, state.md 548; null: off): how soon he throws goes by how far he must turn from his run to the base,
    // not by whether he came in. Only for the batter's try for second and for runners behind a single: on doubles (the batter to third or
    // home, the runner from first to home) MLB's plays don't show it, so those throws keep the clock above. who: the runner's base, 0 the batter.
    const PT = OUTF[fd.pos] ? B.pickTurn : null;
    const CK = B.clock && B.clock.hits ? B.clock : null, H = CK && CK.hits, CO = OUTF[fd.pos] ? CK : null;
    // How cleanly he picked it up: one draw a ball, which every runner and the batter see. He can't throw before he has it.
    const clean = CO && H.clean ? g.rng.normal(0, H.clean) : 0;
    const readyFor = (b, who) => (CO ? tp + Math.max(0, fd.xfer + H.pick + clean) + clockTurn(fd.at, pp, base(b), CO.turn) + (b === 4 && who === 2 ? CO.home : 0) :
      !PT || (who === 0 && b !== 2) || (who === 1 && b === 4) ? ready : tp + fd.xfer + PT.least + (PT.most - PT.least) * turnShare(fd.at, pp, base(b), PT));
    // An outfielder's throw on a hit goes at a share of his top arm (Statcast's arm strength is his hardest throws).
    // The share fades to his full arm by throwFar: a long throw (a relay home on a double) is all-out anyway.
    const eff = (d) => (OUTF[fd.pos] && !CO ? 1 - (1 - B.ofEffort) * Math.max(0, 1 - d / B.throwFar) : 1);
    const tBall = (b, seen, who) => { const d = dist(pp, base(b)); return Math.max(readyFor(b, who) + throwTime(d, (seen ? fd.armSeen : fd.arm) * eff(d)), cover(D, b, [fd.pos]).t); };
    const R = off.runners, bt = off.batter;
    const twoOut = g.outs === 2;
    const landT = path.land ? path.land.t : 0;
    // When each runner really starts: with two outs on contact; on a ball in the air, he judges whether a
    // fielder can get to it (airMargin: the best fielder's seconds to spare, with an error from his
    // Baserunning): if it clearly drops he goes after a longer read (a line drive's freeze), else from
    // halfway once he reads that it drops; on a ground ball, after his read, except that a runner on second
    // who isn't forced holds on a grounder hit in front of him (to the left side) until it is through the
    // infield (Session 6).
    const forced = forcedOn(g);
    let passT = 0;
    for (const p of path.pts) if (p[4] >= B.infield) { passT = p[0]; break; }
    const start = (rn) => {
      if (rn.going) return { t: 0, s: rn.s0, v: rn.v0 };
      if (twoOut) return { t: Math.max(0, rn.run.read - (H && rn.from === 1 ? H.quick || 0 : 0)), s: rn.s0, v: rn.v0 };
      if (inAir) {
        if (airMargin + g.rng.normal(0, rn.run.judge * B.dropJudge) < -B.dropSure) return { t: Math.max(0, rn.run.read * B.airRead + (H && rn.from === 2 ? H.wait : 0) - (H && rn.from === 1 ? H.jump || 0 : 0)), s: rn.s0, v: 0 };
        return { t: landT + rn.run.read * B.dropRead + (H && rn.from === 2 ? H.wait : 0), s: Math.max(rn.s0, B.halfway * 90), v: rn.run.speed * 0.4 };
      }
      if (rn.from === 2 && !forced[1] && dir < B.frontSp) return { t: Math.max(rn.run.read, passT + rn.run.read - (H ? H.front : 0)), s: rn.s0, v: 0 };
      if (H && rn.from === 2) return { t: rn.run.read + H.see, s: rn.s0, v: rn.v0 };
      return { t: rn.run.read, s: rn.s0, v: rn.v0 };
    };
    // What a runner asks on a hit. Under two out: more for third, and more for home from second.
    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + (g.outs > 1 ? (nb === 3 && rn.from === 1 ? H.tight || 0 : 0) : nb === 3 ? H.care : nb === 4 && rn.from === 2 ? H.dear : 0);
    const plans = [];
    let aheadEnd = 5;
    for (let i = 2; i >= 0; i--) {
      const rn = R[i];
      if (!rn) { plans[i] = null; continue; }
      const st = start(rn);
      const at = (b) => arrive(rn, b, st.t, st.s, st.v);
      let to = forced[i] ? i + 2 : i + 1;
      // He keeps going while he judges he'll make the next base with his margin to spare.
      while (to < 4) {
        const nb = to + 1;
        if (nb >= aheadEnd && nb < 4) break;
        const est = tBall(nb, true, rn.from) + B.tag - at(nb) + g.rng.normal(0, H ? clockErr(rn.run, CK.sure) : rn.run.judge);
        if (est > (H ? askOf(rn, nb) : dareFor(nb, g.outs))) to = nb; else break;
      }
      if (to < 4 && to >= aheadEnd) to = aheadEnd - 1;
      plans[i] = { rn: rn, to: to, at: at, st: st };
      aheadEnd = to;
    }
    // The batter-runner (never thrown out trying to stretch it: Claude's default for M1).
    const bAt = (b) => arrive(bt, b, bt.box, 0, 0);
    let bTo = 1;
    while (bTo < 4) {
      const nb = bTo + 1;
      if (nb >= aheadEnd && nb < 4) break;
      const margin = tBall(nb, true, 0) + B.tag - bAt(nb);
      // R2.3j3b3 (6.3 item 1q): the stretch to third has its own margin, BALL.dareBat3 (j3t's scratch dareBat3 made a real key; moved
      // from RUN to BALL in R2.3j3s, so it isn't copied into players' run inputs).
      if (H) { // the batter: careful at third, with any outs
        if (margin + g.rng.normal(0, clockErr(bt.run, CK.sure)) > clockAsk(nb, g.outs, CK.sure) + (nb === 3 ? H.care : 0)) { bTo = nb; continue; }
        break;
      }
      const dB = nb === 3 && B.dareBat3 !== undefined ? B.dareBat3 : B.dare;
      if (margin > dB * 0.5 && margin + g.rng.normal(0, bt.run.judge) > dB) bTo = nb; else break;
    }
    // The throw: to the runner with the closest play, if there is one.
    let target = null;
    for (let i = 2; i >= 0; i--) {
      const pl = plans[i];
      if (!pl) continue;
      const free = forced[i] ? i + 2 : i + 1;
      if (pl.to <= free && pl.to < 4) continue;
      const m = tBall(pl.to, false, i + 1) + B.tag - pl.at(pl.to);
      if (m < 0.4 && (!target || m < target.m)) target = { i: i, pl: pl, m: m };
    }
    const runners = [null, null, null];
    let outT = null, outIdx = -1, given = 0; // given: bases the batter takes only because the throw goes elsewhere
    // R2.3r2 (phase2-r23.md 6.3 item 1g, state.md 300): an outfielder misplays the ball or throws it away, with chance
    // ERR.adv x Hands. The batter and every runner take one base more than the play gave them (capped at home; the order
    // keeps, so no one passes a runner), any throw for an out goes astray, and the play keeps its code (a hit stays a hit).
    // Absent ERR.adv, no draw.
    const E = T().ERR;
    let err = null;
    const OH = E.onHit, hitTo = bTo;
    if (OH) { // step 7b2y3b: a misplay by who is on, or (with somebody on) a throw by the outs, both by the hit; one draw for the two
      if (OUTF[fd.pos] && bTo < 4) {
        const ends = plans.map((pl) => (pl ? pl.to : null)), on = ends.some((e) => e !== null), miss = OH.miss[bTo - 1][on ? 1 : 0] * fd.hands * (OH.missBall ? OH.missBall[bTo - 1][on ? 1 : 0][c.la < 10 ? 0 : c.la < 25 ? 1 : 2] : 1),
          toss = on ? OH.toss[bTo - 1][g.outs] * fd.hands * (OH.tossOn ? OH.tossOn[bTo - 1][g.outs][basesOn(ends)] : 1) : 0, u = g.rng.next();
        if (u < miss + toss) {
          const r = afterError(g, OH, u < miss ? 'miss' : 'toss', bTo, ends);
          err = errorOf(fd.pos, u < miss ? 'misplay' : 'throw', r);
          for (let i = 0; i < 3; i++) if (plans[i]) plans[i].to = r.ends[i];
          bTo = r.batter;
          target = null;
          S.event(readyFor(2, 0), 'error', { pos: fd.pos });
        }
      }
    } else if (E.adv && OUTF[fd.pos] && bTo < 4 && g.rng.chance(E.adv * fd.hands)) {
      err = { pos: fd.pos, bases: 1, adv: [], scored: [] };
      for (let i = 2; i >= 0; i--) {
        const pl = plans[i];
        if (!pl || pl.to >= 4) continue;
        if (pl.to === 3) err.scored.push(i + 1);
        err.adv.push(i + 1);
        pl.to++;
      }
      if (bTo === 3) err.scored.push(0);
      err.adv.push(0);
      bTo++;
      target = null;
      S.event(readyFor(2, 0), 'error', { pos: fd.pos });
    }
    if (target) {
      // What nobody could see before he went (BALL.clock.luck): the throw, the hop, the tag.
      const off = readyFor(target.pl.to, target.i + 1), tb0 = tBall(target.pl.to, false, target.i + 1), tb = CO && H.clean && CO.luck ? Math.max(off + 0.5, tb0 + g.rng.normal(0, CO.luck)) : tb0;
      S.ballAt(off, pp, 5);
      S.event(off, 'throw', { pos: fd.pos, base: target.pl.to });
      S.throwTo(tb, base(target.pl.to));
      coverAt(S, cover(D, target.pl.to, [fd.pos]), target.pl.to, tb + B.tag);
      if (!safeBy(g, target.m + (tb - tb0)) && g.outs < 3) { outIdx = target.i; outT = tb + B.tag; }
      // The batter takes an extra base on a throw home or to third, if it is open.
      if (target.pl.to >= 3 && bTo < 3) {
        const nb = bTo + 1;
        const blocked = plans.some((pl, j) => pl && j !== outIdx && pl.to === nb);
        // It isn't part of the hit: a single stays a single (the scoring rule, 521).
        if (!blocked && nb < target.pl.to && bAt(nb) < tb + 0.7) { bTo = nb; given = 1; }
      }
    } else {
      const off = readyFor(2, 0);
      S.ballAt(off, pp, 5);
      S.throwTo(off + throwTime(dist(pp, base(2)) * 0.7, fd.arm), lerp(pp, base(2), 0.7), 5);
    }
    let runsCount;
    for (let i = 2; i >= 0; i--) {
      const pl = plans[i];
      if (!pl) continue;
      runners[i] = i === outIdx ? 0 : pl.to;
      if (i === outIdx) {
        runTrack(S, pl.rn, pl.st.t, pl.at, pl.to - 1, { base: pl.to, t: outT }, pl.st.s, pl.st.v);
        S.event(outT, 'out', { id: pl.rn.id, base: pl.to, by: cover(D, target.pl.to, [fd.pos]).fd.pos });
      } else {
        runTrack(S, pl.rn, pl.st.t, pl.at, pl.to, null, pl.st.s, pl.st.v);
      }
    }
    if (outIdx >= 0 && g.outs + 1 === 3) {
      // A timing play: runs that crossed before the tag count.
      runsCount = plans.every((pl, j) => !pl || j === outIdx || pl.to !== 4 || pl.at(4) < outT);
    }
    runTrack(S, bt, bt.box, bAt, bTo, null);
    const code = ['', '1B', '2B', '3B', 'HR'][OH && err ? hitTo : err ? bTo - 1 : bTo - given]; // R2.3r2: the hit's code is the base it gave
    const extra = {};
    if (runsCount !== undefined) extra.runsCount = runsCount;
    if (err) extra.err = err;
    // An inside-the-park home run is still a home run, so every runner scores.
    return result(code, bb, fd, false, bTo, runners, extra);
  }

  // ---- Entry points ----

  const HITS_WORDS = ['pick', 'round', 'care', 'wait', 'front', 'see', 'clean', 'dear']; // BALL.clock.hits (step 7b2r5m): a missing one would play on as if nothing were wrong
  // BALL.two.pick (step 7b2q3): every word must be there, and `at` holds the pitcher and the first baseman only, [ask, spread] each; one of the two
  // left out asks what the others do. A missing or misspelled one would play on as if nothing were wrong.
  function pickWords(PK) {
    const bad = (k) => { throw new Error('BALL.two.pick: ' + k + ' is missing or not a number'); };
    for (const k of ['home', 'late', 'homeSd']) if (!Number.isFinite(PK[k])) bad(k);
    if (!PK.at || typeof PK.at !== 'object') bad('at');
    for (const pos in PK.at) {
      if (pos !== 'P' && pos !== '1B') throw new Error('BALL.two.pick: at holds P and 1B only, not ' + pos);
      if (!Array.isArray(PK.at[pos]) || !Number.isFinite(PK.at[pos][0]) || !Number.isFinite(PK.at[pos][1])) bad('at.' + pos);
    }
  }
  function inPlay(g, contact, steal) {
    const w = B3.pitch.who(g), D = defense(g, w.bats), B = T().BALL;
    if (B.two.pick) pickWords(B.two.pick);
    if (B.clock && B.clock.hits) for (const k of HITS_WORDS) if (!Number.isFinite(B.clock.hits[k])) throw new Error('BALL.clock.hits: ' + k + ' is missing (all eight words must be there)');
    if (contact.L === undefined) contact.L = w.bats === 'L'; // a contact made by hand (B3.pitch sets it)
    // Where each fielder happens to stand on this pitch (BALL.spot, feet each way): not every one stands on MLB's average spot.
    for (const pos in D) {
      const s = pos === 'C' ? 0 : OUTF[pos] ? B.spot.of : B.spot.inf;
      const y = B.spot.by && !OUTF[pos] && B.spot.by[!g.bases[1] && !g.bases[2] ? (g.bases[0] ? 'first' : 'empty') : 'other'][w.bats === 'L' ? 'L' : 'R'][pos];
      if (y && y.length === 3) { const z = spread(g), c = spread(g), u = ncdf(z), a = u < y[0][0] ? y[0] : y[1], q = u < y[0][0] ? u / y[0][0] : (u - y[0][0]) / (1 - y[0][0]); D[pos].at = around(D[pos].at, [1, 1], a[1] + a[3] * nq(q), a[2] + y[2] * c); }
      else if (y) D[pos].at = around(D[pos].at, y, spread(g), spread(g));
      else if (s && typeof s === 'object') D[pos].at = around(D[pos].at, s[pos] || s, spread(g), spread(g)); // [deep, across] (560)
      else if (s) D[pos].at = [D[pos].at[0] + s * spread(g), D[pos].at[1] + s * spread(g)];
    }
    const W = T().ERR.onHit;
    if (W) for (const k of ON_HIT) if (W[k] === undefined) throw new Error('ERR.onHit: ' + k + ' is missing (all six words must be there)');
    const S = new Script(D), off = offense(g, steal, g.pitch, contact), play = playOut(g, contact, D, off, flight(contact, g.park), S);
    if (W) infieldHitError(g, W, contact, play, D, off, S);
    play.script = S.done();
    // sp: the direction where the ball was fielded, as Savant has it (state.md 507); contact.sp stays the direction off the bat.
    if (!play.foul) play.sp = Math.round(S.dir * 10) / 10;
    return play;
  }
  // A spot moved by his own luck: two draws, one along the line from home, one across it, at sd [deep, across] feet.
  function around(at, sd, deep, across) {
    const m = len(at[0], at[1]), a = deep * sd[0] / m, b = across * sd[1] / m;
    return [at[0] * (1 + a) + at[1] * b, at[1] * (1 + a) - at[0] * b];
  }
  function ncdf(z) { const t = 1 / (1 + 0.2316419 * Math.abs(z)), d = 0.3989422804 * Math.exp(-z * z / 2) * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return z > 0 ? 1 - d : d; }
  function nq(p) { let a = -2.5, b = 2.5; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (ncdf(m) < p) a = m; else b = m; } return (a + b) / 2; }
  function spread(g) { return Math.max(-2.5, Math.min(2.5, g.rng.normal(0, 1))); }
  // A foul at t: the ball is dead and the runners go back. extra: { err: the fielder who dropped it }.
  function foulPlay(S, off, t, extra) {
    S.event(t, 'foul');
    for (let i = 0; i < 3; i++) if (off.runners[i]) S.runner(off.runners[i], pathPt(i + 1, off.runners[i].s0));
    return Object.assign({ foul: true }, extra);
  }
  function playOut(g, contact, D, off, path, S) {
    const B = T().BALL;
    const foul = (t) => {
      S.flight(path, t === null ? Infinity : t);
      return foulPlay(S, off, t === null ? 0 : t);
    };
    if (!path.fair && !path.short) {
      // A foul: caught in foul ground for an out, or dead.
      const best = path.land ? bestCatch(path, D) : null;
      if (best && best.margin > -0.3 && g.rng.chance(logistic((best.margin - B.catchAt) / B.catchSd))) return caughtBall(g, contact, path, D, off, S, best);
      return foul(path.land ? path.land.t : null);
    }
    if (path.hr) {
      // A leap at the wall can take one back.
      const rob = bestCatch(path, D);
      if (rob && rob.margin > 0 && path.pts[rob.k][4] > fenceOf(path, path.pts[rob.k]) - 6 && g.rng.chance(0.35)) return caughtBall(g, contact, path, D, off, S, rob);
      return homeRun(g, contact, path, D, off, S);
    }
    const low = contact.la < 25; // a grounder or a liner: hard ones may not be handled
    const inAir = !path.land || path.land.r > 40 || contact.la >= 10;
    const penalty = {};
    let airMargin = -Infinity;
    if (inAir) {
      const best = bestCatch(path, D);
      if (best) airMargin = best.margin;
      if (best && best.margin > -0.4) {
        const p = (best.margin >= 0.35 ? 1 : logistic((best.margin - B.catchAt) / B.catchSd)) * (OUTF[best.fd.pos] ? 1 - unsure(best, path) : 1);
        const missed = low ? hot(g, path, best.k, best.fd) : 0, bp = path.pts[best.k];
        if (missed === 1 && p > 0.5 && !inFair(bp[1], bp[2])) return foul(bp[0]); // touched over foul ground
        if (missed === 1 && p > 0.5 && B.misplay) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true });
        if (missed === 1 && p > 0.5) return knocked(g, contact, D, off, S, path, best.fd, best.k);
        if (missed !== 2 && g.rng.chance(p)) {
          const AIR = B.misplay && B.misplay.P && B.misplay.P.air;
          if (AIR && best.fd.pos === 'P' && contact.la < 10 && inFair(bp[1], bp[2]) && g.rng.chance(AIR)) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true, air: true });
          return caughtBall(g, contact, path, D, off, S, best);
        }
        penalty[best.fd.pos] = best.margin < 0 ? B.getUp : 0.3; // he dove or reached and missed
        if (path.wall) S.event(path.wall.t, 'wall');
      }
    }
    const ground = !path.land || path.land.r < 110 || contact.la < 10;
    if (ground) {
      let stop = infieldStop(g, path, D, undefined, contact.la);
      const out = (s) => s && path.short && !(path.fair && s.t >= path.decided) && !inFair(s.p[0], s.p[1]); // touched over foul ground, and not already fair
      if (out(stop)) return foul(Math.min(stop.t, path.decided));
      const missed = stop && !penalty[stop.fd.pos] ? hot(g, path, stop.k, stop.fd) : 0;
      if (missed === 1 && !B.misplay) return knocked(g, contact, D, off, S, path, stop.fd, stop.k);
      if (missed === 2) { const by = stop.fd.pos; penalty[by] = 1.5; stop = infieldStop(g, path, D, by, contact.la); } // whoever is behind may have it
      if (out(stop)) return foul(Math.min(stop.t, path.decided));
      if (stop && !penalty[stop.fd.pos]) return groundBall(g, contact, path, D, off, S, stop);
    }
    if (!path.fair) return foul(path.decided);
    if (path.land) S.event(path.land.t, 'land');
    let E = D; if (ground && B.way && B.way.one) { E = {}; for (const z in D) E[z] = OUTF[z] ? D[z] : after(D[z]); }
    const pen = ground && B.way && B.way.past ? Object.assign({}, penalty) : penalty; if (pen !== penalty) for (const z in D) if (!OUTF[z] && z !== 'P' && z !== 'C') pen[z] = (pen[z] || 0) + B.way.past;
    const got = firstToBall(path, E, pen, ground ? B.infield : 0);
    got.fd = D[got.fd.pos];
    return hit(g, contact, path, D, off, S, got, inAir && !ground, airMargin);
  }

  // STEAL.feet (step 7b2u4, state.md 662; a lever): a stealing runner's lead and jump, away from the average runner's, x feet.
  function stealStart(run) {
    const f = T().STEAL.feet, R = T().RUN;
    return f === null ? { lead: run.lead || 0, jump: run.jump } : { lead: R.lead + f * ((run.lead || 0) - R.lead), jump: R.jump + f * (run.jump - R.jump) };
  }

  // A steal: the runner's jump and speed against the delivery, the pitch's flight and the catcher's
  // release and arm (Arm plus Hands' quick release). margin is the ball's time (plus the tag) minus the
  // runner's, in seconds, for a pitch of `ms` flight time.
  // early (STEAL.try, step 7b2u6): seconds they are off sooner than their own usual jump on this pitch.
  function stealMargin(g, from, ms, seen, early) {
    const B = T().BALL, ST = T().STEAL;
    const rn = g.bases[from - 1];
    const run = g.teams[g.half].inp[rn.id].run;
    const D = defense(g, 'R');
    const c = D.C;
    const st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead - stealShort(g, from);
    const rt = (v) => stealRun(lead, v);
    const start = stealBegin(from, st) - (early || 0);
    // The battery adjusts to the runner (Session 20): it holds a fast runner close and quickens (a slide step), and pays a
    // slow one less mind, making up STEAL.adapt of his time against a runner at the placeholder Speed.
    const tFlat = start + rt(run.speed);
    const tRun = tFlat + ST.adapt * (start + rt(T().RUN.speed) - tFlat);
    const cv = cover(D, from + 1, ['C']);
    const tBall = Math.max(ST.delivery + stealHold(g) + ms / 1000 + c.xfer + throwTime(dist(c.at, base(from + 1)), seen ? c.armSeen : c.arm), cv.t);
    return tBall + B.tag - tRun + (ST.after ? ST.level[from - 1] : 0);
  }
  // Seconds from their lead to the next bag at v feet a second.
  function stealRun(lead, v) { const ST = T().STEAL, d = ST.path - lead; return ST.clock ? clockRun(d, v, 0, T().BALL.clock.tau) : runTime(d, v, 0); }
  // STEAL.adaptAt: seconds the battery's quicker delivery takes from a going runner by release (below 0: gives a slow one).
  function stealQuick(lead, v) { const ST = T().STEAL; return ST.adaptAt === null ? 0 : ST.adaptAt * ST.adapt * (stealRun(lead, T().RUN.speed) - stealRun(lead, v)); }
  // Seconds this pitcher's delivery takes beyond the middle one's (Hold; STEAL.hold): below 0 for a good Hold.
  function stealHold(g) { const H = T().STEAL.hold, F = g.teams[1 - g.half]; return H ? -H.sd * (F.inp[F.pitcher].pit.hold || 0) : 0; }
  // The middle runner's lead when they steal from base `from`.
  function stealShort(g, from) { const ST = T().STEAL, F = g.teams[1 - g.half]; return ST.leftLead && from === 1 && F.players[F.pitcher].throws === 'L' ? ST.leftLead : 0; }
  function stealLead(from) { const L = T().STEAL.lead; return L ? L[from - 1] : T().BALL.lead[from - 1]; }
  // When they break, seconds after the pitcher's first move: their jump; with STEAL.run, late enough that the middle jump runs `run` before release.
  function stealBegin(from, st) { const ST = T().STEAL; return ST.run ? ST.delivery - ST.run[from - 1] + st.jump - T().RUN.jump : st.jump; }
  // The part of this pitch's jump they know (g.stealJump: drawn by the game before each pitch they could go on).
  function stealKnown(g) { const Y = T().STEAL.try; return Y ? Y.sd * Math.sqrt(Y.seen) * (g.stealJump || 0) : 0; }
  // A handed start (STEAL.handed, g.handed): seconds they are off sooner than their usual jump, so that they are that far off the base at release.
  function handedEarly(g, from) {
    const ST = T().STEAL, run = g.teams[g.half].inp[g.bases[from - 1].id].run, st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead - stealShort(g, from);
    return clockRun(g.handed.feet - lead, run.speed, 0, T().BALL.clock.tau) - (ST.delivery + stealHold(g) - stealBegin(from, st) - stealQuick(lead, run.speed));
  }
  function handed(g, from) { return from === 1 && !!T().STEAL.handed && !!g.handed; }
  function below(z) { // a normal's share below z (Abramowitz and Stegun 26.2.17)
    const t = 1 / (1 + 0.2316419 * Math.abs(z)), q = Math.exp(-z * z / 2) * 0.3989422804 * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
    return z > 0 ? 1 - q : q;
  }

  function steal(g, from, pitch) {
    const B = T().BALL, ST = T().STEAL;
    const Y = ST.try, m = stealMargin(g, from, pitch ? pitch.ms : 400, false, handed(g, from) ? handedEarly(g, from) : Y ? stealKnown(g) + Y.sd * Math.sqrt(1 - Y.seen) * g.rng.normal(0, 1) : 0);
    if (handed(g, from) && g.handed.early) return true; // the catcher holds the ball
    if (ST.after) return m + g.rng.normal(0, ST.after[from - 1]) > 0;
    return g.rng.chance(logistic((m + g.rng.normal(0, ST.luck === null ? ST.sd : ST.luck)) / B.playSd));
  }

  // The chance a steal from `from` is safe, as the runner sees it before the pitch: an average pitch
  // from this pitcher (93% of his fastball's speed), with the play's noise folded in, and `err` seconds
  // (his own misjudgment) added to the margin. For the CPU's choice.
  function stealOdds(g, from, err) {
    const B = T().BALL, ST = T().STEAL;
    const p = g.teams[1 - g.half].inp[g.teams[1 - g.half].pitcher].pit;
    const m = stealMargin(g, from, B3.pitch.flightMs(p.velo * 0.93, p.ext), true, stealKnown(g)) + (err || 0) - (ST.leftCost && from === 1 && g.teams[1 - g.half].players[g.teams[1 - g.half].pitcher].throws === 'L' ? ST.leftCost : 0);
    if (ST.after) return below(m / Math.hypot(ST.after[from - 1], ST.try ? ST.try.sd * Math.sqrt(1 - ST.try.seen) : 0));
    const sd = ST.luck === null ? ST.sd : ST.luck;
    return logistic(m / Math.sqrt(B.playSd * B.playSd + (sd / 1.7) * (sd / 1.7)));
  }

  // A tag-up after a catch: the runner leaves when the ball is caught (or when he is back on the bag).
  // The throw comes from whoever has the ball once the catch play is over (meta.free).
  function tagTimes(g, play, from, seen) {
    const m = play.meta;
    const rn = g.bases[from - 1];
    const run = g.teams[g.half].inp[rn.id].run;
    const D = defense(g, 'R'), spots = play.script && play.script.fielders;
    if (spots) for (const pos in D) D[pos].at = spots[pos][0].slice(1); // where each stood on this play
    const free = m.free || { t: m.catchT, at: m.catchAt, pos: m.fielder };
    const fd = D[free.pos];
    const leave = Math.max(m.catchT, m.back[from - 1] || 0) + run.read * 0.5;
    const CK = T().BALL.clock, tRun = leave + (CK ? clockRun(90, run.speed, 0, CK.tau) : runTime(90, run.speed, 0));
    const cv = cover(D, from + 1, [m.fielder, free.pos]);
    // Milestone R, step 7b2r3 (BALL.catchTurn, state.md 551; off: false): the outfielder who caught it turns from his run to home by
    // BALL.pickTurn's own rule, as on a hit. The runner reads the same clock (seen changes the arm alone). Not to third: MLB's plays don't
    // show it there. Nor when somebody else has the ball by now.
    const B = T().BALL, PT = B.catchTurn && from === 3 && OUTF[free.pos] && free.pos === m.fielder ? B.pickTurn : null;
    // Step 7b2r5a (BALL.clock, state.md 575): on, in place of that, the outfielder who caught it turns to third as to home, and any
    // outfielder's throw to the plate leaves `home` later, sooner or later by how cleanly it was caught (cleanCatch). An infielder's throw has neither: no play of MLB's measured those (570h).
    const own = OUTF[free.pos] && free.pos === m.fielder;
    const tRel = CK ? free.t + fd.xfer + (own ? clockTurn(fd.at, free.at, base(from + 1), CK.turn) : 0) + (from === 3 && OUTF[free.pos] ? Math.max(-fd.xfer, CK.home + (m.clean || 0)) : 0) :
      free.t + fd.xfer + (PT ? PT.least + (PT.most - PT.least) * turnShare(fd.at, free.at, base(4), PT) : 0);
    const tBall = Math.max(tRel + throwTime(dist(free.at, base(from + 1)), seen ? fd.armSeen : fd.arm), cv.t);
    return { rn: rn, run: run, free: free, fd: fd, leave: leave, tRun: tRun, cv: cv, tRel: tRel, tBall: tBall };
  }

  // The chance a tag-up from `from` is safe, as the runner judges it: `err` seconds (his own error) added
  // to the margin. For the CPU's choice. It never draws: it may be asked any number of times. With BALL.clock.luck on (off; state.md 599) it
  // isn't a true chance: the race in tagup() has a draw this doesn't see, so good chances come out worse than it says and poor ones better.
  function tagupOdds(g, play, from, err) {
    const t = tagTimes(g, play, from, true);
    return logistic((t.tBall + T().BALL.tag - t.tRun + (err || 0)) / T().BALL.playSd);
  }

  // With BALL.clock on: what a runner on `from` asks before he tags up, { ask: seconds to spare, sd: his own error in judging them }. The
  // price goes by the outs after the catch (state.md 570); the game asks before it counts that out, so g.outs + 1.
  function tagupAsk(g, from, run) {
    const K = T().BALL.clock, L = K.behind;
    // The score habit (BALL.clock.behind, left out: off): far enough behind, late enough, he asks more before he tags for home.
    const far = L && from === 3 && g.inning >= L.from && g.score[1 - g.half] - g.score[g.half] >= L.by ? L.more : 0;
    return { ask: clockAsk(from + 1, g.outs + 1, K.sure) + (from === 2 ? K.third : K.plate || 0) + far, sd: clockErr(run, K.sure) };
  }

  // Step 7b2r5j (BALL.clock.clean, left out: off; state.md 589, 599). The game calls this once, before the runner on third is asked: how
  // cleanly the outfielder caught it, seconds on his throw home. One draw, kept with the play, that the asking and the race both read.
  function cleanCatch(g, play, from) {
    const K = T().BALL.clock, m = play.meta;
    if (K && K.clean && from === 3 && m && OUTF[(m.free || { pos: m.fielder }).pos]) m.clean = g.rng.normal(0, K.clean);
  }

  function tagup(g, play, from) {
    const B = T().BALL;
    const { rn, run, free, fd, leave, tRun, cv, tRel, tBall: ball } = tagTimes(g, play, from);
    // Step 7b2r5j (BALL.clock.luck, left out: off): what the runner couldn't see, the exchange, the throw, the hop and the tag, as one draw of
    // seconds on the ball's arrival. Only on an outfielder's throw to the plate, where MLB's plays measured it (589).
    const LK = B.clock && B.clock.luck, tBall = LK && from === 3 && OUTF[free.pos] ? Math.max(tRel + 0.5, cv.t, ball + g.rng.normal(0, LK)) : ball;
    const safe = safeBy(g, tBall + B.tag - tRun);
    // The script: the runner leaves the bag, the throw comes in, the cover man waits on the bag.
    const S = play.script;
    if (S) {
      const push = (track, t, p, z) => {
        const q = [r2(Math.max(t, track[track.length - 1][0])), r1(p[0]), r1(p[1])];
        if (z !== undefined) q.push(r1(z));
        track.push(q);
        if (q[0] > S.t) S.t = q[0];
      };
      const tr = S.runners.find((r) => r.id === rn.id);
      const end = safe ? tRun : tBall + B.tag;
      const p = safe ? base(from + 1) : pathPt(from, Math.min(88.5, B.clock ? clockDist(end - leave, run.speed, 0, B.clock.tau) : runDist(end - leave, run.speed, 0)));
      if (tr) {
        push(tr.path, leave, base(from));
        push(tr.path, end, p);
        tr.end = safe ? from + 1 : 0;
      }
      push(S.ball, tRel, free.at, 6);
      push(S.ball, tBall, base(from + 1), 4);
      const ft = S.fielders[cv.fd.pos];
      push(ft, cv.t, base(from + 1));
      push(ft, tBall + B.tag, base(from + 1));
      S.events.push({ t: r2(tRel), e: 'throw', pos: fd.pos, base: from + 1 });
      const ev = { t: r2(end), e: safe ? (from + 1 === 4 ? 'score' : 'safe') : 'out', id: rn.id, base: from + 1 };
      if (!safe) ev.by = cv.fd.pos;
      S.events.push(ev);
      S.events.sort((a, b) => a.t - b.t);
      S.t = r2(Math.max(S.t, end, tBall + B.tag));
    }
    return safe;
  }

  B3.ball = {
    inPlay: inPlay,
    steal: steal,
    stealOdds: stealOdds,
    tagup: tagup,
    goers: goers,
    tagupOdds: tagupOdds,
    tagupAsk: tagupAsk,
    cleanCatch: cleanCatch,
    clockRun: clockRun,
    flight: flight,
    hop: hop,
    runTime: runTime,
    boxTime: boxTime,
    mishitOf: mishitOf,
    throwTime: throwTime
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
