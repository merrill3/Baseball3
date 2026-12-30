# 7b2u17: one lever on a COPY of js/ (never the repository's own), on top of 7b2u16's patch682.py. Off (0): nothing changes.   python3 -I patch684.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b):
    s=open(r+f).read(); assert s.count(a)==1,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    leftCost: 0, ","    leftLead: 0,       // step 7b2u17 (state.md 684), a lever, off: feet a runner on first is nearer the bag, before the pitcher moves, on a try off a left-hander\n    leftCost: 0, ")
put('ball.js',"  function stealLead(from) {","  function stealShort(g, from) { const ST = T().STEAL, F = g.teams[1 - g.half]; return ST.leftLead && from === 1 && F.players[F.pitcher].throws === 'L' ? ST.leftLead : 0; }\n  function stealLead(from) {")
put('ball.js',"const st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;\n    const rt","const st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead - stealShort(g, from);\n    const rt")
put('ball.js',"st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead;\n    return","st = stealStart(run), lead = stealLead(from) + (ST.run ? 0 : ST.secondLead[from - 1]) + st.lead - stealShort(g, from);\n    return")
put('ball.js',"(ST.run ? 0 : ST.secondLead[k]) + st.lead, inp.speed);","(ST.run ? 0 : ST.secondLead[k]) + st.lead - stealShort(g, i + 1), inp.speed);")
put('ball.js',"B.lead[i]) + st.lead + (ST.run ?","B.lead[i]) + st.lead - stealShort(g, i + 1) + (ST.run ?")
