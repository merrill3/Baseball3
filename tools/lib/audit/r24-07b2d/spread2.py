# Ball-to-ball spread by launch, on balls that can't reach a fence (expected 45 ft short of it or more), and what each of our draws gives; MLB's launch rounding is in ours too.   python3 spread2.py
from spread import *
print('\nby launch: MLB | ours | our draws alone: spin, side spin, drag, air | seconds up')
for sp in ((80,90),(90,98),(98,106)):
    for u,v in ((14,18),(18,22),(22,26),(26,30),(30,34),(34,38),(38,42),(42,46),(46,50)):
        k=d.ev.between(*sp)&(d.la>=u)&(d.la<v)&(d.x<-30-(sp[0]>=98)*-8)&(d.p.abs()<40); 
        if k.sum()<250: continue
        q=d[k]; sd=lambda e:(np.quantile(e,.84)-np.quantile(e,.16))/2; m=fit(q,q.dist.values); o=np.concatenate([fit(q,y(s)[k]) for s in S]); j=fit(q,y(r0)[k]); print('  %d-%d mph, %d-%d n %5d | %5.1f | %5.1f |'%(*sp,u,v,len(q),sd(m),sd(o)),T([sd(fit(q,y(w)[k]-y(r0)[k])) for w in W]),'| %.1f | expected %.0f ft short of the fence'%(r0.t[k].mean(),-q.x.mean()))
