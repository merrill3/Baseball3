# 7b2g1k job 2, item 2: where along the bat (inches from the body), ours against MLB's: whole spread by side and height thirds, pitch, pair.   python3 -W ignore place.py
from jamlib import *
Z=lambda x:T(np.nanquantile(x,Q7),'%5.1f')
for Y in ((2024,2025),(2026,)):
    d=get(Y); chk=run({**M8,'seed':1},'chk'); A={'m8':[ours(d,{**M8,'seed':s},'jm') for s in (1,2,3)],'js':[ours(d,{'levers':{},'seed':s},'jj',True) for s in (1,2)]}; a=go({**M8,'seed':1},'jt')
    print('##',Y,len(d),'swings; the tap changes nothing:',all(np.array_equal(chk[c].values,a[c].values,equal_nan=True) for c in chk)); iz=d.ins.values; hz=d.z.values; ei=np.quantile(iz,[1/3,2/3]); ez=np.quantile(hz,[1/3,2/3]); print('  thirds: inside under %.2f, over %.2f ft; height under %.2f, over %.2f'%(*ei,*ez)); d['si']=np.digitize(iz,ei); d['sz']=np.digitize(hz,ez)
    for l,x in [('MLB',d)]+[(n,E[0]) for n,E in A.items()]:
        for w,m in (('touched',x.c>0),('fair',x.c==2)):
            t=x[m&x.al.notna()&x.front.notna()]; Fr=t.front+(0 if l=='MLB' else 1.6); b,r=fit(t.al.values,[Fr-30,t.ins,t.z-2.4]); print('  %-4s %-8s place = %.2f %+.3f an inch out %+.2f a foot inside %+.2f a foot higher, left spread %.2f'%(l,w,*b,r.std()))
    def row(lab,m):
        mt=m&(d.c>0).values&d.al.notna().values
        if mt.sum()<250: return
        f=lambda E:np.mean([np.nanquantile(e.al.values[m],Q7) for e in E],0); o={n:f(E) for n,E in A.items()}; q=np.nanquantile(d.al.values[mt],Q7); G=[d[k].values for k in ('pitcher','batter')]; j=np.flatnonzero(mt); V=0
        for g in G: c=pd.factorize(g[j])[0]; H_=np.split(j[np.argsort(c,kind='stable')],np.cumsum(np.bincount(c))[:-1]); V=V+np.var([np.quantile(d.al.values[np.concatenate([H_[t] for t in rng.integers(0,len(H_),len(H_))])],[.1,.5,.9]) for _ in range(40)],0)
        print('  %-34s n %6d MLB %s | m8 %s | js %s | m8 less MLB 10 50 90 %s (%s) js %s'%(lab,mt.sum(),T(q,'%4.1f'),T(o['m8'],'%4.1f'),T(o['js'],'%4.1f'),T((o['m8']-q)[[1,3,5]],'%+4.1f'),T(np.sqrt(V),'%.1f'),T((o['js']-q)[[1,3,5]],'%+4.1f')))
    PT=['sinker','four-seam','the rest']; print(' touched balls, 5 10 25 50 75 90 95')
    for t in range(3): row('corner, '+PT[t],(d.corner&(d.pt==t)).values); [row('corner, %s %s'%(PT[t],PN[p]),(d.corner&(d.pt==t)&(d.p==p)).values) for p in range(4)]
    for t in range(3): row('not corner, '+PT[t],(~d.corner&(d.pt==t)).values)
    for t in range(3):
        for i in range(3):
            for h in range(3): row('%s %s %s'%(PT[t],['outside','middle','inside'][i],['low','mid','high'][h]),((d.pt==t)&(d.si==i)&(d.sz==h)).values)
    print(' and by pair')
    for t in range(3):
        for i in range(3):
            for h in range(3):
                for p in range(4): row('%s %s %s %s'%(PT[t],['outside','middle','inside'][i],['low','mid','high'][h],PN[p]),((d.pt==t)&(d.si==i)&(d.sz==h)&(d.p==p)).values)
