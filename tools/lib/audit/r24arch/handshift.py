# 4c: does the pitcher's hand work like a sideways shift of the pitch? For each outcome, the curve by place (inside +, feet) is fitted once with the opposite hand's pitches moved by d feet and lifted by c;
# the hitters held. One d for misses, squared up, bat speed and exit speed = one rule. And: does the ball's crossing angle at the plate (degrees) carry it within one hand? (state.md 533a).   python3 -I handshift.py LIBDIR DIR@years
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *
x,_,y=sys.argv[2].partition('@'); D=load(x,[int(k) for k in y.split(',')]); D=D[(D.t>=0)&~D.switch&D.z.between(.8,4.2)&D.in_.between(-1.6,1.6)]; D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915)
OUT=(('misses',lambda q:q.miss.values*100.,lambda q:q.sw.values),('squared up',lambda q:q.sq.values*1.,lambda q:(q.X&q.sq.notna()&(q.bs>50)).values),('exit speed',lambda q:q.ev.values*1.,lambda q:(q.X&q.ev.notna()).values),('swing at it',lambda q:q.sw.values*100.,lambda q:np.ones(len(q),bool)),('fouls a touch',lambda q:q.foul.values*100.,lambda q:(q.sw&~q.miss).values))
def base(x,z,t,s):
    xx=np.stack([np.ones_like(x),x,x**2,x**3,x**4],1); zz=np.stack([np.ones_like(z),z,z**2,z**3],1); F=[(xx[:,:,None]*zz[:,None,:]).reshape(len(x),-1)]
    for k in range(8): i=(t==k)*1.; F+=[(i*1)[:,None],(i*x)[:,None],(i*x*x)[:,None],(i*z)[:,None],(i*z*z)[:,None]]
    for k in (1,2): F.append(((s==k)*1.)[:,None])
    return np.concatenate(F,1)
def fit(q,w,v,ds,free=True):
    o=(~q.same.values)*1.; u=pd.factorize(q.u)[0]; W=np.bincount(u,w); best=None; R=[]
    dm=lambda M:(M-(np.stack([np.bincount(u,w*M[:,j]) for j in range(M.shape[1])],1)/W[:,None])[u]) if M.ndim==2 else M-(np.bincount(u,w*M)/W)[u]
    y=dm(v)
    for d in ds:
        F=base(q.in_.values+d*(o-.5),q.z.values-2.5,q.t.values,q.s.values); F=np.concatenate([F]+([o[:,None]] if free else []),1); F=dm(F); A=(F*w[:,None]).T; b=np.linalg.lstsq(A@F,A@y,rcond=1e-9)[0]; e=y-F@b; R.append(((w*e*e).sum(),b[-1]))
    r=np.array([a for a,_ in R]); s2=r.min()/w.sum(); p=np.polyfit(ds,r,2); d0=-p[1]/2/p[0]; se=np.sqrt(s2*(w*w).sum()/w.sum()/p[0]); c=np.polyval(np.polyfit(ds,[b for _,b in R],2),d0); return d0,se,c,r[np.argmin(np.abs(np.array(ds)))]-np.polyval(p,d0)
ds=np.array([-.1,0,.1,.2,.3,.4,.5])
from multiprocessing import Pool
def job(a):
    L,j,g=a; q=D[D.L==L]; w,_=hold(q); f=OUT[j]; i=(w>0)&f[2](q)&(np.isin(q.t.values,g) if g else True); q=q[i]; w=w[i]; w=w/w.mean(); v=f[1](q); r0=fit(q,w,v,ds); return a,r0,((v*w)[~q.same.values].sum()/w[~q.same.values].sum()-(v*w)[q.same.values].sum()/w[q.same.values].sum()),len(q)
G=[('all',None),('four-seam',[0]),('sinker',[1]),('cut, slide, sweep',[2,3,4]),('curve',[5]),('change, split',[6,7])]
if __name__=='__main__':
    J=[(L,j,g) for L in (True,False) for j in range(5) for _,g in G]
    with Pool(4) as P: R=P.map(job,J,chunksize=1)
    print('shift d in feet toward the batter for the opposite hand (all of it, opposite less same), and what is left at the same shifted place (c)')
    for (L,j,g),r,raw,n in R: print('%-5s %-14s %-18s d %+.2f±%.2f ft | left over %+.2f | plain gap %+.2f | n %d'%('left' if L else 'right',OUT[j][0],[a for a,b in G if b==g][0],r[0],r[1],r[2],raw,n))
