# 7b2r5e: the score habit's patch, on a copy of the game whose js/ has the clock's second try (7b2r5j). Works on a clean copy and on the recorders' copy.   python3 -I clock83.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
for a,b in [("    const K = T().BALL.clock;\n    return { ask: clockAsk(from + 1, g.outs + 1, K.sure) + (from === 2 ? K.third : K.plate || 0), sd:",
"    const K = T().BALL.clock, L = K.behind;\n    // The score habit (BALL.clock.behind, left out: off): far enough behind, late enough, he asks more before he tags for home.\n    const far = L && from === 3 && g.inning >= L.from && g.score[1 - g.half] - g.score[g.half] >= L.by ? L.more : 0;\n    return { ask: clockAsk(from + 1, g.outs + 1, K.sure) + (from === 2 ? K.third : K.plate || 0) + far, sd:")]:
    assert s.count(a)==1,s.count(a); s=s.replace(a,b)
open(p,'w').write(s)
