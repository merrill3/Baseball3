# 7b2u4: three levers on a COPY of js/ (never the repository's own), on top of 7b2u2's patch659.py: STEAL.feet, STEAL.luck, CPU.steal.habit; and a score table of third's own in CPU.steal.when (score3).   python3 -I patch662.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b,n=1):
    s=open(r+f).read(); assert s.count(a)==n,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
# feet: the lead and the jump of a runner who is stealing
put('ball.js',"  // A steal: the runner's jump and speed against the delivery, the pitch's flight and the catcher's\n","""  // STEAL.feet (step 7b2u4, state.md 662; a lever): a stealing runner's lead and jump, away from the average runner's, x feet.
  function stealStart(run) {
    const f = T().STEAL.feet, R = T().RUN;
    return f === null ? { lead: run.lead || 0, jump: run.jump } : { lead: R.lead + f * ((run.lead || 0) - R.lead), jump: R.jump + f * (run.jump - R.jump) };
  }

  // A steal: the runner's jump and speed against the delivery, the pitch's flight and the catcher's
""")
put('ball.js',"    const lead = B.lead[from - 1] + ST.secondLead[from - 1] + (run.lead || 0);\n","    const st = stealStart(run), lead = B.lead[from - 1] + ST.secondLead[from - 1] + st.lead;\n")
put('ball.js',"    const tFlat = run.jump + runTime(90 - lead, run.speed, 0);\n    const tRun = tFlat + ST.adapt * (run.jump + runTime","    const tFlat = st.jump + runTime(90 - lead, run.speed, 0);\n    const tRun = tFlat + ST.adapt * (st.jump + runTime")
put('ball.js',"        const tRun = T().STEAL.delivery + (pitch ? pitch.ms / 1000 : 0.4) - inp.jump;\n        s0 = Math.min(80, lead + T()","        const st = stealStart(inp), tRun = T().STEAL.delivery + (pitch ? pitch.ms / 1000 : 0.4) - st.jump;\n        s0 = Math.min(80, B.lead[i] + st.lead + T()")
# luck: one try's
put('ball.js',"logistic((m + g.rng.normal(0, ST.sd)) / B.playSd)","logistic((m + g.rng.normal(0, ST.luck === null ? ST.sd : ST.luck)) / B.playSd)")
put('ball.js',"    return logistic(m / Math.sqrt(B.playSd * B.playSd + (ST.sd / 1.7) * (ST.sd / 1.7)));\n","    const sd = ST.luck === null ? ST.sd : ST.luck;\n    return logistic(m / Math.sqrt(B.playSd * B.playSd + (sd / 1.7) * (sd / 1.7)));\n")
put('tune.js',"    sd: 0.12,          // seconds of noise on a steal play\n","""    sd: 0.12,          // seconds of noise on a steal play
    feet: null,        // step 7b2u4 (state.md 662), a lever, off: a stealing runner's lead and jump away from the average runner's, x this
    luck: null,        // the same step, a lever, off: in place of sd
""")
# habit: his own, from his id
put('ratings.js',"    if (T.BALL.second) run.daring = hiddenZ(drawId(player), 'daring');\n","""    if (T.BALL.second) run.daring = hiddenZ(drawId(player), 'daring');
    // How often he tries to steal beyond what his legs say (step 7b2u4, state.md 662): a hidden normal z of its own, with CPU.steal.habit on.
    if (T.CPU.steal.habit !== null) run.stealHabit = hiddenZ(drawId(player), 'stealHabit');
""")
put('tune.js',"    daring: undefined, // Daring","    stealHabit: undefined, // his own habit of stealing, a normal z from his id (B3.ratings, only with CPU.steal.habit on; state.md 662)\n    daring: undefined, // Daring")
put('manager.js',"the green light: fast runners are sent more often (Session 20)\n","the green light: fast runners are sent more often (Session 20)\n      if (S.habit !== null) go *= Math.exp(S.habit * (run.stealHabit || 0)); // step 7b2u4, a lever\n")
put('tune.js',"      when: null },\n","""      when: null,
      // habit (step 7b2u4, state.md 662; a lever, off: null): `go` x e^(habit x the runner's own hidden z).
      habit: null },
""")
# third's own score table
put('manager.js',"W.outs[k][g.outs] * W.score[g.inning >= 7 ? 1 : 0][s] *","W.outs[k][g.outs] * (k && W.score3 ? W.score3[s] : W.score[g.inning >= 7 ? 1 : 0][s]) *")
