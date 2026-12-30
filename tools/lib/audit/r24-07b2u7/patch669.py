# 7b2u7: two levers more on a COPY of js/ (never the repository's own), on top of 7b2u6's patch668.py: STEAL.path, STEAL.adaptAt. Off: nothing changes and nothing is drawn.   python3 -I patch669.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b,n=1):
    s=open(r+f).read(); assert s.count(a)==n,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    level: [0, 0],     // with `after`: seconds given to the runner (below 0: taken), what the pieces leave over\n","""    level: [0, 0],     // with `after`: seconds given to the runner (below 0: taken), what the pieces leave over
    // Step 7b2u7 (state.md 669), levers, both off:
    path: 90,          // feet from bag to bag a stealing runner has, his lead in it (87.75 by the rule book: 18-inch bags, first and third inside the square, second centred)
    adaptAt: null,     // the share of the battery's answer to his speed (adapt) that falls before release, a quicker delivery; the rest falls after the catch.
                       // The race adds the same seconds either way: it moves only where he is at release, at the catch and when the bat meets the ball
""")
put('ball.js',"    const rt = (v) => (ST.clock ? clockRun(90 - lead, v, 0, B.clock.tau) : runTime(90 - lead, v, 0));\n","    const rt = (v) => stealRun(lead, v);\n")
put('ball.js',"  // When he breaks, seconds after the pitcher's first move:","""  // Seconds from his lead to the next bag at v feet a second.
  function stealRun(lead, v) { const ST = T().STEAL, d = ST.path - lead; return ST.clock ? clockRun(d, v, 0, T().BALL.clock.tau) : runTime(d, v, 0); }
  // STEAL.adaptAt: seconds the battery's quicker delivery takes from a going runner by release (below 0: gives a slow one).
  function stealQuick(lead, v) { const ST = T().STEAL; return ST.adaptAt === null ? 0 : ST.adaptAt * ST.adapt * (stealRun(lead, T().RUN.speed) - stealRun(lead, v)); }
  // When he breaks, seconds after the pitcher's first move:""")
put('ball.js',"- stealBegin(k + 1, st) + stealKnown(g);\n","- stealBegin(k + 1, st) + stealKnown(g) - stealQuick(B.lead[i] + (ST.run ? 0 : ST.secondLead[k]) + st.lead, inp.speed);\n")
