# 7b2u13: the handed start, two levers on a COPY of js/ (never the repository's own), on top of 7b2u8's patch670.py. Off: nothing changes and nothing is drawn.   python3 -I patch676.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b,n=1):
    s=open(r+f).read(); assert s.count(a)==n,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    path: 90,          // feet from bag to bag","""    // Step 7b2u13 (state.md 676), levers, both off: the handed start. MLB's runners are now and then given a start, every runner as often on a chance.
    handed: null,      // { big: [right, left], early: [right, left] }: chances of a big jump and of an early break on a pitch, by the pitcher's hand
    handedFeet: null,  // { big: [..], early: [..] }: feet off first as the ball leaves the hand, even quantiles from least to most
    path: 90,          // feet from bag to bag""")
# drawn with the pitch's jump: only a runner on first with second open and nobody going ahead of him
put('game.js',"    if (runners.length) g.pending = { kind: 'steal'","""    if (B3.tune.STEAL.handed) g.handed = runners.length === 1 && runners[0] === 1 ? handStart(g) : null; // step 7b2u13: a start handed to him
    if (runners.length) g.pending = { kind: 'steal'""")
put('game.js',"  function askStealOrPitch(g) {","""  // A start handed to the runner on first (STEAL.handed): null, or { feet: off the base at release, early: the catcher will hold the ball }. One number drawn.
  function handStart(g) {
    const ST = B3.tune.STEAL, f = fld(g), k = f.players[f.pitcher].throws === 'L' ? 1 : 0, u = g.rng.next(), e = ST.handed.early[k], b = ST.handed.big[k];
    if (u >= e + b) return null;
    const early = u < e, q = early ? ST.handedFeet.early : ST.handedFeet.big, x = (early ? u / e : (u - e) / b) * (q.length - 1), i = Math.min(Math.floor(x), q.length - 2);
    return { feet: q[i] + (x - i) * (q[i + 1] - q[i]), early: early };
  }

  function askStealOrPitch(g) {""")
put('manager.js',"      if (p < S.min[k]) return null;","      if (lead === 1 && g.handed) return { runners: [1] }; // step 7b2u13: handed a start, he goes\n      if (p < S.min[k]) return null;")
put('ball.js',"  function below(z) {","""  // A handed start (STEAL.handed, g.handed): seconds he is off sooner than his usual jump, so that he is that far off the base at release.
  function handedEarly(g, from) {
    const ST = T().STEAL, run = g.teams[g.half].inp[g.bases[from - 1].id].run, st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;
    return clockRun(g.handed.feet - lead, run.speed, 0, T().BALL.clock.tau) - (ST.delivery + stealHold(g) - stealBegin(from, st) - stealQuick(lead, run.speed));
  }
  function handed(g, from) { return from === 1 && !!T().STEAL.handed && !!g.handed; }
  function below(z) {""")
put('ball.js',"    if (ST.after) return m + g.rng.normal(0, ST.after[from - 1]) > 0;","    if (handed(g, from) && g.handed.early) return true; // the catcher holds the ball\n    if (ST.after) return m + g.rng.normal(0, ST.after[from - 1]) > 0;")
put('ball.js',"pitch ? pitch.ms : 400, false, Y ? stealKnown(g)","pitch ? pitch.ms : 400, false, handed(g, from) ? handedEarly(g, from) : Y ? stealKnown(g)")
put('ball.js',"- stealBegin(k + 1, st) + stealKnown(g) - stealQuick(","- stealBegin(k + 1, st) + (handed(g, i + 1) ? handedEarly(g, i + 1) : stealKnown(g)) - stealQuick(")
put('game.js',"      if (st && g.outs < 3 && !g.walkoff && g.rng.chance(st)) stealError","      if (st && !(B3.tune.STEAL.handed && g.handed && g.handed.early && lead.from === 0) && g.outs < 3 && !g.walkoff && g.rng.chance(st)) stealError")
