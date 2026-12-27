# 7b2a, for the build: (1) does the place along the bat tell the direction once the bat's direction is known (MLB)? (2) how far our own flight turns a ball after the bat.   python3 carry7.py
from lib7 import *
m=mlb(); m=m[m.la.notna()&m.fair&m.ad.between(-20,8)&m.aa.notna()].copy(); ix=np.abs(m.intercept_ball_minus_batter_pos_x_inches); m['ix']=ix; print('ix median',ix.median(),'iy',m.intercept_ball_minus_batter_pos_y_inches.median())
m=m[m.ix.notna()&m.ins.notna()&m.p.notna()&m.z.notna()]; X=np.c_[np.ones(len(m)),m.intercept_ball_minus_batter_pos_y_inches-30,m.ins,m.z-2.4]; b=np.linalg.lstsq(X,m.ix,rcond=None)[0]; e=m.ix-X@b; print('place = %.1f %+.2f an inch out %+.2f a foot inside %+.2f a foot up, left over sd %.2f'%(*b,e.std())); m['zA']=e/e.std()
for n,a,bb in KIND:
    q=m[(m.la>=a)&(m.la<bb)]; Y=np.c_[np.ones(len(q)),q.ad,q.u.clip(-60,60),np.maximum(q.u,0),q.ins,q.zA]; c=np.linalg.lstsq(Y,q.p,rcond=None)[0]; Y2=np.c_[Y,1-0*q.zA*0]; print(n,'degrees a SD of the place, bat held: %.2f; bat slope %.2f; without the bat held %.2f'%(c[5],c[1],np.linalg.lstsq(np.c_[np.ones(len(q)),q.u,q.ins,q.zA],q.p,rcond=None)[0][3]),'ad on zA %.2f'%np.polyfit(q.zA,q.ad,1)[0])
o=ours('/root/w/rec/now-104.f32','/root/w/rec/now-105.f32'); o=o[o.r>0]
print('ours: degrees turned after the bat (median), by direction off the bat, fair balls'); P=np.arange(-45,46,10); print('launch      '+' '.join('%6d'%(p+5) for p in P[:-1]))
f=o[o.fair]; f=f.assign(d=f.p-f.p0)
for a,b_ in ((-80,-20),(-20,-5),(-5,0),(0,5),(5,10),(10,15),(15,20),(20,25),(25,35),(35,50)):
    q=f[f.la.between(a,b_)]; print('%4d..%-4d '%(a,b_),' '.join('%6.1f'%q.d[q.p0.between(x,x+10)].median() if q.p0.between(x,x+10).sum()>60 else '     .' for x in P[:-1]),'sd %.1f'%(q.d-q.groupby((q.p0//5)).d.transform('mean')).std())
q=f[f.la.between(12,40)]; print('turn on speed:',np.polyfit(q.ev,q.d*np.sign(q.p0),1))
# (3) the turn told from where the ball ends: D(p, launch) = T(launch) x v / sqrt(1 + v^2), v = (p - at) / W
from scipy.optimize import least_squares
KL=np.array([-30,-10,-4,0,4,8,12,16,24,40,60.]); q=f[f.la.between(-40,65)].sample(60000,random_state=1); D=lambda x,p,la:np.interp(la,KL,x[2:])*((p-x[0])/x[1])/np.sqrt(1+((p-x[0])/x[1])**2)
r=least_squares(lambda x:D(x,q.p.values,q.la.values)-q.d.values,[10,20,0,1,3,4,6,10,14,16,17,17,17],loss='soft_l1'); print('turn: at %.1f, W %.1f'%tuple(r.x[:2]),dict(zip(KL.astype(int).tolist(),r.x[2:].round(2).tolist())),'left over sd %.2f, mean %.2f'%((D(r.x,q.p.values,q.la.values)-q.d.values).std(),(D(r.x,q.p.values,q.la.values)-q.d.values).mean()))
