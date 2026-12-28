# 7b2f6c (574), 3: who has a chop, and where: the pitcher's and the catcher's shares of 100 by speed and launch, and feet from home and degrees where they have it (10 25 50 75 90); MLB as written, ours as had.   python3 -W ignore pc.py ARM .. [YEARS=2026]
from lib66 import *; P=[.1,.25,.5,.75,.9]
def sets(): m=real(YR); m['r_']=np.hypot(m.wx,m.wy); m['g_']=np.degrees(np.arctan2(m.wx,m.wy)); yield 'MLB',m
def our(a): o=toss(a,YR); o['r_']=np.hypot(o.x,o.yy); o['g_']=np.degrees(np.arctan2(o.x,o.yy)); return o
if __name__=='__main__':
    F_=dict(sets()); F_.update({a:our(a) for a in ARM}); print(YR)
    for a,b in ((0,50),(50,65),(65,80),(80,95)):
        for c,e in ((-91,-60),(-60,-45),(-45,-30),(-30,10)):
            for n,d in F_.items():
                z=d[(d.ev>=a)&(d.ev<b)&(d.la>=c)&(d.la<e)]; p,k=z[z.pos==1],z[z.pos==2]; i=z[z.pos.between(3,6)]; q=lambda x,c:f5(x[c].quantile(P)) if len(x)>=30 else '-'
                print('%3d-%3d mph %3d to %3d %-5s n %6d | P %4.1f ft %s deg %s hits %3.0f | C %4.1f ft %s hits %3.0f | an infielder %4.1f, hits %3.0f | all hits %3.0f'%(a,b,c,e,n,len(z),100*len(p)/len(z),q(p,'r_'),q(p,'g_'),100*p.hit.mean() if len(p)>29 else -1,100*len(k)/len(z),q(k,'r_'),100*k.hit.mean() if len(k)>29 else -1,100*len(i)/len(z),100*i.hit.mean(),100*(z.hit>0).mean()))
