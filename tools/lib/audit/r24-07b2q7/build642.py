# 7b2q7 part 4, a scratch copy only (after r24-07b2q6/build641b.py): BALL.second2 (null: the game as it is). The man on second, not forced, on an infielder's grounder: he goes at MLB's chance by where the ball is had (KI, I: knots in degrees and log-odds; KP, P: the pitcher's and catcher's), his speed (v a ft/s from 27.5), his Baserunning (br a step), and a habit of his own (own: one fixed draw a player); and how often that fielder looks at him (short's ball in two parts, `hole` past `cut` degrees toward third), and what he asks. Sizes: out/habit.txt, out/look.txt.   python3 -I build642.py COPY
import sys; r=sys.argv[1]+'/js/core/'; s=open(r+'ball.js').read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("  // His chance of going when he isn't forced: the man on third (i 2)","""  // 7b2q7: the man on second goes by where the ball is hit: his log-odds.
  const habitOf = {};
  function go2Of(rn, pos, dir) {
    const N = T().BALL.second2, w = pos === 'P' || pos === 'C', K = w ? N.KP : N.KI, V = w ? N.P : N.I, inp = rn.run; let u = 0;
    if (N.own) { const k = rn.id + ':' + inp.speed.toFixed(5) + ':' + inp.judge.toFixed(6); if (habitOf[k] === undefined) habitOf[k] = B3.rng.create('second2:' + k).normal(0, 1); u = habitOf[k]; }
    const z = curve(K.map((x, j) => [x, V[j]]), dir) + N.v * (inp.speed - 27.5) + N.br * Math.log(inp.judge / T().RUN.judge) / Math.log(T().RATE.run.judge[2]) + N.own * u;
    return 1 / (1 + Math.exp(-z));
  }
  // His chance of going when he isn't forced: the man on third (i 2)""")
put("      // Not forced: he goes if he thinks he beats a throw to his next base.\n","""      if (B.second2 && i === 1) {
        const lead = plan[2], way = lead === null || lead === 4; rn.est641 = 0; rn.open641 = way ? 1 : 0;
        plan[1] = way && g.rng.chance(rn.p642 = go2Of(rn, fd.pos, S.dir)) ? 3 : 2; continue;
      }
      // Not forced: he goes if he thinks he beats a throw to his next base.
""")
put("        if (B.second && !o.force && o.i === 1)","        if (B.second2 && !o.force && o.i === 1 && g.outs < 2) { const N = B.second2, L = fd.pos === 'SS' && S.dir < N.cut ? N.hole : N.look[fd.pos]; return g.rng.chance(L) ? N.ask + N.sd * g.rng.normal(0, 1) : Infinity; }\n        if (B.second && !o.force && o.i === 1)")
put("B3.hook640({ est: rn.est641,","B3.hook640({ id: rn.id, sdir: S.dir, br: rn.run.judge, est: rn.est641,")
open(r+'ball.js','w').write(s)
t=open(r+'tune.js').read(); a="    contactLead: null,\n"; assert t.count(a)==1; open(r+'tune.js','w').write(t.replace(a,a+"    second2: null, // 7b2q7, a scratch lever: { KI, I, KP, P, v, br, own, look, hole, cut, ask, sd }\n"))
