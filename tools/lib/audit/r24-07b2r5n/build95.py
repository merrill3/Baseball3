# 7b2r5n: the runner on first going to third on a single: hits.loose, hits.tight. On a copy that has build87.py. Absent: as it was.   python3 -I build95.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
a="    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + "; assert s.count(a)==1
s=s.replace(a,"    // From first to third he asks less on a ball in the air under two out, more on any other.\n    const third1 = !H ? 0 : inAir && g.outs < 2 ? -(H.loose || 0) : H.tight || 0;\n    const askOf = (rn, nb) => (nb === 3 && rn.from === 1 ? third1 : 0) + clockAsk(nb, g.outs, CK.sure) + "); open(p,'w').write(s)
