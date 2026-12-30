# 7b2u16: one lever on a COPY of js/ (never the repository's own), on top of 7b2u13's patch676.py. Off (0): nothing changes.   python3 -I patch682.py COPY
import sys; r=sys.argv[1]+'/js/core/'
def put(f,a,b):
    s=open(r+f).read(); assert s.count(a)==1,(f,s.count(a),a); open(r+f,'w').write(s.replace(a,b))
put('tune.js',"    path: 90,          // feet from bag to bag","    leftCost: 0,       // step 7b2u16 (state.md 682), a lever, off: seconds a runner on first takes off his chance against a left-hander, before he goes\n    path: 90,          // feet from bag to bag")
put('ball.js',"true, stealKnown(g)) + (err || 0);","true, stealKnown(g)) + (err || 0) - (ST.leftCost && from === 1 && g.teams[1 - g.half].players[g.teams[1 - g.half].pitcher].throws === 'L' ? ST.leftCost : 0);")
