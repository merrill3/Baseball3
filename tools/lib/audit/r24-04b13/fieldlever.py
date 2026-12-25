# The field's levers in a copy made by ../r24-04b9j/ball/copy.sh (never in js/ here).   python3 fieldlever.py COPY        Off until set, and a copy with them unset plays as before.
#   BALL.upFast { ref, pow }: a bounce keeps bounceUp x (ref / downward speed) ^ pow of a downward speed over ref ft/s (a harder blow gives back a smaller share)
#   BALL.jump { of, inf }: every fielder's reaction time on every ball differs by a draw of this many seconds (one SD, drawn ball by ball, at most 2.5 SDs); of: outfielders, inf: the rest
#   BALL.spot { of, inf }: every fielder starts this many feet (one SD each way, drawn ball by ball, at most 2.5 SDs) from the usual spot (not the catcher)
#   BALL.own { inf, of, gb, air }: fielders shade toward this hitter's own spray: by `inf` (infielders, on the ground) and `of` (outfielders, in the air) of its difference from the hitter's side, in degrees.
#      The difference is g.ownDeg [ground, air] when given (toss.js, from MLB's hitters), else gb / air degrees a unit of the hitter's Swing Path (what our hitters differ by)
#   BALL.jumpReach { reach, from }: an infielder leaps for a ball in the air: up to `reach` ft for BALL.reach, on a ball `from` ft or more from home
#   BALL.lineSample: seconds between looks at the path (BALL.sample) of a ball launched under 25 degrees
#   Also: BIP=file writes every ball in play (BIPREC's fields, float32) as the process ends; it only reads.
import sys
p = sys.argv[1] + '/js/core/ball.js'; j = open(p).read()
def ed(a, b, n=1):
    global j; assert j.count(a) == n, (j.count(a), a); j = j.replace(a, b)
ed('vh = -vh * B.bounceUp; vr *= kept;', 'vh = -vh * B.bounceUp * (B.upFast && -vh > B.upFast.ref ? Math.pow(B.upFast.ref / -vh, B.upFast.pow) : 1); vr *= kept;')
ed('const dt = B.dt, every = B.sample;', 'const dt = B.dt, every = B.lineSample && c.la < 25 ? B.lineSample : B.sample;')
ed('    const D = defense(g, w.bats);\n    const off = offense(g, steal, pitch, contact);', '''    const D = defense(g, w.bats);
    if (B.jump) for (const k in D) { const s = OUTF[k] ? B.jump.of : B.jump.inf; if (s) D[k].react += s * Math.max(-2.5, Math.min(2.5, g.rng.normal(0, 1))); }
    if (B.spot) for (const k in D) { const s = k === 'C' ? 0 : OUTF[k] ? B.spot.of : B.spot.inf; if (s) { const c = (x) => Math.max(-2.5, Math.min(2.5, x)); D[k].at = [D[k].at[0] + s * c(g.rng.normal(0, 1)), D[k].at[1] + s * c(g.rng.normal(0, 1))]; } }
    const off = offense(g, steal, pitch, contact);''')
ed('? B.wallReach : B.reach;', '? B.wallReach : B.jumpReach && !OUTF[pos] && pos !== \'C\' && r >= B.jumpReach.from ? B.jumpReach.reach : B.reach;')
ed("      if (pos !== 'P' && pos !== 'C') {\n        const d = (B3", '''      if (pos !== 'P' && pos !== 'C') {
        const W = T().BALL.own, o = OUTF[pos] ? 1 : 0, own = !W ? 0 : (o ? W.of : W.inf) * (g.ownDeg ? g.ownDeg[o] : (o ? W.air : W.gb) * (B3.pitch.who(g).b.bat.swingPath || 0));
        const d = own * pull + (B3''')
# the recorder
ed('  function inPlay(g, contact, steal) {', '''  const REC = root.__bip || null;
  let TR = [0, 0, 0, 0, 0];
  const CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
  // speed, launch, direction, pull, left-handed batter, result (CODE), fielder (PO), landing feet, hang, runners (bits), outs, when picked up, when the ball is at first, when the batter is, dive, feet from home where picked up, the best fielder's seconds to spare in the air
  function inPlay(g, contact, steal) {
    TR = [0, 0, 0, 0, 0]; const on = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), outs = g.outs, p = inPlay0(g, contact, steal);
    if (REC && !p.foul) { const f = flight(contact, g.park); REC.push(contact.ev, contact.la, contact.sp, contact.pull === undefined ? NaN : contact.pull, B3.pitch.who(g).bats === 'L' ? 1 : 0, CODE.indexOf(p.code), PO.indexOf(p.fielder), f.land ? f.land.r : f.hr ? 999 : 0, f.land ? f.land.t : 0, on, outs, ...TR, B3.__am === undefined ? NaN : B3.__am); }
    return p;
  }
  function inPlay0(g, contact, steal) {''')
ed('      if (best) airMargin = best.margin;', '      if (best) airMargin = best.margin; if (REC) B3.__am = airMargin;')
ed('    const penalty = {};\n    let airMargin = -Infinity;', '    const penalty = {};\n    let airMargin = -Infinity; if (REC) B3.__am = -9;')
ed('    const first = { i: -1, b: 1, rn: bt, tBall: t1, margin: tb - t1, force: true };', '    const first = { i: -1, b: 1, rn: bt, tBall: t1, margin: tb - t1, force: true }; TR = [T0, t1, tb, stop.dive ? 1 : 0, len(P0[0], P0[1])];')
ed("    S.event(tp, 'field', { pos: fd.pos });\n    if (path.wall", "    S.event(tp, 'field', { pos: fd.pos }); TR = [tp, 0, 0, 0, len(pp[0], pp[1])];\n    if (path.wall")
open(p, 'w').write(j); t = sys.argv[1] + '/js/core/tune.js'; s = open(t).read(); a = '    backstop: 55       //'; assert s.count(a) == 1; open(t, 'w').write(s.replace(a, '    upFast: null, jump: null, spot: null, own: null, jumpReach: null, lineSample: null,\n' + a))

q = sys.argv[1] + '/tools/lib/load.js'; l = open(q).read(); a = 'const ctx = vm.createContext({ console });'; assert l.count(a) == 1
open(q, 'w').write(l.replace(a, a + "\n  if (process.env.BIP) { if (!globalThis.__bip) { globalThis.__bip = []; process.on('exit', () => fs.writeFileSync(process.env.BIP, Buffer.from(Float32Array.from(globalThis.__bip).buffer))); } ctx.__bip = globalThis.__bip; }"))
