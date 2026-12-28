# 7b2g4 part 3c: rise and from (and fall) fitted on MLB's even games: the share of touched balls that are low, by where the bat points, both hands; never on the shape.   python3 -W ignore fitrise.py BASE ARM:rise:from:fall ..
from low import *; A=[a.split(':') for a in AR4[1:]]; S=[104]
def y(d): 
    o=[]
    for R in (True,False): q=d[d.R==R]; o+=list(row(q)[:7])
    return np.array(o)
e=m[ev_]; T0=y(e); w=[]
for R in (True,False): q=e[(e.R==R)&(e.c>0)&e.la.notna()]; g=np.digitize(q.ad,D[1:-1]); w+=[(g==i).mean() for i in k]
w=np.sqrt(np.array(w)); Y=[]; P=[]
for n,*p in A: Y.append(y(oursT(n,S))); P.append([float(v) for v in p])
Y,P=np.array(Y),np.array(P); X=np.c_[np.ones(len(P)),P-P[0]]; use=[0]+[i for i in range(1,4) if np.ptp(P[:,i-1])>0]; B=np.linalg.lstsq(X[:,use],Y,rcond=None)[0]
for v in (use[1:],):
    J=B[1:].T; r=T0-B[0]; s=np.linalg.lstsq(J*w[:,None],r*w,rcond=None)[0]; print('words',['rise','from','fall'],'moved',[i-1 for i in v],'by',s,'-> from base',P[0]); print('misfit before %.2f after %.2f of 100 (weighted)'%(np.sqrt((r*r*w*w).sum()/2),np.sqrt(((r-J@s)**2*w*w).sum()/2)))
    s1=(J[:,0]*w*w*r).sum()/((J[:,0]*w)**2).sum(); print('rise alone by',s1,'after %.2f'%np.sqrt(((r-J[:,0]*s1)**2*w*w).sum()/2))
