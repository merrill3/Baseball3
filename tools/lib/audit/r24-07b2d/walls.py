# How does Savant write the distance of a ball off the wall: where it hit, or carried on to the ground? Dead center (within 7 degrees), feet past the park's own center fence, by what the ball became; ours both ways.   python3 walls.py
import lib7d as L7; from own import *
K,fe1,wa1=setparks('angle'); ix={k:i for i,k in enumerate(K)}; L7.FE,L7.WA,L7.AIR=fe1,wa1,np.ones(len(K))
d,N=mlb((2024,2025,2026),la=(18,42),ev=94); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.p.abs()<7)&d.home_team.ne('AZ')].reset_index(drop=True); d=aim(d); n=len(d); pk=np.array([ix['%s %d'%(t,q)] for t,q in zip(d.home_team,d.y)]); f=fe1[pk,np.clip(((np.where(d.L>0,d.p,-d.p)+45)*4).round().astype(int),0,360)]; X=np.arange(-30,41,5.); x=d.dist.values-f; T=lambda a:' '.join('%4.0f'%v for v in a); H=lambda v:np.histogram(v,X)[0]
print('ft past the fence from',X[:-1]); print('MLB all     ',T(H(x))); [print('MLB %-8s'%t,T(H(x[k]))) for t,k in (('homers',d.hr>0),('caught',d.out>0),('hits in',(d.hr<1)&(d.out<1)))]
S=[fly(d,park=pk,Z=draws(n,70+i)) for i in range(6)]
for t,g in (('at the wall',lambda o:np.where(o.clear>=0,o.r,np.where(o.clear==-1,np.minimum(f,o.r),np.where(d.out>0,o.r5,o.r)))),('to the ground',lambda o:o.r.values)): print('ours',t.ljust(14),T(np.mean([H(g(o)-f) for o in S],0)),'| homers',T(np.mean([H((g(o)-f)[o.clear>=0]) for o in S],0)))
