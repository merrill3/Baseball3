# 7b2q5: the recorder's hook on the scratch copy (after build639.py): every man not forced on an infielder's grounder, his seconds and the ball's, whether he goes or not. Draws nothing.   python3 -I build640.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read(); a="    const twoAt = (o) => { // seconds the relay"; assert s.count(a)==1
s=s.replace(a,"""    if (B3.hook640 && !twoOut) for (const i of [1, 2]) { const rn = R[i]; if (!rn || forced[i] || rn.going) continue; const b = i + 2, w8 = arrive(rn, b, tGo(rn), rn.s0 + 8, rn.v0), t = runT(rn, b);
      B3.hook640({ i: i, pos: fd.pos, p: P0, T0: T0, F: t - ballAt(b) - B.tag, F8: w8 - ballAt(b) - B.tag, seen: t - ballAt(b, true) - B.tag, go: plan[i] === b ? 1 : 0, choice: choice.b, m1: first.margin, v: rn.run.speed, s0: rn.s0, carry: carries(b) ? 1 : 0, judge: rn.run.judge, dive: stop.dive ? 1 : 0, near: B.near && B.near.move ? nearOf(g) : 0 }); }
"""+a); open(p,'w').write(s)
