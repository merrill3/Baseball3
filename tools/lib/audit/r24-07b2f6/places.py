# 7b2f6 (567), B: three readings of where MLB's infielder has the ball: Savant's tracked point, the scorer's written place, and the race to first (outs of 100 by the seconds left for his hands, reckoned from each place; ours beside them). The place whose race looks like a pair of hands is nearer the truth.   python3 -W ignore places.py ARM-3 [YEARS=2026]
from lib66 import *; from margin import add; LB=np.array([-9,.0,.3,.5,.7,.9,1.1,1.3,1.6,2.,9])
m=mlbplays(); m['wd']=np.hypot(m.wx,m.wy).clip(20,200); w=m.copy(); w['pd']=w.wd; w['t']=tt(np.c_[w.ev,w.la,w.pd]); g=ourplays(ARM[0]); print(YR,'nobody on; third short second; seconds left, from: ',' '.join('%5.1f'%v for v in LB[:-1]))
S_={'tracked':add(m),'written':add(w),'ours':add(g)}
for t,c,e,a,b in (('-30 to 10, 50 to 80 mph',-30,10,50,80),('-30 to 10, 80 to 90',-30,10,80,90),('-30 to 10, 90 up',-30,10,90,130),('chops, 50 to 90',-91,-30,50,90)):
    print(t)
    for n,d in S_.items(): x=d[(d.b==0)&(d.la>=c)&(d.la<e)&(d.ev>=a)&(d.ev<b)]; k=np.digitize(x.left,LB)-1; print('   %-8s hits of 100 %s | share %s | middle left %.2f, met at %s'%(n,f5([wm(x.h[k==i],x.w[k==i]) if (k==i).sum()>=30 else np.nan for i in range(10)],'%5.0f'),f5([100*x.w[k==i].sum()/x.w.sum() for i in range(10)]),wq(x.left,x.w,[.5])[0],f5(wq(x.pd,x.w,P5))))
print('where they start, middle feet from home (tracked plays; ours):',' '.join('%s %s: %.0f %.0f'%(PN[p],'LR'[r],wq(m.deep[(m.pos==p)&(m.R==r)&(m.b==0)],m.w[(m.pos==p)&(m.R==r)&(m.b==0)],[.5])[0],g.deep[(g.pos==p)&(g.R==r)&(g.b==0)].median()) for p in (5,6,4,3) for r in (True,False)))
