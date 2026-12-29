# 7b2u2: the lever CPU.steal.when on a COPY of js/ (never the repository's own): when a runner tries, by outs, score and inning, and the pitcher's hand.   python3 -I patch659.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b):
    s=open(r+f).read(); assert s.count(a)==1,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('manager.js',"      if (g.outs === 2) go *= S.twoOut;\n","""      if (S.when) go *= whenFactor(S.when, d, g, k); // step 7b2u2 (state.md 659), a lever
      else if (g.outs === 2) go *= S.twoOut;
""")
put('manager.js',"  function C() { return B3.tune.CPU; }\n","""  function C() { return B3.tune.CPU; }
  // CPU.steal.when: how much more (or less) often the lead runner goes, by the outs and the pitcher's hand (k 0 second, 1 third) and by his side's lead, before the 7th and from it on.
  function whenFactor(W, d, g, k) {
    const x = g.score[d.side] - g.score[1 - d.side], F = g.teams[1 - d.side];
    const s = x <= -4 ? 0 : x <= -2 ? 1 : x < 0 ? 2 : x === 0 ? 3 : x === 1 ? 4 : x <= 3 ? 5 : 6;
    return W.outs[k][g.outs] * W.score[g.inning >= 7 ? 1 : 0][s] * W.hand[k][F.players[F.pitcher].throws === 'L' ? 1 : 0];
  }
""")
put('tune.js',"twoOut: 0.6, judge: 0.8, green: 0.42 },\n","""twoOut: 0.6, judge: 0.8, green: 0.42,
      // when (step 7b2u2, state.md 659; a lever, off: null): in place of twoOut, `go` x outs[to second, to third][0, 1, 2] x score[before the 7th, from it on][the
      // batting side's lead: -4 or worse; -3, -2; -1; level; +1; +2, +3; +4 or more] x hand[to second, to third][right, left].
      when: null },
""")
