# 7b2r2 (550): feet off the base at release and at contact, ours (rec50.js; runners who didn't leave with the pitch) beside Savant's (fetch49.sh), 10 50 90 of 100. Savant's percentiles are of runner-season means weighted by pitches; ours: each contact, a runner's lead being the same on every pitch.   python3 -W ignore lead50.py DIR "SEEDS" ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cases50 import *
D=sys.argv[1]; S=[int(s) for s in sys.argv[2].split()]; Q3=lambda x:' '.join('%5.2f'%v for v in np.quantile(x,[.1,.5,.9]))
print('Savant at release, those who held (2024 to 2026, r24-07b2r/out/leads.txt): off first 11.9 13.5 15.1; off second 15.4 17.2 18.9; third not published (its pages are second and third base only)')
for a in sys.argv[3:]:
    d=lead(a,S,D); d=d[d.going==0]
    for b in (1,2,3): x=d[d.frm==b]; v=x.speed; print('%-6s base %d: release %s | contact %s | runners\' own feet: mean %.2f sd %.2f | release by sprint speed (under 26, to 27, 28, 29, up): %s | %d'%(a,b,Q3(x.rel),Q3(x.con),x.extra.mean(),x.extra.std(),' '.join('%.1f'%x.rel[(v>=l)&(v<h)].mean() for l,h in ((0,26),(26,27),(27,28),(28,29),(29,99))),len(x)))
