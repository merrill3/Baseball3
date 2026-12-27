# Does a ball's carry follow the bat's climb (attack angle) in MLB as it does in our flight? Slope of distance on attack at like speed, launch and direction, by part of the field; MLB's own readings, and our flight on the same balls. Balls that can't reach the fence only (no choosing by fate).   python3 climb.py
from lib7d import *
T=lambda a,w=6,k=2:' '.join('%*.*f'%(w,k,x) for x in a)
for Y in ((2024,),(2025,),(2026,),(2024,2025)):
    d,N=mlb(Y); d=d[d.attack_angle_ok if 'attack_angle_ok' in d else d.aa.between(-20,40)]; d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>150)&d.la.between(18,45)&(d.ev>=88)].reset_index(drop=True); d=aim(d); n=len(d); o=[fly(d,far=True,Z=draws(n,5+i)) for i in range(3)]; d['r']=np.mean([np.where(d.out>0,x.r5,x.r) for x in o],0); d['D']=pd.cut(d.p,D6,labels=False)
    fen=np.interp(d.p.abs(),[0,12,25,38,45],[402,388,368,346,330]); d=d[d.r<fen-8] if 0 else d
    for nm,k in (('88 to 98',d.ev<98),('98 up',d.ev>=98)):
        a,b,e=[],[],[]
        for D in range(6):
            q=d[k&(d.D==D)]; X=np.c_[np.ones(len(q)),q.aa,q.ev,q.la,q.la**2,q.la**3,q.ev*q.la,q.p,q.p**2,q.bat_speed.fillna(q.bat_speed.mean())*0,q.out]; X=X[:,[0,1,2,3,4,5,6,7,8,10]]; f=lambda y:np.linalg.lstsq(X,y,rcond=None)[0]; c=f(q.dist.values); r=q.dist.values-X@c; e.append(r.std()*np.sqrt(np.linalg.pinv(X.T@X)[1,1])); a.append(c[1]); b.append(f(q.r.values)[1])
        print(Y,'%-9s feet a degree of climb, opposite to pulled: MLB'%nm,T(a),'(+-',T(e,4),') | ours',T(b))
