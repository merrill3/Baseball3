# 7b2f9 (651): the charging rule fitted to MLB's shares by pair, held or not, and tenth, on our men's real starts (MLB's scatter: arm tight), read back on usual starts as MLB's are.   python3 -I -W ignore fitw.py
import sys,json; sys.path.insert(0,'.'); from lib651 import *
from scipy.optimize import minimize
o,t,d=ours('tight'); k=(o.thru&(o.la<9.5)).values; S=np.stack([np.c_[o['x%d'%p],o['y%d'%p]] for p in (3,4,5,6)],1)[k]; o=o[k]; th=d[k][:,17]; th=np.where(th<-90,dg(o.x,o.y),th); st=state(o.bases); L=o.L.values.astype(int); U=np.zeros_like(S)
for a in (0,1):
    for b in (0,1): m=(L==a)&(st==b); U[m]=S[m].mean(0)
g,l,r,u=fold(U,th); D=shares(); ok=(g>=1)&(g<=3); n=np.zeros((4,2,10)); np.add.at(n,(g[ok],st[ok],u[ok]),1)
def tab(w): c=fitted(S,th,1,w); R=np.zeros((4,2,10)); np.add.at(R,(g[ok],st[ok],u[ok]),(c==r)[ok]*1.); return R/np.maximum(n,1)
f=lambda w:(np.where(n>=20,(tab([1.,*np.abs(w)])-D)**2*n,0)).sum()/n.sum()
best=min((minimize(f,[a,a,a,s],method='Nelder-Mead',options=dict(maxiter=140)) for a,s in ((1.,8.),(.8,4.))),key=lambda z:z.fun); w=[1.,*np.abs(best.x)]; json.dump(w,open('/root/w/fitw.json','w')); T=tab(w)
print('weights 1B 2B 3B SS %s, wobble %.1f ft; shares missed by, root mean square: %.3f (nearest by feet %.3f)'%(' '.join('%.2f'%v for v in w[:4]),w[4],best.fun**.5,f([1,1,1,0.01])**.5))
for a,nm in ((1,'third to short'),(2,'short to second'),(3,'second to first')):
    for s in (0,1): print('  %-16s %s  MLB %s | fitted %s'%(nm,'held' if s else 'open',' '.join('%3.0f'%(100*v) for v in D[a,s]),' '.join('%3.0f'%(100*v) for v in T[a,s])))
