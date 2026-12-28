# 571: the candidates as levers in the scratch copy (never in js/).   python3 copy71.py COPY     BALL.x71 = { hook: degrees a second a ball turns toward the nearer line once it is down; roll: ft/s a second more once past the infield; pole: feet of foul ground at the pole (foulRoom at the bag, straight between); slack: seconds he must have in hand where he takes a ball off the ground; share: or this share of what he could have, whichever is less; all: on liners that have come down too }
import sys; f=sys.argv[1]+'/js/core/ball.js'; s=open(f).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("const sideWall = () => land && fair && !inFair(x, y) && (Math.abs(x) - y) / Math.SQRT2 > B.foulRoom;","const X71 = B.x71 || {}, room = () => (X71.pole === undefined ? B.foulRoom : B.foulRoom + (X71.pole - B.foulRoom) * Math.max(0, Math.min(1, (len(x, y) - 127) / 200)));\n    const sideWall = () => land && fair && !inFair(x, y) && (Math.abs(x) - y) / Math.SQRT2 > room();")
r("      x += mr * sn * dt; y += mr * cs * dt;","      if (X71.hook && land && !wall) { psi += Math.sign(x) * X71.hook * Math.PI / 180 * dt; sn = Math.sin(psi); cs = Math.cos(psi); }\n      x += mr * sn * dt; y += mr * cs * dt;")
r("const put = (u) => { const d = run(u); x = x0 + d * sx; y = y0 + d * sy; t = t0 + u; };","const bend = X71.hook ? Math.sign(x0) * X71.hook * Math.PI / 360 : 0, put = (u) => { const d = run(u); if (bend) { const c = Math.cos(bend * u), q = Math.sin(bend * u); x = x0 + d * (sx * c + sy * q); y = y0 + d * (sy * c - sx * q); } else { x = x0 + d * sx; y = y0 + d * sy; } t = t0 + u; };")
r("const w = Math.sqrt(Q.roll * drag), q0 = Math.atan(v0 * Math.sqrt(drag / Q.roll)), c0 = Math.cos(q0);","const roll = Q.roll + (X71.roll || 0), w = Math.sqrt(roll * drag), q0 = Math.atan(v0 * Math.sqrt(drag / roll)), c0 = Math.cos(q0);")
r("""        if (need <= p[0]) {
          if (!best || p[0] < best.t) best =""","""        if (need <= p[0]) {
          const X71 = B.x71 || {}; if (X71.slack && (minR || X71.all)) { // stay back: go on along the path till he has the seconds in hand, or the share of the most he could have
            let most = p[0] - need, m = k; for (let i = k; i < pts.length; i++) { const e = pts[i], h = e[0] - reachT(fd, [e[1], e[2]]) - extra; if (h > most) { most = h; } }
            const ask = Math.min(X71.slack, X71.share * most); while (m < pts.length - 1 && pts[m][0] - reachT(fd, [pts[m][1], pts[m][2]]) - extra < ask) m++;
            const e = pts[m]; if (!best || e[0] < best.t) best = { fd: fd, t: e[0], p: [e[1], e[2]], k: m }; break;
          }
          if (!best || p[0] < best.t) best =""")
open(f,'w').write(s)
