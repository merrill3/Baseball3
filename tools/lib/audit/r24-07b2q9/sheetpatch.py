# 7b2q9, the sheet's patch: the man on second on a grounder, as a builder would put it in js/ (today's js/, no scratch hooks), under one lever, BALL.second (null: the game as it is). Runs on a COPY.   python3 -I sheetpatch.py COPY [scratchdraw]
#   scratchdraw: Daring drawn as the played arms drew it (build642.py's), only to prove the rule is the same one: then gametest must give the arms' own checksums.
import sys; r=sys.argv[1]+'/js/core/'; OLD=len(sys.argv)>2; S={}
def put(f,a,b):
    s=S.setdefault(f,open(r+f).read()); assert s.count(a)==1,(f,s.count(a),a); S[f]=s.replace(a,b)
put('tune.js',"    contactLead: null,\n","""    contactLead: null,
    // The man on second, not forced, on an infielder's grounder under two out (state.md 642, 646; a lever, off: null). { KI, I } his log-odds of going
    // by the ball's direction (degrees, minus toward third), { KP, P } the same on the pitcher's and catcher's balls; v a ft/s from 27.5; br a step of
    // Baserunning; own: one sd of his Daring; clock: a second the ball beats him to third by, shortstop's balls alone, with turn, short's own line moved
    // at KI's knots so his share stays. look: how often that fielder looks at him, hole: shortstop's past cut degrees toward third; then the margin he
    // asks, ask, with one draw's sd.
    second: null,
""")
put('tune.js',"    judge: 0.14,       // Baserunning: seconds of error when he judges an extra base (lower is better)\n","""    judge: 0.14,       // Baserunning: seconds of error when he judges an extra base (lower is better)
    daring: undefined, // Daring, a hidden trait: a normal z from his id (B3.ratings, only with BALL.second on; state.md 646).
                       // It must be listed here: inputs() below hands a game only the names in this list, and without it nobody has any
""")
put('ratings.js',"    bat.aggressiveness = tendZ(","""    // Daring (owner's choice, Dec 29, 2026): a hidden runner trait, his own lean to go or to stay, apart from Speed and Baserunning. A normal z.
    if (T.BALL.second) run.daring = hiddenZ(drawId(player), 'daring');
    bat.aggressiveness = tendZ(""")
put('ball.js',"      // Not forced: he goes if he thinks he beats a throw to his next base.\n","""      if (B.second && i === 1) { // by where the ball is hit, his legs, his Baserunning and his Daring (BALL.second)
        const lead = plan[2], way = lead === null || lead === 4;
        plan[1] = way && g.rng.chance(goThird(rn, fd.pos, S.dir, runT(rn, 3) - ballAt(3) - B.tag)) ? 3 : 2; continue;
      }
      // Not forced: he goes if he thinks he beats a throw to his next base.
""")
put('ball.js',"        if (!PK || !o.force) return base0;","""        if (B.second && !o.force && o.i === 1) { // does this fielder look at him, and what does he ask?
          const N = B.second, look = fd.pos === 'SS' && S.dir < N.cut ? N.hole : N.look[fd.pos];
          return g.rng.chance(look) ? N.ask + N.sd * g.rng.normal(0, 1) : Infinity;
        }
        if (!PK || !o.force) return base0;""")
daring="z(rn)" if OLD else "inp.daring"
z="  const zs = {}, z = (rn) => { const k = rn.id + ':' + rn.run.speed.toFixed(5) + ':' + rn.run.judge.toFixed(6); return k in zs ? zs[k] : (zs[k] = B3.rng.create('second2:' + k).normal(0, 1)); };\n" if OLD else ""
put('ball.js',"  // runTime's steady push (state.md 561",z+"""  // The chance the man on second goes for third on a grounder he isn't forced on (BALL.second); late: the seconds the ball would beat him there by.
  function goThird(rn, pos, dir, late) {
    const N = T().BALL.second, inp = rn.run, own = pos === 'P' || pos === 'C';
    const x = (own ? knots(N.KP, N.P, dir) : knots(N.KI, N.I, dir)) + N.v * (inp.speed - 27.5) +
      N.br * Math.log(inp.judge / T().RUN.judge) / Math.log(T().RATE.run.judge[2]) + N.own * """+daring+""" +
      (N.clock && pos === 'SS' ? N.clock * late + knots(N.KI, N.turn, dir) : 0);
    return 1 / (1 + Math.exp(-x));
  }
  function knots(K, V, x) { // a line between knots, level past the ends
    if (x <= K[0]) return V[0];
    for (let i = 1; i < K.length; i++) if (x <= K[i]) return V[i - 1] + (V[i] - V[i - 1]) * (x - K[i - 1]) / (K[i] - K[i - 1]);
    return V[V.length - 1];
  }

  // runTime's steady push (state.md 561""")
for f in S: open(r+f,'w').write(S[f])
