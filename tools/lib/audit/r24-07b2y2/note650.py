# 7b2y2: on the recording COPY: 645's notes (its own lines, without its copying) and one more, a ball knocked down. Draws nothing.   python3 -I note650.py COPY
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]+'/js/core/ball.js'; t=open(p).read(); src=open(H+'/../r24-07b2y/build645.py').read()
exec(src[src.index('def put'):src.index("open(p,'w')")],globals())
put("    const play = errorPlay(g, c, D, off, S, fd, p[0] + 1, at, bbType(c.la), 1, true);\n","    "+N+"{ k: 'k', pos: fd.pos, id: fd.id, hands: fd.hands, t: p[0], p: at, st: fd.at });\n    const play = errorPlay(g, c, D, off, S, fd, p[0] + 1, at, bbType(c.la), 1, true);\n")
open(p,'w').write(t)
# and whether a runner already going from second is looked at by BALL.second's rule (the owed read)
t=open(p).read(); put("          return g.rng.chance(look) ? N.ask + N.sd * g.rng.normal(0, 1) : Infinity;","          const lk = g.rng.chance(look); if (B3.note645 && o.rn.going) B3.note645.lk = lk ? 1 : 0;\n          return lk ? N.ask + N.sd * g.rng.normal(0, 1) : Infinity;"); open(p,'w').write(t)
