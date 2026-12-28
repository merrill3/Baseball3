# 7b2f6i (605): the backhand put into a scratch copy's ball.js (python3 -I backhand.py COPY). BALL.way.back = { s: seconds more, k: no-outs times, ft: full past this many feet, of: [men] }: a ball on his throwing-hand side as he faces home (third's line, short's hole, second's middle), hand.py's form.
import sys; f=sys.argv[1]+'/js/core/ball.js'; s=open(f).read()
def sub(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
sub("  function reachT(fd, pt) { if (fd.tau) return fd.react +","  function backOf(fd, pt) { const K = fd.back; if (!K) return 0; const a = (fd.at[0] * pt[1] - fd.at[1] * pt[0]) / Math.max(1, Math.hypot(pt[0], pt[1])); return Math.max(0, Math.min(1, a / K.ft)); }\n  function reachT(fd, pt) { return fd.back ? reachT0(fd, pt) + fd.back.s * backOf(fd, pt) : reachT0(fd, pt); }\n  function reachT0(fd, pt) { if (fd.tau) return fd.react +")
sub("const u = t - fd.react - wayT(fd, pt), run","const u = t - fd.react - wayT(fd, pt) - (fd.back ? fd.back.s * backOf(fd, pt) : 0), run")
sub("W && W.toFirst && W.toFirst[fd.pos] ? { sideF: W.toFirst[fd.pos] } : null) : fd;","W && W.toFirst && W.toFirst[fd.pos] ? { sideF: W.toFirst[fd.pos] } : null, W && W.back && W.back.of.indexOf(fd.pos) >= 0 ? { back: W.back } : null) : fd;")
a="u = Q.edge[0] * Math.exp(-Math.max(0, easeOf(path, after(fd))[0] - Q.edge[2]) / Q.edge[1]);"
sub(a,"me = after(fd), K = me.back ? Math.pow(me.back.k, backOf(me, [path.pts[k][1], path.pts[k][2]])) : 1, u = Math.min(0.95, K * "+a[4:-1]+");")
open(f,'w').write(s)
