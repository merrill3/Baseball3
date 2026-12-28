# 7b2r5b: the candidate, on a copy that has hits84.py. hits.clean absent: b8 as it was.   python3 -I hits85.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
A=[
("    const readyFor = (b, who) => (CO ? tp + fd.xfer + H.pick + clockTurn(","    // How cleanly he picked it up: one draw a ball, which every runner and the batter see. He can't throw before he has it.\n    const clean = CO && H.clean ? g.rng.normal(0, H.clean) : 0;\n    const readyFor = (b, who) => (CO ? tp + Math.max(0, fd.xfer + H.pick + clean) + clockTurn("),
("    const sdOf = (rn, nb) => (g.outs < 2","    const sdOf = (rn, nb) => (H.unsure && (g.outs < 2"),
("nb - rn.from === 3 ? H.unsure : CK.sure);","nb - rn.from === 3) ? H.unsure : CK.sure);"),
("        const sd = nb === 3 ? H.unsure : CK.sure;","        const sd = nb === 3 && H.unsure ? H.unsure : CK.sure;"),
("      const tb = tBall(target.pl.to, false, target.i + 1), off = readyFor(target.pl.to, target.i + 1);","      // What nobody could see before he went (BALL.clock.luck): the throw, the hop, the tag.\n      const off = readyFor(target.pl.to, target.i + 1), tb0 = tBall(target.pl.to, false, target.i + 1), tb = CO && H.clean && CO.luck ? Math.max(off + 0.5, tb0 + g.rng.normal(0, CO.luck)) : tb0;"),
("      if (!safeBy(g, target.m) && g.outs < 3) { outIdx","      if (!safeBy(g, target.m + (tb - tb0)) && g.outs < 3) { outIdx"),
]
for a,b in A: assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
open(p,'w').write(s)
