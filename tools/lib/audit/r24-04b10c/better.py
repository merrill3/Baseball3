# 4b10c: are better hitters fooled less by how high a pitch seems? The share refitted for thirds of hitters, sorted on the other half of the days.   python3 better.py CACHE BATS.json
from fit import *
d=load(sys.argv[1]); d['h']=(d.game_pk.rank(method='dense').astype(int)%2); off=(np.abs(d.x)>.83)|(d.z<1.6)|(d.z>3.5); near=np.hypot(np.maximum(np.abs(d.x)-.83,0),np.maximum(np.maximum(1.6-d.z,d.z-3.5),0))<1
def go(nm,m,v):
    q=d[m].assign(v=v[m]); q['w']=q.v-q.groupby(['t','b','s']).v.transform('mean'); g=q.groupby(['batter','h']).w.agg(['mean','size']).unstack(); g=g[(g['size']>=60).all(axis=1)]['mean']; print(nm,'halves agree',round(g[0].corr(g[1]),2),'hitters',len(g))
    c=pd.concat([pd.qcut(g[1-h],3,labels=False).rename('q').reset_index().assign(h=h) for h in (0,1)]); e=d.merge(c,on=['batter','h'])
    for k in range(3):
        s=Fit(e[e.q==k],J=sys.argv[2],n=160000); ch=G[s.t]==2
        def mk(p): h=s.z+p[0]*(s.Fm-p[1]); h=np.where(h<1.6,1.6-(1.6-h)*np.array([.57,.78,.85])[s.k],np.where(h>2.55,h+.26*ch,h)); return h,h
        s.run('   third %d (0 lowest)'%k,[.28,2.1],mk)
go('chases',off&near,d.sw); go('misses a swing',d.sw>0,d.miss.astype(float))
