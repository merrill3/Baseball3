# 7b2u8: two levers more on a COPY of js/ (never the repository's own), on top of 7b2u7's patch669.py: STEAL.hold (Hold, the owner's rating), STEAL.lead. Off: nothing changes and nothing is drawn.   python3 -I patch670.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b,n=1):
    s=open(r+f).read(); assert s.count(a)==n,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    path: 90,          // feet from bag to bag","""    // Step 7b2u8 (state.md 670), levers, both off:
    hold: null,        // { sd }: Hold (owner's choice, Dec 29, 2026: a hidden pitcher rating): seconds of delivery his own, one sd; a better Hold is a quicker one.
                       // A normal z from the pitcher's id (B3.ratings), tied to no other rating and not to his hand. Runners know it
    lead: null,        // [second, third]: a stealing runner's lead, feet, the middle runner's, in place of BALL.lead
    path: 90,          // feet from bag to bag""")
put('ratings.js',"    // How often he tries to steal beyond what his legs say","""    // Hold (owner's choice, Dec 29, 2026; step 7b2u8, state.md 670): a hidden pitcher rating, a normal z, with STEAL.hold on.
    if (T.STEAL.hold) pit.hold = hiddenZ(drawId(player), 'hold');
    // How often he tries to steal beyond what his legs say""")
put('ball.js',"  // When he breaks, seconds after the pitcher's first move:","""  // Seconds this pitcher's delivery takes beyond the middle one's (Hold; STEAL.hold): below 0 for a good Hold.
  function stealHold(g) { const H = T().STEAL.hold, F = g.teams[1 - g.half]; return H ? -H.sd * (F.inp[F.pitcher].pit.hold || 0) : 0; }
  // The middle runner's lead when he steals from base `from`.
  function stealLead(from) { const L = T().STEAL.lead; return L ? L[from - 1] : T().BALL.lead[from - 1]; }
  // When he breaks, seconds after the pitcher's first move:""")
put('ball.js',"lead = B.lead[from - 1] + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;","lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;")
put('ball.js',"const tBall = Math.max(ST.delivery + ms / 1000","const tBall = Math.max(ST.delivery + stealHold(g) + ms / 1000")
put('ball.js',"const ST = T().STEAL, k = Math.min(i, 1), st = stealStart(inp), tRun = ST.delivery + (pitch","const ST = T().STEAL, k = Math.min(i, 1), st = stealStart(inp), tRun = ST.delivery + stealHold(g) + (pitch")
put('ball.js',"- stealQuick(B.lead[i] + (ST.run","- stealQuick((ST.lead ? ST.lead[k] : B.lead[i]) + (ST.run")
put('ball.js',"s0 = Math.min(80, B.lead[i] + st.lead + (ST.run","s0 = Math.min(80, (ST.lead ? ST.lead[k] : B.lead[i]) + st.lead + (ST.run")
# a game gets only the names listed in tune.js (inputs()): without this line Hold is 0 for everybody (round c1 was played so)
s=open(r+'tune.js').read(); i=s.index("    aim: 0             // tendency (R2.3m: Zone Intent"); s=s[:i]+"    hold: undefined,   // Hold, a hidden rating: a normal z from his id (B3.ratings, only with STEAL.hold on; state.md 670)\n"+s[i:]; open(r+'tune.js','w').write(s)
