# 7b2f2, 1.2 to 1.4 (causes B, C, D): the runners as a clock. At one place, share of hits that are doubles up against the batter's seconds to second (ours: box + 180 ft + the turn at his sprint speed) = logistic((have - seconds) / width): `have` is the seconds until the ball is back at second, as the batters judge it. MLB | ours, read alike; then ours' own parts, and outs at second of 100 tries.   python3 -W ignore clock.py NAME [YEARS]
from lib import *; n=sys.argv[1]; Y=[int(y) for y in (sys.argv[2] if len(sys.argv)>2 else '2024,2025').split(',')]; L=mlb(); O=ours(n,L); O['y']=L.y.values[O.i.astype(int)]; O['rr']=np.hypot(O.x,O.y_)
def Tb(v,R): v=np.asarray(v,float); return .525-.0345*(v-27.5)-np.where(R,0,.12)+v/20+(180-v*v/40)/v+.12
def fit(T,x,it=60):   # logistic by Newton: have, width, error of have
    T=np.asarray(T,float); x=np.asarray(x,float); c=T.mean(); A=np.c_[np.ones(len(T)),T-c]; b=np.array([0.,-3.])
    for _ in range(it):
        p=1/(1+np.exp(-np.clip(A@b,-30,30))); W=p*(1-p)+1e-9; S=(A*W[:,None]).T@A+np.diag([1e-6,.02]); b=b+np.linalg.solve(S,A.T@(x-p)-np.array([0,.02*(b[1]+3)]))
    V=np.linalg.inv(S); have=c-b[0]/b[1]; g=np.array([-1/b[1],b[0]/b[1]**2]); return have,-1/b[1],np.sqrt(g@V@g)
M=L[L.y.isin(Y)&(L.b==0)&(L.h>0)&(L.pos>=7)&(L.la<14)&L.v.notna()].copy(); M['rr']=M.far; M['w']=M.p
H=O[O.y.isin(Y)&(O.b==0)&(O.la<14)&(O.h>0)&(O.pos>=7)&O.v.notna()].copy(); H['w']=H.sp
print('feet from home, by where picked up | MLB: have (error) width, doubles up, balls, outs at second of 100 tries | ours: have width doubles balls | ours own parts: ball had at, his feet, back at second (tag in), batter there')
for t,a,b in (('left line',-47,-42),('left',-42,-38),('left',-38,-32),('left gap',-24,-12),('center',-12,12),('right gap',12,24),('right',32,38),('right',38,42),('right line',42,47)):
    for lo,hi in ((150,225),(225,250),(250,275),(275,300),(300,325),(325,420)):
        m,o=[d[(d.w>=a)&(d.w<b)&(d.rr>=lo)&(d.rr<hi)] for d in (M,H)]; r='%-10s %3d %3d  %3d-%3d '%(t,a,b,lo,hi)
        if len(m)<25: continue
        x=(m.h>1)|m.out2; f=fit(Tb(m.v,m.R),x); r+='| %5.2f (%.2f) %.2f  %3.0f  %4d  %4.1f '%(*[f[k] for k in (0,2,1)],100*(m.h>1).mean(),len(m),100*m.out2.sum()/max(1,x.sum()))
        if len(o)>=20: f=fit(Tb(o.v,o.R),o.h>1); r+='| %5.2f (%.2f) %.2f  %3.0f  %4d | %5.2f %4.0f %5.2f %5.2f'%(*[f[k] for k in (0,2,1)],100*(o.h>1).mean(),len(o),o.t.median(),o.ft.median(),o.back.median(),o.bat.median())
        print(r)
for t,f in (('by the lines (38 and beyond)',lambda d:d[d.w.abs()>=38]),('inside',lambda d:d[d.w.abs()<38])): m=f(M); x=((m.h>1)|m.out2).sum(); print('outs at second of 100 tries, %s: %.1f of %d'%(t,100*m.out2.sum()/x,x))
