# 7b2f6g (588): the 66 reach cells (outs of 100 by feet aside, 85/90/94/98-type speed cells as ruler.py) on the plays run again: same start, same line, no aim's error, no charging; a teammate's ball counted, and left out.   python3 -W ignore cells2.py ARMS.. [YEARS=2026]
from near2 import *; from ruler import cellsof,past,MPH,F as FB
m['out']=m.out.astype(float); a=m[ok].copy(); a['pos']=a.pos.astype(int); a['cells']=a.own; print(YR,'speed bands',MPH,'edges',list(FB))
for n in V:
    d=T(n); d['out']=((d.ob==0)&(d.c!=7))*1.; r=[]
    for t,x in (('all',d),('teammate\'s balls out',d[d.other==0])):
        v=past(cellsof(a,'own'),cellsof(x,'own')); r.append('%s: %d past 8 of %d read, by third short second %s, mean less MLB %s'%(t,sum((np.abs(z)>8).sum() for z in v),sum((~np.isnan(z)).sum() for z in v),[int(sum((np.abs(z)>8).sum() for z in v[k:k+len(MPH)])) for k in range(0,len(v),len(MPH))],s4([np.nanmean(np.r_[tuple(v[k:k+len(MPH)])]) for k in range(0,len(v),len(MPH))],'%+.1f')))
        if t!='all' and n==V[0]: [print('      %s %s up %s'%(PN[p],e[0],s4(v[k],'%+4.0f'))) for k,(p,e) in enumerate((p,e) for p in (5,6,4) for e in MPH)]
    print('%-6s'%n,' || '.join(r))
