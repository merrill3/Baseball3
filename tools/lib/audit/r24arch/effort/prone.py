# Do the same pitchers keep missing time? Proxy: 45+ days between outings inside a season, came back the same season to throw 100+ more pitches (so mostly not a demotion of a fringe arm); or no return. Read for pitchers with 1,500+ pitches over two seasons before.
import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
def f(p): return pd.read_csv(p,sep='\t',usecols=['game_date','pitcher']).groupby(['pitcher','game_date']).size().rename('n').reset_index()
if __name__=='__main__':
    with P(4) as e: d=pd.concat(e.map(f,glob.glob('/root/b3-audit/cache/pitches-*.tsv.gz')+glob.glob('/root/b3-audit/cache-v3/pitches-*.tsv.gz')))
    d['date']=pd.to_datetime(d.game_date); d['y']=d.date.dt.year; d=d.groupby(['pitcher','y','date']).n.sum().reset_index().sort_values(['pitcher','date'])
    R=[]
    for y,g in d.groupby('y'):
        a,b=g.date.min(),g.date.max()
        for p,h in g.groupby('pitcher'):
            t=[a,*h.date,b]; gaps=np.diff(np.array(t,dtype='datetime64[D]')).astype(int); R.append((p,y,h.n.sum(),gaps.max(),sum(x-6 for x in gaps if x>=30)))
    r=pd.DataFrame(R,columns=['p','y','n','gap','lost']); full=pd.MultiIndex.from_product([r.p.unique(),range(2021,2027)],names=['p','y']); r=r.set_index(['p','y']).reindex(full); r['n']=r.n.fillna(0); r=r.reset_index()
    r['big']=(r.gap>=45)*1.; rng=np.random.default_rng(1)
    w=r.pivot(index='p',columns='y',values=['n','big','gap'])
    out=[]
    for y in range(2023,2026):
        q=(w.n[y-2]>=700)&(w.n[y-1]>=700)&(w.n[y]>0)&(w.n[y+1]>0) # regulars before; still in MLB both years
        out.append(pd.DataFrame({'p':w.index[q],'m0':w.big[y][q].values,'m1':w.big[y+1][q].values}))
    o=pd.concat(out); print('pairs',len(o),'pitchers',o.p.nunique())
    A=lambda o:(o[o.m0==1].m1.mean(),o[o.m0==0].m1.mean()); a,b=A(o); ids=o.p.unique(); G={p:g for p,g in o.groupby('p')}
    bs=[A(pd.concat([G[p] for p in rng.choice(ids,len(ids))])) for _ in range(400)]; rr=[x/y for x,y in bs]
    print('missed 45+ days in a row next season: after a season with one %.0f %%, after one without %.0f %%; ratio %.2f [%.2f, %.2f]'%(100*a,100*b,a/b,*np.percentile(rr,[2.5,97.5])))
    # what our hidden proneness (sd .55, lognormal) would give at the same mean chance
    z=np.exp(.55*rng.normal(size=400000)-.55**2/2); lam=-np.log(1-b)*z*1.05; p=1-np.exp(-lam); print('our engine-like proneness alone would give a ratio of %.2f'%((p*p).mean()/p.mean()/((p*(1-p)).mean()/(1-p).mean())))
