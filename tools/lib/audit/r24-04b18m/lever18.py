# 4b18's trial levers on 4b15m's copy, off until set (state.md 507).   python3 lever18.py COPY      (after r24-04b15m/lever15.py)
#   BALL.bend { w, at, hop }: the sideways curve. The ball's heading turns by lift x q / sqrt(1 + q^2) for each foot flown (BALL.lift is the most any spin gives), q = (degrees toward the pull side - at) / w: a hook past `at`, a slice short of it. hop: the share that goes on between bounces (0). tilt 1: one spin, so its upright share lifts and its sideways share bends. drag: how much more a ball with all its spin sideways drags.
#     With W: the spin comes from the contact (spin18.py) and liftFull, sliceLift, hookLift, hookFrom, hookTo and spinSd rest: { W, u0, at, k, a, drag, sd, hop }. under = launch - u0 - a x (launch less the off-centre part - 9), cut = k x (degrees to the pull side - at), sd: random degrees of each.
#   BALL.lines true: fair and foul by the rules, from the ball's own place. Set SWING.foulLine 90 with it, or low balls are called at the bat.
#   BALL.corner: null, or the degrees the corner outfielders stand from the middle (before the shade). BALL.shade2: null, or the outfield's shade.
#   BALL.spots: null, or { R: { LF: [feet, degrees toward right field], .. }, L: {..} } (spots.json, mlbspots.py): where a fielder stands, by batter's side, in place of data.js's spot and shade. Set BALL.ofDeep 0 and BALL.ofIn 2 with it.
#   BALL.infLate (a probe): seconds later that infielders start.
#   BALL.unbend true (a test only): the ball is sent off so that it comes down in the direction the bat gave it (the same place, another heading).
#   BALL.fielded true: after the play contact.sp and pull are where the ball was fielded, as Savant has it; lsp keeps the direction off the bat.
import sys
C=sys.argv[1]; p=f'{C}/js/core/ball.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("  function flight(c, park) {\n    const B = T().BALL;","""  function inFair(x, y) { return Math.abs(x) <= y + 0.17; } // a ball any part of which is over the line is fair (its radius .12 ft, off to the side)
  function pastBase(x, y) { return (y + Math.abs(x)) / Math.SQRT2 >= 90; }
  function dirOf(x, y) { return Math.atan2(x, y) / D2R; }
  function fenceOf(path, p) { return path.two ? B3.data.fenceAt(dirOf(p[1], p[2]), path.park) : path.fence; }
  // The ball's flight with its sideways curve and the real lines (4b18): as flight() below, but the ball has a place and a heading.
  // fair: how it ends if nobody touches it. short: it came down short of the bases, so it is decided at `decided` (as it passes the base, or where it stops).
  function flight2(c, park) {
    const B = T().BALL, V = B.bend;
    if (V && B.unbend && !c.unbent) { // three steps of the same correction
      let s = c.sp; const cp = (x) => Object.assign({}, c, { unbent: true, sp: x, pull: c.sp === 0 ? 0 : c.pull * x / c.sp });
      for (let i = 0; i < 7; i++) { const f = flight2(cp(s), park), e = f.hr ? [f.hr.x, f.hr.y] : f.land ? [f.land.x, f.land.y] : null; if (!e || e[1] <= 0) return flight2(cp(c.sp), park); s += 0.62 * (c.sp - dirOf(e[0], e[1])); }
      return flight2(cp(s), park);
    }
    const v = c.ev * MPH, la = c.la * D2R; let psi = c.sp * D2R, sn = Math.sin(psi), cs = Math.cos(psi), x = 0, y = 0;
    const air = (park ? airOf(park) : 1) * (1 + (B.airSd || 0) * (c.airZ || 0)), spin = Math.max(0, 1 + (B.spinSd || 0) * (c.spinZ || 0));
    const side = c.pull !== undefined ? c.pull : -(c.slice || 0);
    const back = Math.min(1, c.la / B.liftFull) * Math.max(0, 1 - B.sliceLift * Math.max(0, -side)) * (B.steepLoss && c.la > B.steepLoss.from ? 1 : 1);
    const hook = (B.hookLift || 0) * Math.max(0, side + B.hookFrom) * Math.max(0, 1 - c.la / B.hookTo);
    const q = V ? (side - V.at) / V.w : 0, share = q / Math.sqrt(1 + q * q); let turn = (c.L ? 1 : -1) * B.lift * air * spin * share;
    let lift = c.la > 0 ? B.lift * air * spin * (back - hook) * (V && V.tilt ? Math.sqrt(1 - share * share) : 1) : 0, more = 1 + ((V && V.drag) || 0) * Math.abs(share);
    if (V && V.W) { // the spin the contact gave (spin18.py)
      const u = c.la - V.u0 - V.a * ((c.aa === undefined ? 4 + 0.3 * c.la : c.aa) - 9) + (V.sd || 0) * (c.spinZ || 0), z = V.k * (side - V.at + (V.sd || 0) * (c.cutZ || 0)), S = Math.sqrt(u * u + z * z), g = Math.sqrt(S * S + V.W * V.W);
      lift = c.la > 0 ? B.lift * air * u / g : 0; turn = (c.L ? 1 : -1) * B.lift * air * z / g; more = 1 + V.drag * S / g;
    }
    let vr = v * Math.cos(la), vh = v * Math.sin(la), h = B.startHeight, t = 0;
    let fair = B.lines ? null : Math.abs(c.sp) <= 45, short = false, decided = null, land = null, hr = null, wall = null, stop = null, dead = false;
    const pts = [[0, 0, 0, h, 0]], dt = B.dt, every = B.lineSample && c.la < 25 ? B.lineSample : B.sample; let next = every;
    const keep = () => pts.push([t, x, y, h, len(x, y)]), rule = () => { if (fair === null && land && pastBase(x, y)) { fair = inFair(x, y); decided = t; if (!fair) dead = true; } };
    const sideWall = () => land && fair && !inFair(x, y) && (Math.abs(x) - y) / Math.SQRT2 > B.foulRoom; // the stands beside the line
    while (t < B.maxTime) {
      const s = Math.sqrt(vr * vr + vh * vh), up = land ? 0 : lift, base = B.drag * air * (B.live === undefined ? 1 : B.live), drag = land ? (V && V.W ? base * more : base) : base * more * Math.pow(B.dragRef / Math.max(s, 20), B.dragPow);
      vr += (-drag * s * vr - up * s * vh) * dt; vh += (-drag * s * vh + up * s * vr - G) * dt;
      if (!wall && (!land || (V && V.hop))) { psi += turn * (land ? V.hop : 1) * s * dt; sn = Math.sin(psi); cs = Math.cos(psi); }
      x += vr * sn * dt; y += vr * cs * dt; h += vh * dt; t += dt;
      if (!hr && !wall && y > 0 && (fair || (fair === null && inFair(x, y)))) {
        const r = len(x, y), dg = r > B.fenceNear ? dirOf(x, y) : 0, fence = r > B.fenceNear ? B3.data.fenceAt(dg, park) : Infinity; // no fence is nearer
        if (r >= fence) {
          if (h > B3.data.wallAt(dg, park) && !land) { hr = { t: t, h: h, x: x, y: y }; fair = true; decided = t; }
          else { if (fair === null) { fair = true; decided = t; } wall = { t: t, h: h }; x *= fence / r; y *= fence / r; vr = -Math.abs(vr) * B.wallBack; vh = Math.min(vh, 0); }
        }
      }
      if (!wall && sideWall()) { wall = { t: t, h: h }; vr = -Math.abs(vr) * B.wallBack; vh = Math.min(vh, 0); }
      if (h <= 0) {
        h = 0; const first = !land, r = len(x, y);
        if (!land) {
          land = { t: t, r: r, x: x, y: y };
          if (y < 0) { fair = false; dead = true; } else if (fair === null) { if (pastBase(x, y)) { fair = inFair(x, y); decided = t; } else short = true; }
        }
        if (hr || fair === false) { keep(); dead = true; break; }
        const floor = first && B.grassOn !== undefined && c.la >= 10 && r >= B.grassFrom ? B.grassOn : B.bounceOn;
        const kept = Math.max(floor, 1 - B.bounceFric * (1 + B.bounceUp) * Math.abs(vh) / Math.max(1, Math.abs(vr)));
        vh = -vh * B.bounceUp * (B.upFast && -vh > B.upFast.ref ? Math.pow(B.upFast.ref / -vh, B.upFast.pow) : 1); vr *= kept;
        if (vh < B.rolling) break;
      }
      rule(); if (dead) { keep(); break; }
      if (t >= next - 1e-9) { keep(); next += every; }
    }
    if (!dead && !hr) {
      const a = B.rollDecel, v0 = Math.abs(vr), sg = vr < 0 ? -1 : 1, x0 = x, y0 = y, t0 = t, tStop = v0 / a, sx = sg * Math.sin(psi), sy = sg * Math.cos(psi);
      const put = (u) => { const d = v0 * u - a * u * u / 2; x = x0 + d * sx; y = y0 + d * sy; t = t0 + u; }, hits = () => (y > 0 && len(x, y) > B.fenceNear && len(x, y) > B3.data.fenceAt(dirOf(x, y), park) + 1e-6) || sideWall();
      h = 0; let u = 0, done = false;
      while (!done) {
        const lastU = u; u = Math.min(tStop, next - t0); done = u >= tStop - 1e-9; put(u);
        if (!wall && hits()) { let lo = lastU, hi = u; for (let k = 0; k < 12; k++) { const m = (lo + hi) / 2; put(m); if (hits()) hi = m; else lo = m; } put(lo); wall = { t: t, h: 0 }; done = true; }
        rule(); if (dead) done = true;
        if (!done) { keep(); next += every; }
      }
      if (fair === null) { fair = inFair(x, y); decided = t; }
      if (!dead) stop = { t: t, r: len(x, y) };
      keep();
    }
    return { two: true, park: park, pts: pts, land: land, hr: hr, wall: wall, stop: stop, fair: !!fair, short: short, decided: decided, fence: B3.data.fenceAt(c.sp, park), every: every, v: v };
  }

  function flight(c, park) {
    const B = T().BALL; if (B.bend || B.lines) return flight2(c, park);""")
ed("path.fair && r > path.fence - 6 ? B.wallReach","path.fair && r > fenceOf(path, p) - 6 ? B.wallReach")
ed("        if (path.fair && r > path.fence + 1) continue; // over the wall\n        if (foul && !foulCatchable(p[1], p[2])) continue;","        if ((path.two ? inFair(p[1], p[2]) : path.fair) && r > fenceOf(path, p) + 1) continue; // over the wall\n        if ((foul || path.two) && !foulCatchable(p[1], p[2])) continue;")
ed("path.pts[rob.k][4] > path.fence - 6","path.pts[rob.k][4] > fenceOf(path, path.pts[rob.k]) - 6")
ed("const fd = c.sp < -15 ? D.LF : c.sp > 15 ? D.RF : D.CF;","FX = path.two ? dirOf(path.hr.x, path.hr.y) : c.sp; const fd = FX < -15 ? D.LF : FX > 15 ? D.RF : D.CF;")
ed("!forced[1] && c.sp < B.frontSp)","!forced[1] && FX < B.frontSp)")
ed("    const tc = p[0], at = [p[1], p[2]];","    const tc = p[0], at = [p[1], p[2]]; FX = dirOf(at[0], at[1]);")
ed("    const fd = stop.fd, T0 = stop.t, P0 = stop.p;","    const fd = stop.fd, T0 = stop.t, P0 = stop.p; FX = dirOf(P0[0], P0[1]);")
ed("    const fd = got.fd, tp = got.t, pp = got.p;","    const fd = got.fd, tp = got.t, pp = got.p; FX = dirOf(pp[0], pp[1]);")
ed("  let TR = [0, 0, 0, 0, 0];","  let TR = [0, 0, 0, 0, 0], FX = 0; // FX: the direction where the ball was fielded")
ed("    const path = flight(contact, g.park);\n    const S = new Script(D);\n    if (!path.fair) {","    contact.L = w.bats === 'L'; const path = flight(contact, g.park);\n    const S = new Script(D), foulOff = () => { S.flight(path, path.decided || Infinity); S.event(path.decided || 0, 'foul'); for (let i = 0; i < 3; i++) if (off.runners[i]) S.runner(off.runners[i], pathPt(i + 1, off.runners[i].s0)); return { foul: true, script: S.done() }; };\n    if (!path.fair && !path.short) {")
ed("      if (stop && !penalty[stop.fd.pos]) {","      if (stop && path.short && !(stop.t >= path.decided) && !inFair(stop.p[0], stop.p[1])) return foulOff(); // touched over foul ground before it was decided\n      if (stop && !penalty[stop.fd.pos]) {")
ed("    if (path.land) S.event(path.land.t, 'land');\n    const got","    if (!path.fair) return foulOff();\n    if (path.land) S.event(path.land.t, 'land');\n    const got")
ed("    if (REC && !p.foul) { const f = flight(contact, g.park); REC.push(contact.ev, contact.la, contact.sp, contact.pull === undefined ? NaN : contact.pull,","    const own = T().BALL.fielded && !p.foul; if (REC && !p.foul) { const f = flight(contact, g.park); REC.push(contact.ev, contact.la, own ? FX : contact.sp, own ? (contact.L ? FX : -FX) : contact.pull === undefined ? NaN : contact.pull,")
ed("B3.__am === undefined ? NaN : B3.__am); }\n    return p;","B3.__am === undefined ? NaN : B3.__am); }\n    B3.fx18 = FX; if (own) { contact.lsp = contact.sp; contact.sp = Math.round(FX * 10) / 10; contact.pull = contact.L ? contact.sp : -contact.sp; }\n    return p;")
ed("        const d = own * pull +","        const cr = pos === 'LF' || pos === 'RF' ? T().BALL.corner : null; if (cr) at = B3.data.polar(len(at[0], at[1]), pos === 'LF' ? -cr : cr);\n        const d = own * pull +")
ed("(B3.data.OUTFIELD.indexOf(pos) >= 0 ? F.shade.outfield : F.shade.infield) * pull;\n        let r","(B3.data.OUTFIELD.indexOf(pos) >= 0 ? (T().BALL.shade2 !== null && T().BALL.shade2 !== undefined ? T().BALL.shade2 : F.shade.outfield) : F.shade.infield) * pull;\n        let r")
ed("        if (B3.data.OUTFIELD.indexOf(pos) >= 0 && T().BALL.ofDeep) r +=","        const sp = T().BALL.spots && T().BALL.spots[bats === 'L' ? 'L' : 'R'][pos]; if (sp) { r = sp[0]; a = sp[1] + own * pull; }\n        if (B3.data.OUTFIELD.indexOf(pos) >= 0 && T().BALL.ofDeep) r +=")
ed("        react: (isNum(inp.fld.react)","        react: (pos !== 'P' && pos !== 'C' && B3.data.OUTFIELD.indexOf(pos) < 0 ? T().BALL.infLate || 0 : 0) + (isNum(inp.fld.react)")
ed("        const a = Math.atan2(at[0], at[1]) / D2R + d;","        let a = Math.atan2(at[0], at[1]) / D2R + d;")
j=j.replace(" * (B.steepLoss && c.la > B.steepLoss.from ? 1 : 1)","")
open(p,'w').write(j); t0=f'{C}/js/core/pitch.js'; u=open(t0).read(); a='airZ: g.airZ || 0 };'; assert u.count(a)==1; open(t0,'w').write(u.replace(a,'airZ: g.airZ || 0 };\n    if (T().BALL.bend && T().BALL.bend.W) { out.contact.aa = Math.round((la - lift) * 10) / 10; out.contact.cutZ = Math.round(r.normal(0, 1) * 1000) / 1000; }')); t=f'{C}/js/core/tune.js'; s=open(t).read(); a="    dt: 0.02,          // integration step"; assert s.count(a)==1; open(t,'w').write(s.replace(a,"    bend: null, lines: false, corner: null, shade2: null, unbend: false, spots: null, infLate: 0, fenceNear: 270, fielded: false, // 4b18\n"+a))
