# 7b2r4b (566): one pick-up or by kind? Each rule fitted on 24-25's two-out singles, then read on 2026's: log likelihood less one number's (error from 200 re-draws of the plays). + the low balls at the lines by the angle.   python3 -W ignore one66.py
import pick66; from pick66 import *
def ll(x,P,S=.7):
    o=[]
    for to in (3,4):
        y=x[x.to==to]; d=Data(y.assign(m=y.m+P[x.to==to])); h,a,u=(np.bincount(d.inv,d.w*c[d.k],d.n) for c in curves(0,S,ER[to],ASK[to],0,.01)); o.append(np.log(np.clip(np.where(d.t==0,h,np.where(d.o==1,u,a)),1e-7,1)))
    return np.concatenate(o)
A,B=prep((2024,2025)),prep((2026,)); thr=lambda x:((x.landr*x.w).groupby(x.id).transform('sum')<130).values*1.
F=dict(one=lambda x:[np.ones(len(x))],exit_speed=lambda x:[np.ones(len(x)),np.clip((x.ev.values-90)/10,-2,2)],through_or_lands=lambda x:[np.ones(len(x)),thr(x)],lines=lambda x:[np.ones(len(x)),(x.p.abs().values>=38)*1.],fields=lambda x:[np.ones(len(x)),(x.pos.values==7)*1.,(x.pos.values==8)*1.])
def fitP(fa):
    t=np.array([.35]+[0.]*(len(fa)-1)); f=lambda t:ll(A,sum(c*v for c,v in zip(t,fa))).sum()
    for _ in range(4):  # one number at a time, by the parabola through three points
        for i in range(len(t)):
            u=np.eye(len(t))[i]*.06; a,b,c=f(t-u),f(t),f(t+u); t=t+u*np.clip((a-c)/(2*(a-2*b+c)),-4,4)
    return t
base=None; r=np.random.default_rng(1)
for n,f in F.items():
    fa,fb=f(A),f(B); g=fitP(fa); a,b=ll(A,sum(c*v for c,v in zip(g,fa))),ll(B,sum(c*v for c,v in zip(g,fb)))
    if base is None: base=(a,b)
    d=b-base[1]; e=np.std([d[r.integers(0,len(d),len(d))].sum() for _ in range(200)]); print('%-17s'%n,np.round(g,2),'| 24-25 %+.1f | 2026 %+.1f (%.1f)'%((a-base[0]).sum(),d.sum(),e),flush=True)
q=Q('g4x'); x=q[(q.kind=='b2')&(q.la<10)&(q.p.abs()>=38)].copy(); x['f']=np.hypot(x.x,x.yy); x['pa']=np.degrees(np.arctan2(x.x,x.yy)).abs()
print('\nlow balls at the lines, by MLB\'s mark (degrees off center): plays, MLB went, seconds from bat to ball ours, feet MLB and ours, our angle there')
for a,b in ((38,41),(41,43),(43,45),(45,47)): z=x[x.p.abs().between(a,b,inclusive='left')]; g=z.groupby('id')[['tried','far']].first(); print('  %d to %d: %d, %.0f | %s s | %s | %s | %s'%(a,b,len(g),100*g.tried.mean(),pc(z.t,z.w,(10,50,90),'%.2f'),pc(g.far,None,(10,50,90),'%.0f'),pc(z.f,z.w,(10,50,90),'%.0f'),pc(z.pa,z.w,(10,50,90),'%.0f')))
