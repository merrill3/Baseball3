# my own helpers, written from the definitions in 755 (not imported from the packet)
import numpy as np, pandas as pd
D='/tmp/claude-0/s/436410762147/scratchpad/v755/turn/'
def load(n):
    z=np.load(D+n+'.npz'); return pd.DataFrame({k:z[k] for k in z.files})
def own(q,floor=50,lim=9,noise=0,seed=1):
    if noise: q=q.assign(bs=q.bs.values+np.random.default_rng(seed).normal(0,noise,len(q)))
    ok=np.isfinite(q.bs.values)&np.isfinite(q.ins.values)&np.isfinite(q.mph.values)&np.isfinite(q.z.values)&(q.bs.values>=floor)
    q=q[ok]; g=q.groupby('unit').bs; mu=g.transform('mean').values; n=g.transform('size').values
    q=q.assign(d=q.bs.values-mu)[n>=50]
    return q[np.abs(q.d.values)<=lim].reset_index(drop=True)
def dstep(dep): return np.digitize(dep,np.arange(12,49,3))
def prep(q):
    q=q[(q.res.values>0)&np.isfinite(q.dep.values)&np.isfinite(q.ad.values)].reset_index(drop=True)
    q['s']=np.clip(np.round(q.d.values/2),-4,4).astype(int)+4
    q['c']=(q.kind.values*28+dstep(q.dep.values)*2+(q.st.values>=2)).astype(int)
    q['u']=q.la.values-q.aa.values
    return q
NC=84
def wts(q,mix,least=5):
    # weight a ball so that every step has the cell mix of `mix` (cells with under `least` balls at that step dropped, the rest rescaled)
    c=q.c.values; s=q.s.values; n=np.zeros((NC,9)); np.add.at(n,(c,s),1)
    Wc=np.bincount(mix.c.values,minlength=NC)/len(mix); good=n>=least
    cov=(Wc[:,None]*good).sum(0)
    w=np.where(good[c,s],Wc[c]/np.maximum(n[c,s],1),0)/np.maximum(cov[s],1e-12)
    return w,cov
def share(q,w,y):
    return np.array([100*(w*y)[q.s.values==j].sum() for j in range(9)])
def wquant(v,w,ps):
    i=np.argsort(v,kind='stable'); v=v[i]; cw=np.cumsum(w[i]); cw=cw/cw[-1]
    return np.array([v[min(np.searchsorted(cw,p/100.),len(v)-1)] for p in ps])
def tstats(q,w,col='u',steps=range(9)):
    # per step: n, mean, SD, p10, p25, p50, p75, p90, share over +30, share under -30 (of balls with a value)
    out={}
    x=q[col].values; ok=np.isfinite(x)&(w>0)
    for j in steps:
        k=ok&(q.s.values==j); v=x[k]; z=w[k]
        if len(v)<30: out[j]=None; continue
        z=z/z.sum(); m=(v*z).sum(); sd=np.sqrt((z*(v-m)**2).sum()); p=wquant(v,z,[10,25,50,75,90])
        out[j]=dict(n=len(v),mean=m,sd=sd,p=p,hi=100*z[v>30].sum(),lo=100*z[v<-30].sum())
    return out
def fe_slope(x,y,c):
    c=pd.factorize(c)[0]; n=np.bincount(c); a=x-(np.bincount(c,x)/n)[c]; b=y-(np.bincount(c,y)/n)[c]; return (a*b).sum()/(a*a).sum()
