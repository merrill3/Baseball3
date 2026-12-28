# scratch: hits.plain (true) gives groundBall the old steady run.   python3 -I ground.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
i=s.index('  function groundBall('); j=s.index('  function errorPlay('); g=s[i:j]; n=g.count('arrive('); assert n>=4,n
s=s[:i]+"  function arriveG(rn, b, t0, s, v0) { const B = T().BALL, K = B.clock; if (!(K && K.hits && K.hits.plain)) return arrive(rn, b, t0, s, v0); return t0 + runTime((b - rn.from) * 90 - s, rn.run.speed, v0) + Math.max(0, b - rn.from - 1) * B.turn; }\n"+g.replace('arrive(','arriveG(')+s[j:]; open(p,'w').write(s); print(n,'calls')
