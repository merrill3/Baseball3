# 7b2f28 (697): his MLB balls with no written place (they fell in "first" in part1.txt's spray rows); the spray rows again without them, spread over the rest.   python3 -I -W ignore nan28.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib28 import *
m,o=both(); P=m.end==1; n=m.g.isna(); print('no place: all',int(n.sum()),'his hits',int((n&P&m.hit).sum()),'of',int((P&m.hit).sum()),'his outs',int((n&P&~m.hit&~m.err).sum()),'ours',int(o.g.isna().sum()))
w=o.w.values; S=w.sum()
for nm,e in (('all',lambda d:d.ev>0),('70+',lambda d:d.ev>=70)):
    for x,g in (('had',lambda d:d.end==1),('hits',lambda d:(d.end==1)&d.hit)):
        f=(g(m)&e(m)).sum()/(g(m)&e(m)&~n).sum(); print(nm,x,'third middle first: '+' | '.join('%.1f %.1f %+.1f'%(a,b,b-a) for i in range(3) for a,b in [(1000*f*(g(m)&e(m)&~n&(m.spr==i)).mean(),1000*w[(g(o)&e(o)&(o.spr==i)).values].sum()/S)]))
q=P&m.hit&(m.ev>=70)&~n; print('70 up his hits, degrees 10 50 90: off him',pct(m.g[q&m.offP],f='%.0f'),'| not',pct(m.g[q&~m.offP],f='%.0f'),'| ours',pct(o.g[(o.end==1)&o.hit&(o.ev>=70)],f='%.0f'))
