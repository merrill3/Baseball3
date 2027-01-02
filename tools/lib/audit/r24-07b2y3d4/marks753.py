# 7b2y3d4 (753): more marks in the recorder copy c740 (never in the repository's js/), after guard747.py's: each error draw's chance squared; the ending drawn; each made steal's chance. No draw added.   python3 marks753.py COPY
import sys; C=sys.argv[1]+'/js/core/'
def rep(f,a,b):
    t=open(C+f).read(); assert t.count(a)==1,(f,t.count(a),a[:70]); open(C+f,'w').write(t.replace(a,b))
assert 'B3.REC' not in open(C+'ball.js').read()
rep('ball.js',"z[1] += Math.min(1, Math.max(0, p)); if (r)","z[1] += Math.min(1, Math.max(0, p)); if (B3.GQ) B3.GQ[k] = (B3.GQ[k] || 0) + Math.pow(Math.min(1, Math.max(0, p)), 2); if (r)")
rep('ball.js',"z[0]++; z[1] += flat * FE[0]; }","z[0]++; z[1] += flat * FE[0]; if (B3.GQ) B3.GQ.feedUp = (B3.GQ.feedUp || 0) + Math.pow(flat * FE[0], 2); }")
a="    return { batter: list[k][1], ends: list[k].slice(2) };"; rep('ball.js',a,"    if (B3.REC) B3.REC.draw.push({ W: W, o: g.outs === 2 ? 1 : 0, s: (off.runners[0] ? 1 : 0) + (off.runners[1] ? 2 : 0) + (off.runners[2] ? 4 : 0), k: k, u: u, at: g.log.length });\n"+a)
a="      if (st && !(B3.tune.STEAL.handed"; rep('game.js',a,"      if (SE && B3.REC) B3.REC.st.push({ cls: lead.from === 1 ? 2 : g.bases[2] ? 1 : 0, bar: B3.tune.STEAL.handed && g.handed && g.handed.early && lead.from === 0 ? 1 : 0, live: g.outs < 3 && !g.walkoff ? 1 : 0, at: g.log.length });\n"+a)
