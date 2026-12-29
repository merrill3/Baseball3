# 7b2q6: after r24-07b2q4/build640.py, on the scratch copy: the same hook with what the runner believed and what the ball's seconds are made of. Draws nothing.   python3 -I build641.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("      plan[i] = open && est > B.dare ? i + 2 : i + 1;","      plan[i] = open && est > B.dare ? i + 2 : i + 1; if (B3.hook640) { rn.est641 = est; rn.open641 = open ? 1 : 0; }")
put("B3.hook640({ i: i,","B3.hook640({ est: rn.est641, open: rn.open641, up: up, ran: ran, xfer: fd.xfer, thr: throwTime(dist(P0, base(b)), fd.armSeen), cov: cover(D, b, [fd.pos]).t, run: t, i: i,")
open(p,'w').write(s)
