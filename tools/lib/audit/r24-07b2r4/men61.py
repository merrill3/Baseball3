# 7b2r4 (561), part 4: how much runners differ at the same seconds, outs and sprint speed: a runner's tries less told (all61.py's clocks, the ask and error best for each kind and out), summed; the spread left after luck (sd of the true differences, and 10th to 90th as seconds of the ask), and from one half of his plays to the other. Outs of tries the same. And arms, Savant's beside ours.   python3 -W ignore men61.py
from all61 import *
def job(k):
    x=pd.concat([frame((y,),k) for y in (2024,2025,2026)]).sort_values('id'); x['m']=new(x); out=[]
    who='batter' if TO[k]-FR[k]==TO[k] else 'run'
    for o in range(3):
        z=x[x.outs==o]
        if z.id.nunique()<40: continue
        d=Data(z); b=max((d.ll(curves(0,LUCK(k),E,a,0,.01)),E,a) for E in (.17,.25,.35,.5,.7) for a in np.arange(-.6,1.6,.1)); c=curves(0,LUCK(k),b[1],b[2],0,.01); c2=curves(.1,LUCK(k),b[1],b[2],0,.01); h,a,q=(np.bincount(d.inv,d.w*v[d.k],d.n) for v in c); h2=np.bincount(d.inv,d.w*c2[0][d.k],d.n); g=z.groupby('id').first(); g['e']=1-h; g['sl']=(h-h2)/.1; g['eo']=q/np.maximum(a+q,1e-9); g['who']=g[who] ; out.append(g[['who','e','sl','eo','tried','out','v','y']].assign(kind=k,o=o))
    return pd.concat(out)
if __name__=='__main__':
    with Pool(4) as p: D=pd.concat(p.map(job,[k for k in KIND if k!='f12'])).reset_index(drop=True)
    D=D.dropna(subset=['v']); D.to_pickle('/root/w9/men.pkl')
    # take out what speed still tells: so it is the same seconds AND the same speed
    for k,g in D.groupby('kind'): X=np.c_[np.ones(len(g)),g.v-27.5]*g.sl.values[:,None]; be=np.linalg.lstsq(X,g.tried-g.e,rcond=None)[0]; D.loc[g.index,'e']=np.clip(g.e+X@be,.001,.999); print('%-26s speed still worth %+.3f s a ft/s'%(NAME[k],be[1]))
    rng=np.random.default_rng(1); D['h']=rng.integers(0,2,len(D))
    for n,m in [('all kinds',D.kind!=''),('on the bases (hits)',D.kind.isin(['s13','s2h','d1h'])),('tag-ups',D.kind.isin(['f3h','f2t'])),('the batter',D.kind.isin(['b2','b3']))]:
        g=D[m]; g=g.assign(r=g.tried-g.e,vv=g.e*(1-g.e)); a=g.groupby('who').agg(r=('r','sum'),v=('vv','sum'),s=('sl','sum'),n=('r','size')); a=a[a.s>1.]; t=a.r/a.s; w=1/(a.v/a.s**2+.01); mu=np.average(t,weights=w)
        T=max(0,(w*((t-mu)**2-a.v/a.s**2)).sum()/w.sum())**.5; f=g[g.h==0].groupby('who')[['r','sl']].sum(); e=g[g.h==1].groupby('who')[['r','sl']].sum(); j=f.join(e,lsuffix='0',rsuffix='1',how='inner'); j=j[(j.sl0>1)&(j.sl1>1)]; c=np.corrcoef(j.r0/j.sl0,j.r1/j.sl1)[0,1]
        u=g[g.tried==1]; b=u.groupby('who').agg(o=('out','sum'),e=('eo','sum'),n=('eo','size')); b['e']*=u.out.sum()/u.eo.sum(); b=b[b.n>=20]; ov=(((b.o-b.e)**2-b.e).sum()/(b.e**2).sum()) if len(b) else np.nan
        print('%-20s %d runners: he asks this many s more or less than the rest, luck taken out: sd %.3f (10th to 90th %.2f s); half against half %.2f (%d) | outs of his tries: spread left, share of the mean, sd %.2f (%d runners with 20 tries; variance %+.3f)'%(n,len(a),T,2.56*T,c,len(j),max(0,ov)**.5,len(b),ov))
    d=pd.concat([pd.read_csv('/root/w/lb/arm-%d.csv'%y,encoding='utf-8-sig') for y in (2024,2025,2026)])
    for p in ('lf','cf','rf'): z=d[d['total_throws_'+p]>=50]; print('arms, %s: MLB 10 50 90 %s (%d seasons)'%(p,pc(z['arm_'+p],p=(10,50,90),f='%.1f'),len(z)))
