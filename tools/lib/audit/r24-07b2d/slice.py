# Part 1.2: do our opposite flies lose as much as MLB's? By hand, so the park's two sides don't hide it: feet a ball of the same speed and launch gives up toward each line beside center (MLB's own fielded distances, homers out: only balls 88 to 96 mph, which seldom reach a fence), and homers of 100 hard flies.   python3 slice.py
from lib7d import *
T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a); D=[-45,-35,-25,-15,-5,5,15,25,35,45.01]
d,N=mlb((2024,2025,2026),la=(16,44),ev=88); d=d[~d.home_team.eq('COL')&(d.p.abs()<45)].reset_index(drop=True); d=aim(d); d['park']=parks(len(d)); o=[fly(d,far=True,Z=draws(len(d),20+i)) for i in range(2)]; d['r']=np.mean([np.where(d.out>0,x.r5,x.r) for x in o],0); h=np.mean([(fly(d,Z=draws(len(d),30+i),park=parks(len(d),40+i)).clear>=0) for i in range(4)],0); d['h']=h*1.
print('direction, middle of ten degrees: opposite to pulled',T(range(-40,41,10)))
for s,n in ((0,'right-handers'),(1,'left-handers')):
    z=d[(d.L==s)&(d.ev<96)&d.la.between(22,38)&(d.dist>200)]; X=np.c_[np.ones(len(z)),z.ev-92,z.la-30,(z.la-30)**2]; c=pd.cut(z.p,D,labels=False,right=False).values
    for nm,y in (("MLB",z.dist.values),('ours',z.r.values)): A=np.c_[np.stack([(c==i)*1. for i in range(9)],1),X[:,1:]]; b=np.linalg.lstsq(A,y,rcond=None)[0]; print('%-14s feet, 92 mph at 30, %-5s'%(n,nm),T(b[:9]))
    z=d[(d.L==s)&(d.ev>=98)&d.la.between(20,40)]; c=pd.cut(z.p,D,labels=False,right=False); g=z.groupby(c); print('%-14s homers of 100 hard flies, MLB'%n,T(100*g.hr.mean())); print('%-14s                          ours'%'',T(100*g.h.mean())); print('%-14s         one standard error    '%'',T(100*np.sqrt(g.hr.mean()*(1-g.hr.mean())/g.size())),'balls',g.size().tolist())
