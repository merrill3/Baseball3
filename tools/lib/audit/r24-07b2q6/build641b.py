# 7b2q6 part 4, a scratch copy only: BALL.second (null: the game as it is). The man on second, not forced, on an infielder's grounder: how sure he must be by who has the ball, and his error; and how often that fielder looks at him, and what he asks. Numbers: out/read641.txt.   python3 -I build641b.py COPY ; then arm641.py
import sys; r=sys.argv[1]+'/js/core/'; s=open(r+'ball.js').read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
import re  # the runner's question
q=re.findall(r"const est = ballAt\(i \+ 2, true\) \+ B\.tag - runT\(rn, i \+ 2\) \+ g\.rng\.normal\(0, rn\.run\.judge\);",s); assert len(q)==1
s=s.replace(q[0],"const SC = i === 1 ? B.second : null, est = ballAt(i + 2, true) + B.tag - runT(rn, i + 2) + g.rng.normal(0, SC ? SC.err : rn.run.judge);")
put("plan[i] = open && est > B.dare ? i + 2 : i + 1;","plan[i] = open && est > (SC ? SC.dare[fd.pos] : B.dare) ? i + 2 : i + 1;")
put("        if (!PK || !o.force) return base0;","        if (B.second && !o.force && o.i === 1) return g.rng.chance(B.second.look[fd.pos]) ? B.second.ask + B.second.sd * g.rng.normal(0, 1) : Infinity;\n        if (!PK || !o.force) return base0;")
open(r+'ball.js','w').write(s)
t=open(r+'tune.js').read(); a="    contactLead: null,\n"; assert t.count(a)==1; open(r+'tune.js','w').write(t.replace(a,a+"    second: null, // 7b2q6, a scratch lever: { dare, err, look, ask, sd }\n"))
