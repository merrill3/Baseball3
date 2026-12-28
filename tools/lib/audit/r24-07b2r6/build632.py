# 7b2r6 (632): scratch levers on a copy (copy75.sh, then build98.py), all absent: the game as it is, no draw moved.   python3 -I build632.py COPY
#   clock.hits.air: { sure, luck, cut, by } the runner on first going to third on a hit in the air under two out: his error, what nobody could see on the throw at him, the most seconds to spare a throw is made at.
#   clock.luck3, clock.clean3: a tag-up to third has the two lucks a tag-up home has.   clock.one3: more asked there with one out.   clock.legs: more asked by a tag-up for home (and legs3 for third) a ft/s over 27.5
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("    const plans = [];\n    let aheadEnd = 5;","    const AIR = H && H.air && inAir && !twoOut ? H.air : null, airAt = (rn, nb) => (AIR && rn.from === 1 && nb === 3 ? AIR : null);\n    const plans = [];\n    let aheadEnd = 5;")
put("g.rng.normal(0, H ? clockErr(rn.run, CK.sure) : rn.run.judge)","g.rng.normal(0, H ? clockErr(rn.run, airAt(rn, nb) && AIR.sure !== undefined ? AIR.sure : CK.sure) : rn.run.judge)")
put("(H ? askOf(rn, nb) : dareFor(nb, g.outs))) to = nb","(H ? askOf(rn, nb) + (airAt(rn, nb) ? AIR.by || 0 : 0) : dareFor(nb, g.outs))) to = nb")
put("      if (m < 0.4 && (!target","      const cut = pl.to === 3 && airAt(pl.rn, 3) && AIR.cut !== undefined ? AIR.cut : 0.4;\n      if (m < cut && (!target")
put("tb0 + g.rng.normal(0, CO.luck))","tb0 + g.rng.normal(0, target.pl.to === 3 && airAt(target.pl.rn, 3) && AIR.luck !== undefined ? AIR.luck : CO.luck))")
put("(from === 3 && OUTF[free.pos] ? Math.max(-fd.xfer, CK.home + (m.clean || 0)) : 0)","(from === 3 && OUTF[free.pos] ? Math.max(-fd.xfer, CK.home + (m.clean || 0)) : from === 2 && OUTF[free.pos] ? Math.max(-fd.xfer, m.clean3 || 0) : 0)")
put("(from === 2 ? K.third : K.plate || 0) + far,","(from === 2 ? K.third + (g.outs === 1 ? K.one3 || 0 : 0) + (K.legs3 || 0) * (run.speed - 27.5) : (K.plate || 0) + (K.legs || 0) * (run.speed - 27.5)) + far,")
put("OUTF[(m.free || { pos: m.fielder }).pos]) m.clean = g.rng.normal(0, K.clean);","OUTF[(m.free || { pos: m.fielder }).pos]) m.clean = g.rng.normal(0, K.clean);\n    if (K && K.clean3 && from === 2 && m && OUTF[(m.free || { pos: m.fielder }).pos]) m.clean3 = g.rng.normal(0, K.clean3);")
put("const LK = B.clock && B.clock.luck, tBall = LK && from === 3 &&","const LK = B.clock && (from === 3 ? B.clock.luck : B.clock.luck3), tBall = LK && from >= 2 &&")
open(p,'w').write(s)
