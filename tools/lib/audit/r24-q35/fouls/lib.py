import numpy as np,pandas as pd
CUT=[17.8,24.0,28.4,32.9,39.6]; LG=((-99,10,'under 10'),(10,25,'10 to 25'),(25,99,'25 up'))
def load(kind):
    d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/fouls/%s.pkl'%kind); d=d[~d.high].reset_index(drop=True)
    d['b']=np.where(d.dep.notna(),np.digitize(d.dep.fillna(0),CUT),-1); d['turn']=d.aa-d.la
    d['dir']=np.where(d.R,-1.,1.)*0+d.adraw*SGN  # pull = +, sign set in step 0 (same sign both sides)
    d['trk']=d.ev.notna()&d.la.notna(); d['bt']=d.bs.notna()&d.aa.notna()&d.adraw.notna()&d.dep.notna()&d.mph.notna()
    d['hard']=(d.ev>=95)*1.
    return d
SGN=-1.
def csh(y,g): # share of y (0/1 or any mean), batter-clustered error; returns mean, se, n
    y=np.asarray(y,float); g=np.asarray(g); n=len(y)
    if n==0: return np.nan,np.nan,0
    p=y.mean(); u,i=np.unique(g,return_inverse=True); r=np.bincount(i,y-p); G=len(u)
    se=np.sqrt(G/max(G-1,1)*(r**2).sum())/n; return p,se,n
def f(y,g,k=100): p,s,n=csh(y,g); return '%5.1f (%.1f) n=%d'%(k*p,k*s,n) if n else '  -'
def boot(fn,d,reps=200,seed=3): # batter bootstrap of any statistic fn(frame) -> array
    rng=np.random.default_rng(seed); u,i=np.unique(d.who.values,return_inverse=True); idx=[np.flatnonzero(i==k) for k in range(len(u))]
    out=[]
    for _ in range(reps):
        pick=rng.integers(0,len(u),len(u)); rows=np.concatenate([idx[k] for k in pick]); out.append(fn(d.iloc[rows]))
    return np.nanstd(np.array(out,float),axis=0,ddof=1)
def held(q,y,turn=True): # 737's held(): band effects at held cells, band 4 as zero
    k=pd.MultiIndex.from_arrays([np.round(q.bs/3),np.round(q.mph/4)]+([np.round(q.turn/5)] if turn else [])); k=pd.factorize(k)[0]
    X=np.column_stack([(q.b.values==j)*1. for j in (0,1,2,4,5)]+[q[y].values.astype(float)]); m=pd.DataFrame(X).groupby(k).transform('mean').values; X=X-m
    return np.insert(np.linalg.lstsq(X[:,:5],X[:,5],rcond=None)[0],3,0)
