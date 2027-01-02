# part 1: MLB's rows, feet and seconds.   python -W ignore rows1.py
from lib7b import *
print('balls D',len(D),'S',len(S),'| S with tilt %d, with place %d, with all %d'%(S.ti.notna().sum(),S.pz.notna().sum(),(S.ti.notna()&S.pz.notna()&S.ad.notna()&S.has).sum()),'| mean tilt %.2f sd %.2f; mean height %.2f sd %.2f'%(TIM,D.ti.std(),D.pz.mean(),D.pz.std()))
for s in (0,1): x=D[(D.L==s)&D.ad.notna()]; print('bats','RL'[s],'bat direction with landing direction, correlation %+.2f'%np.corrcoef(x.ad,x.p)[0,1])
F=lambda b,e,f,k: ' '.join('%+.*f (%.*f)'%(k,u,k,w) for u,w in zip(b,e))
for nm,d,yy,k in (('FEET',D,lambda d:d.dist.values,1),('SECONDS at like distance',S.assign(sl=SL),lambda d:(d.t-d.sl*d.dist).values,3)):
    for la,hi in ((30,46),(20,30)):
        x=d[ok(d,la,hi)].copy(); print('\n## %s, launch %d to %d, 88 up; balls by side'%(nm,la,hi-1),np.bincount(x.d.astype(int)).tolist(),'| six sides, opposite line first | opposite less middle | pull less middle')
        for v in VN:
            for how in ('plain','place','within'):
                b,e=six(x,yy(x),v,how); print('%-15s %-6s'%(VN[v],how),F(b[:6,0],e[:6,0],'',k),'|',F(b[6:7,0],e[6:7,0],'',k),'|',F(b[7:,0],e[7:,0],'',k),end='')
                print(' || by year:',' ; '.join('%s: %+.*f, %+.*f'%(y,k,r[6,0],k,r[7,0]) for y in (2024,2025,2026) for r in [six(x[x.y==y],yy(x[x.y==y]),v,how,False)[0]]) if how!='within' else '',flush=True)
