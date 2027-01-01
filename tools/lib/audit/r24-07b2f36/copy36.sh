#!/bin/sh
# 7b2f36 (705): a new scratch copy after ../r24-07b2f34/copy34.sh. Levers, all off when left out (not a draw more).   sh copy36.sh /root/w/c34 /root/w/c36
# BALL.two.near {}: second and short, with the ball inside 22 ft of second and the man on first forced, may feed it as well as carry it, and take the quicker of the two (the feed waits for the man who covers). Absent: always the carry.
# BALL.two.near.flip: the least seconds from having the ball to letting a feed go there (absent: .3, as every throw).
# BALL.two.near.floor: the least seconds he asks over the runner there, fed or carried (over BALL.two.bar's line).
# BALL.two.near.keep: the share of his own speed toward second at pick-up that the carry starts with (absent: a standing start).
# S36 shows a recorder, for those balls, lever or not: up, the feed's letting go and its flight (no flip), the cover man's arrival, the carry from a standing start, his speed toward second at pick-up, the carry's feet, his speed, whether he would feed. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
for a,b in [
("    const ready = (b) => Math.max(up + 0.3, ready0(b) + more(b));\n",
"""    const near = (fd.pos === '2B' || fd.pos === 'SS') && forced[0] && dist(P0, base(2)) < 22, NR = near && W.near || null;
    const ready = (b) => Math.max(up + (b === 2 && NR && NR.flip || 0.3), ready0(b) + more(b));
    let v36 = 0, fed36 = false; B3.S36 = null;
    if (near) {
      const k2 = base(2), qx = Q0[0] - fd.at[0], qy = Q0[1] - fd.at[1], ql = len(qx, qy), tx = k2[0] - Q0[0], ty = k2[1] - Q0[1], tl = len(tx, ty);
      v36 = ql < 0.5 || T0 - reachT(fd, P0) >= 0.1 ? 0 : Math.max(0, Math.min(fd.speed, Math.sqrt(2 * B.accel * ql)) * (qx * tx + qy * ty) / (ql * Math.max(1, tl)));
      const fl = throwTime(dist(P0, k2), fd.arm), cv = cover(D, 2, [fd.pos]).t;
      fed36 = !!NR && Math.max(ready(2) + fl, cv) < up + runTime(tl, fd.speed, (NR.keep || 0) * v36);
      B3.S36 = [up, ready(2), fl, cv, up + runTime(tl, fd.speed, 0), v36, tl, fd.speed, fed36 ? 1 : 0];
    }
"""),
("    const carries = (b) => dist(P0, base(b)) < 22;\n","    const carries = (b) => dist(P0, base(b)) < 22 && !(b === 2 && fed36);\n"),
("(carries(b) ? up + runTime(dist(Q0, base(b)), fd.speed, 0) :","(carries(b) ? up + runTime(dist(Q0, base(b)), fd.speed, b === 2 && NR ? (NR.keep || 0) * v36 : 0) :"),
("        if (BR && o.b === 2 && o.force && F31) return BR.at","        if (BR && o.b === 2 && o.force && F31 && NR && NR.floor !== undefined) return Math.max(NR.floor, BR.at + (BR.feet || 0) * dist(P0, base(2)) / 10);\n        if (BR && o.b === 2 && o.force && F31) return BR.at")]:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w').write(s)
P
grep -c 'NR\|S36\|fed36' $2/js/core/ball.js
