# 7b2f6 (question 11): the 4 ft at third split by the batter's hand, by speed, and by how OUR balls through are charged (d: by direction as Savant's shares, the gate's way; n: to whoever came nearest); and a control: MLB's own balls through charged OUR way (drawn by direction), which shows what the charging alone makes.   python3 -W ignore q11.py ARM-3 [YEARS=2026]
from lib66 import *; import lib43; from scipy.optimize import minimize,minimize_scalar
m=mlbplays(); G0=ourplays(ARM[0]); o=toss(ARM[0],YR); nn=asked(o,own=True); nn['w']=1.; nn=clock(nn); nn=nn[nn.who>=2]
# MLB's plays with the balls through given out again: the man by lib43's shares, his start drawn from MLB's starts at that position and hand
M2=m.copy(); r=np.random.default_rng(9); t=M2.thru.values.astype(bool); C=lib43.charge(); u=r.random(len(M2)); P=3+(u[:,None]>C[ck(M2.R,M2.dp,M2.ev)]).sum(1).clip(0,3); P=np.where(t,P,M2.pos).astype(int); ds,deep=M2.ds.values.copy(),M2.deep.values.copy()
for p in (3,4,5,6):
    for R in (True,False):
        k=np.where(t&(P==p)&(M2.R.values==R))[0]; src=np.where((M2.pos.values==p)&(M2.R.values==R))[0]; w=M2.w.values[src]; j=r.choice(src,len(k),p=w/w.sum()); ds[k],deep[k]=M2.ds.values[j],M2.deep.values[j]
M2['pos']=P; M2['ds']=ds; M2['deep']=deep; M2['feet']=deep*np.sin(np.radians(M2.dp-ds)); M2['tline']=tt(np.c_[M2.ev,M2.la,deep*np.cos(np.radians(M2.dp-ds))])
B=lambda f,t:np.c_[np.ones(len(f)),f,f*f/100,t,t*t,f*t]; ll=lambda z,y,w:np.sum(w*(np.logaddexp(0,z)-y*z)); Rn=np.random.default_rng(5)
def shift(base,x,p,s,k):
    c=lambda d:d[(d.pos==p)&k(d)&(d.tline>=.8)&(d.tline<1.6)&(s*d.feet>=6)&(s*d.feet<27)]; F=lambda d:((s*d.feet).values,d.tline.values,1.-d.thru.astype(float).values,d.w.values.astype(float)); f,t,y,w=F(c(base)); X=B(f,t)
    th=minimize(lambda q:ll(X@q,y,w),np.zeros(6),jac=lambda q:X.T@(w*(1/(1+np.exp(-X@q))-y)),method='BFGS').x; D=F(c(x)); n=len(D[0]); sh=lambda D:minimize_scalar(lambda k:ll(B(D[0]+k,D[1])@th,D[2],D[3]),bounds=(-15,15),method='bounded').x
    v=[sh(tuple(z[i] for z in D)) for i in (Rn.integers(0,n,n) for _ in range(100))]; return '%+5.1f (%+.1f %+.1f) n %4d'%(sh(D),*np.percentile(v,[10,90]),n)
if __name__=='__main__':
    print(YR,'feet farther than MLB at the same seconds (10 and 90 of plays drawn again) | d: our balls through charged by direction | n: to the nearest | c: no fielder of ours at all: MLB\'s own plays, balls through charged by direction, against MLB\'s as Savant charges them')
    S=((5,'3B hole',1),(5,'3B line',-1),(6,'SS hole',-1),(6,'SS middle',1),(4,'2B middle',-1),(4,'2B first',1))
    K=(('85 up, all',lambda d:d.ev>=85),('85 up, vs R',lambda d:(d.ev>=85)&d.R),('85 up, vs L',lambda d:(d.ev>=85)&~d.R),('85 to 98',lambda d:(d.ev>=85)&(d.ev<98)),('98 up',lambda d:d.ev>=98))
    for t,k in K:
        for p,n,s in (S if t=='85 up, all' else S[:2]): print('  %-12s %-9s d %s | n %s | c %s'%(t,n,shift(G0,m,p,s,k),shift(nn,m,p,s,k),shift(M2,m,p,s,k)))
