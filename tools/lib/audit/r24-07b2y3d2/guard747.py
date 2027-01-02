# 7b2y3d2 (747): the guard's marks put in a recorder copy (never in the repository's js/).   python3 guard747.py COPY
import sys; f=sys.argv[1]+'/js/core/ball.js'; t=open(f).read(); assert 'B3.GD' not in t
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
rep("  function wildAt(E, fd, P0, d, hard) {","  function CH(g, k, p, hid) { const r = g.rng.chance(p), q = B3.GD || {}, z = q[k] || (q[k] = [0, 0, 0]); z[0]++; z[1] += Math.min(1, Math.max(0, p)); if (r) z[2]++; return r; }\n  function wildAt(E, fd, P0, d, hard) {")
a="DR ? g.rng.chance((OUTF[fd.pos]"; rep(a,"DR ? CH(g, OUTF[fd.pos] ? 'dropOut' : 'dropIn', (OUTF[fd.pos]")
a="g.rng.chance(MY.err === undefined ?"; rep(a,"CH(g, 'fumble', MY.err === undefined ?")
a="!FE && g.rng.chance(wildAt("; rep(a,"!FE && CH(g, 'wild', wildAt(")
a="if (g.rng.chance((typeof K === 'number' ? K : K[cv.pos]) * cv.hands)) {"; rep(a,a.replace("g.rng.chance(","CH(g, 'catch', "))
a="if (noOut && FE && g.rng.chance(FE[0])) {"; rep(a,a.replace("g.rng.chance(","CH(g, 'feed', "))
# the failed feed's whole chance, before the draw that says nothing came of it at the bag (added after the first read: the mark at the error draw holds that draw's luck)
a="    const noOut = !!(firstOut && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) && g.rng.chance(flat));"; rep(a,"    if (FE && firstOut && flat) { const q = B3.GD || {}, z = q.feedUp || (q.feedUp = [0, 0, 0]); z[0]++; z[1] += flat * FE[0]; }\n"+a)
open(f,'w').write(t)
