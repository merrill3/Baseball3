# 7b2q11: the one hook put in a scratch copy of js/core/ball.js (never the repository's).   python3 -I hook738.py COPY
import sys
p=sys.argv[1]+'/js/core/ball.js'; assert p.startswith('/root/w/'); s=open(p).read(); a="    let clean = 0; if (lost) {"; assert s.count(a)==1 and 'hook738' not in s
open(p,'w').write(s.replace(a,"    if (B3.hook738 && R[2]) B3.hook738({ pos: fd.pos, at: P0, T0: T0, up: up, lost: lost, dive: stop.dive ? 1 : 0, rn: R[2], f: forced[2], rt: runT(R[2], 4), rdy: ready(4), fl: throwTime(dist(P0, base(4)), fd.arm), cv: cover(D, 4, [fd.pos]).t, car: carries(4) ? 1 : 0, tB: ballAt(4), go: plan[2] === 4 ? 1 : 0, ch: choice.b, tb: tb, fbt: bt.run.speed, arm: fd.arm, h2: ['2B', 'SS'].map((q) => dist(D[q].at, [0, 0])) });\n"+a))
