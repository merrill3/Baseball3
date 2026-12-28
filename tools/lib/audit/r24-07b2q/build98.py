# 7b2q: on a copy (copy75.sh, then build97.py): the recorder's hook in groundBall, and the scratch lever BALL.two.pick (absent: the game as it is).   python3 -I build98.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b): 
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("    // A wild throw: the out isn't made and everyone moves up.\n    const throwD","""    const twoAt = (o) => { // seconds the relay to first would beat the batter by, the turn at its middle
      const cr = carries(o.b), pv = cr ? fd : cover(D, o.b, [fd.pos]).fd, rel = o.tBall + Math.max(0.2, W.pivot + W.wide * Math.max(0, dist(P0, base(o.b)) - 40) - pv.release);
      return tb - Math.max(rel + throwTime(dist(base(o.b), base(1)), pv.arm), cover(D, 1, [fd.pos, pv.pos]).t); };
    if (B3.hook623) { const by = (b) => options.find((o) => o.b === b), f = (b) => (by(b) ? by(b).margin : NaN), t = (b) => (by(b) ? twoAt(by(b)) : NaN);
      B3.hook623({ pos: fd.pos, p: P0, T0: T0, m: [first.margin, f(2), f(3), f(4)], two: [t(2), t(3), t(4)], choice: choice.b, ran: dist(fd.at, Q0), dive: stop.dive ? 1 : 0, carry: [2, 3, 4, 1].map((b) => (carries(b) ? 1 : 0)), ready: ready(1), tb: tb, arm: fd.armSeen }); }
    // A wild throw: the out isn't made and everyone moves up.
    const throwD""")
open(p,'w').write(s)
