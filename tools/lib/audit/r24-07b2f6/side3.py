# 7b2f6c (574), 4: how much farther (feet) our fielder reaches than MLB's at the same seconds, side by side: a smooth curve of balls stopped by feet and seconds on ours, then the one shift in feet that fits MLB's plays; MLB's plays drawn again 200 times; control: our own plays from the other half, shift 0.   python3 -W ignore side3.py ARM-3 [YEARS=2026]
from lib66 import *; from scipy.optimize import minimize,minimize_scalar
m,g=mlbplays(),ourplays(ARM[0]); print(YR,'feet our man reaches farther than MLB\'s at the same seconds (85 mph up, .8 to 1.6 s, 6 to 27 ft aside), 10 50 90 of plays drawn again; control'); R=np.random.default_rng(5)
B=lambda f,t:np.c_[np.ones(len(f)),f,f*f/100,t,t*t,f*t]
def ll(z,y,w): return np.sum(w*(np.logaddexp(0,z)-y*z))
for p,n,s in ((5,'3B toward the hole',1),(5,'3B toward the line',-1),(6,'SS toward the hole',-1),(6,'SS toward the middle',1),(4,'2B toward the middle',-1),(4,'2B toward first',1)):
    c=lambda d:d[(d.pos==p)&(d.ev>=85)&(d.tline>=.8)&(d.tline<1.6)&(s*d.feet>=6)&(s*d.feet<27)]; x,o=c(m),c(g); h=R.random(len(o))<.5; F=lambda d:((s*d.feet).values,d.tline.values,(~d.thru.astype(bool)).values*1.,d.w.values.astype(float))
    f,t,y,w=F(o[h]); X=B(f,t); th=minimize(lambda q:ll(X@q,y,w),np.zeros(6),jac=lambda q:X.T@(1/(1+np.exp(-X@q))-y),method='BFGS').x
    sh=lambda D:minimize_scalar(lambda k:ll(B(D[0]+k,D[1])@th,D[2],D[3]),bounds=(-15,15),method='bounded').x
    D=F(x); k=len(x); bs=[sh(tuple(v[i] for v in D)) for i in (R.integers(0,k,k) for _ in range(200))]; print('  %-22s %+5.1f (%s) of %d plays | control %+.1f'%(n,sh(D),' '.join('%+.1f'%v for v in np.percentile(bs,[10,50,90])),k,sh(F(o[~h]))))
