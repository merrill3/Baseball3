# 7b2q13: the recorder's second hook, where each infielder stood (after ../r24-07b2q11/hook738.py).   python3 -I hook759.py COPY
import sys
p=sys.argv[1]+'/js/core/ball.js'; assert p.startswith('/root/w/'); s=open(p).read(); a="    const R = off.runners, bt = off.batter;\n    const tb = arrive(bt, 1, bt.box, 0, 0); // batter to first"; b="    if (B.two.pick) pickWords(B.two.pick);\n"; assert s.count(b)==1 and 'hook759' not in s
c="    for (const pos in D) {\n      const s = pos === 'C' ? 0"; assert s.count(c)==1
i=s.index(c); j=s.index("\n    }\n",i)+7; s=s[:j]+"    if (B3.hook759) B3.hook759(D);\n"+s[j:]; open(p,'w').write(s)
