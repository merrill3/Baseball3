# BALL.inBack, in a copy with fieldlever.py's and speedlever.py's levers: the seconds a foot an infielder (not the catcher) loses on a ball in the air that is farther from home than where he stands, turning and running with his back to it. Off until set.   python3 backlever.py COPY
import sys; p = sys.argv[1] + '/js/core/ball.js'; s = open(p).read()
def r(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
r("""        const mk = p[0] - reachT(fd, [p[1], p[2]]);
        if (mk < 0 && diveGap(fd, [p[1], p[2]], p[0]) > B.diveReach) continue;""", """        const turn = B.inBack && !OUTF[pos] && pos !== 'C' ? B.inBack * Math.max(0, p[4] - len(fd.at[0], fd.at[1])) : 0;
        const mk = p[0] - turn - reachT(fd, [p[1], p[2]]);
        if (mk < 0 && diveGap(fd, [p[1], p[2]], p[0] - turn) > B.diveReach) continue;""")
open(p, 'w').write(s)
