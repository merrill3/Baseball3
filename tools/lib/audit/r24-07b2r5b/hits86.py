# 7b2r5b, the ruled try (609a): on a copy that has hits84.py and hits85.py: hits.dear, seconds the runner on second asks more for home on a hit with fewer than two out. Absent: b9 as it was.   python3 -I hits86.py COPY
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
a="+ (nb === 3 && g.outs < 2 ? H.care : 0);\n"; assert s.count(a)==1
s=s.replace(a,"+ (nb === 3 && g.outs < 2 ? H.care : 0) + (nb === 4 && rn.from === 2 && g.outs < 2 ? H.dear || 0 : 0);\n"); open(p,'w').write(s)
