# 7b2r5h: the second try's patch, on a copy of the game whose js/ already has BALL.clock (7b2r5a). Works on a clean copy and on the recorders' copy.   python3 -I clock78.py COPY
import sys; C=sys.argv[1]
def put(f,L):
    p=C+'/js/core/'+f; s=open(p).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
put('ball.js',[
 # 1. what he and the fielder both see at the catch: into the throw's start, so the asking and the race read the same one
 ("(own ? clockTurn(fd.at, free.at, base(from + 1), CK.turn) : 0) + (from === 3 && OUTF[free.pos] ? CK.home : 0) :","(own ? clockTurn(fd.at, free.at, base(from + 1), CK.turn) : 0) + (from === 3 && OUTF[free.pos] ? Math.max(-fd.xfer, CK.home + (m.clean || 0)) : 0) :"),
 # 2. what nobody can see before he goes: into the race alone
 ("    const { rn, run, free, fd, leave, tRun, cv, tRel, tBall } = tagTimes(g, play, from);\n","    const { rn, run, free, fd, leave, tRun, cv, tRel, tBall: ball } = tagTimes(g, play, from);\n    // What the runner couldn't see: the exchange, the throw, the hop, the tag as one draw (an outfielder's throw to the plate).\n    const LK = B.clock && B.clock.luck, tBall = LK && from === 3 && OUTF[free.pos] ? Math.max(tRel + 0.5, cv.t, ball + g.rng.normal(0, LK)) : ball;\n"),
 # 3. what he asks
 ("+ (from === 2 ? K.third : 0), sd:","+ (from === 2 ? K.third : K.plate || 0), sd:"),
 # 4. the draw at the catch
 ("  function tagup(g, play, from) {\n","  // Before the runner on third is asked: how cleanly the outfielder caught it, seconds on his throw home, one draw both of them know.\n  function cleanCatch(g, play, from) {\n    const K = T().BALL.clock, m = play.meta;\n    if (K && K.clean && from === 3 && m && OUTF[(m.free || { pos: m.fielder }).pos]) m.clean = g.rng.normal(0, K.clean);\n  }\n\n  function tagup(g, play, from) {\n"),
 ("    tagupAsk: tagupAsk,","    tagupAsk: tagupAsk,\n    cleanCatch: cleanCatch,")])
s=open(C+'/js/core/game.js').read(); a="        g.pending = { kind: 'tagup', side: g.half, runner: g.bases[lead].id, from: lead + 1,"; assert s.count(a)==1; open(C+'/js/core/game.js','w').write(s.replace(a,"        B3.ball.cleanCatch(g, play, lead + 1);\n"+a))
