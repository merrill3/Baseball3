# 7b2f2: the ramp's height in our own seconds, from Savant's estimate only. For each step of the angle: the seconds that take our runners from Savant's estimate (mended for its own bend, a figure of each kind of play as a whole) to what MLB's did. That is what the angle does that the distances don't tell; its level is nothing by the mending, so only its growth is read. Errors by drawing the plays again. Then one line through the steps for each pair of ends: height, error, misfit.   python3 -W ignore height.py
from lib48 import *
E=[0,20,40,60,80,100,120,181]; Ro=np.random.default_rng(4); G=[]
def rest(q,k,m,w,f): 
    out=[]
    for y in (f['exp'],f['tr']):
        z=np.average(y,weights=w); a,b=-3.,5.
        for _ in range(20): c=(a+b)/2; a,b=(c,b) if np.average(go(q,k,m,c),weights=w)<z else (a,c)
        out.append((a+b)/2)
    return out[1]-out[0]
print('seconds beyond the distances, by the angle: '+' '.join('%14s'%('%d-%d'%x) for x in zip(E,E[1:])))
for k,n,f in (('b2','low',lambda d:d.low==1),('b2','14 up',lambda d:d.low==0),('s13','low',lambda d:d.low==1),('s2h','low',lambda d:d.low==1)):
    D=side('six',k,lambda d:d); D=D[f(D)]; m0=clock(D,k,(0,180,0,0)); D=D[np.isfinite(m0)]; m0=m0[np.isfinite(m0)]; r=[]
    for i,(u,v) in enumerate(zip(E,E[1:])):
        s=((D.A>=u)&(D.A<v)).values; q=D[s]; m=m0[s]
        if len(q)<60: r.append((np.nan,np.nan)); continue
        c=rest(q,k,m,q.w.values,q); h=[]
        for _ in range(14): j=Ro.integers(0,len(q),len(q)); z=q.iloc[j]; h.append(rest(z,k,m[j],z.w.values,z))
        r.append((c,max(.02,np.std(h)))); G.append((k+n,q.A.values,c,max(.02,np.std(h))))
    print('%-5s %-38s'%(k,n)+' '.join('%14s'%('%+.2f (%.2f)'%x if x[0]==x[0] else '.') for x in r))
K=sorted(set(g[0] for g in G)); print('\none ramp: height in seconds (error), misfit (chi square) over %d steps, by ends; all four together, then each'%len(G))
def line(H,a,b,ks):
    X=np.array([[*(1.*(g[0]==k) for k in ks),share(g[1],a,b).mean()] for g in H]); y=np.array([g[2] for g in H]); w=1/(np.array([g[3] for g in H])**2+.05**2); V=np.linalg.inv((X*w[:,None]).T@X); c=V@(X.T@(w*y)); return c[-1],V[-1,-1]**.5,(w*(y-X@c)**2).sum()
for a,b in ((0,105),(15,90),(15,105),(15,120),(30,105),(30,120),(45,105),(45,120),(60,105),(60,120),(0,180)): print('  %3d to %3d: '%(a,b)+'%.2f (%.2f) %5.1f'%line(G,a,b,K)+' | '+' | '.join('%s %.2f (%.2f) %5.1f'%((k,)+line([g for g in G if g[0]==k],a,b,[k])) for k in K))
