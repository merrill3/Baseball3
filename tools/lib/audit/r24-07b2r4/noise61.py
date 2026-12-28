# 7b2r4 (561): why the clock's seconds sort doubles badly. Tries of 100 and outs of 100 tries by our seconds (joint clocks, a play's own mean), off the wall or not, by field; and what the plays' own words and launch still tell beside them.   python3 -W ignore noise61.py
from fit61 import *
q=pd.read_pickle('/root/w9/q.pkl'); print(list(q.columns))
for k in ('b3','d1h','s2h','b2'):
    P=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=.25,rel=.12+{2:0,3:.05,4:.42}[TO[k]]); x=q[(q.kind==k)&(q.full==0)&((q.outs==2)|(k[0]=='b'))].copy(); x['m']=spare(x,P)
    for c in ('m','t','D','wall','landr','charged'): x['_'+c]=x[c]*x.w
    g=x.groupby('id'); d=g[['tried','out','v','ev','la','pos','far' if 'far' in x else 'v','p','outs']].first() if 'ev' in x else g[['tried','out','v','la','pos','p','outs']].first()
    for c in ('m','t','D','wall','landr','charged'): d[c]=g['_'+c].sum()
    d['sd']=np.sqrt(np.maximum(0,(x.m**2*x.w).groupby(x.id).sum()-d.m**2)); print('\n%s: %d plays; our seconds %s; spread of a play over our tosses, middle %.2f; between plays %.2f'%(NAME[k],len(d),pc(d.m),d.sd.median(),d.m.std()))
    for n,z in (('all',d),('off the wall in most tosses',d[d.wall>.5]),('not',d[d.wall<.1]),('left',d[d.pos==7]),('center',d[d.pos==8]),('right',d[d.pos==9])):
        s='  %-28s'%n
        for a,b in ((-9,-2),(-2,-1.5),(-1.5,-1),(-1,-.5),(-.5,0),(0,.5),(.5,1),(1,1.5),(1.5,2),(2,9)):
            y=z[(z.m>a)&(z.m<=b)]; s+=' %s:%d %3.0f %2.0f |'%(a,len(y),100*y.tried.mean() if len(y) else 0,100*y.out.sum()/max(1,y.tried.sum()))
        print(s)
