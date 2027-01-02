import numpy as np, pandas as pd
D='/tmp/claude-0/s/436410762147/scratchpad/v755/spread/'
SW='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm balls st bytime push row seed'.split()
def mlb():
    z=np.load(D+'mlb.npz'); m=pd.DataFrame({k:z[k] for k in z.files}); m['unit']=m.who.astype(np.int64)*2+m.R; m['side']=0
    for c in ('mph','ins','z','bs','dep','aa','adraw','la','ev'): m[c]=m[c].astype(float)
    return m
def ours():
    a=np.load(D+'ours.npy').astype(float); o=pd.DataFrame(a,columns=SW); t=o.type.round().astype(int)
    o['t']=t; o['kind']=np.where(t<=2,0,np.where(t>=6,2,1)); o['res']=np.where(o.route==0,0,np.where(o.route>=6,2,1)); o['y']=o.seed.astype(int)
    o['unit']=(o.y-631)*200000+o.who.astype(int)*2+(o.R==1); o['side']=1; o['st']=o.st.astype(int); o['balls']=o.balls.astype(int)
    return o
def own(q,floor=50,noise=0,seed=11,unit='unit',least=50):
    q=q.copy()
    if noise: q['bs']=q.bs+np.random.default_rng(seed).normal(0,noise,len(q))
    q=q[q.bs.notna()&q.ins.notna()&q.mph.notna()&q.z.notna()&(q.bs>=floor)]
    g=q.groupby(unit).bs; q['own']=g.transform('mean'); q['nu']=g.transform('size'); q['d']=q.bs-q.own
    return q[q.nu>=least].reset_index(drop=True)
DEPE=np.arange(12,49,3)
def c_touch(q): return (q.kind.values.astype(int)*28+np.digitize(q.dep.values,DEPE)*2+(q.st.values>=2)).astype(np.int64)
def vcl(q): return np.where(q.kind.values==0,np.digitize(q.mph.values,[93,96]),3+np.digitize(q.mph.values,[80,86]))
def c_all(q): return (vcl(q)*1000000+(np.clip(np.floor(q.ins.values/.25),-8,8)+8)*100+np.clip(np.floor(q.z.values/.25),0,20)).astype(np.int64)
def mixw(ca,cb,least):
    a=pd.Series(ca).value_counts(); b=pd.Series(cb).value_counts(); i=a.index[a>=least].intersection(b.index[b>=least])
    return (a[i]/a[i].sum()+b[i]/b[i].sum())/2, 100*a[i].sum()/a.sum(), 100*b[i].sum()/b.sum()
def wquant(v,w,p):
    i=np.argsort(v,kind='stable'); v=v[i]; c=np.cumsum(w[i]); return [v[min(np.searchsorted(c,a/100*c[-1]),len(v)-1)] for a in p]
def spread(d,c,w,sel=None,ret_resid=False):
    i=np.isin(c,w.index.values)
    if sel is not None: i&=sel
    d=d[i]; c=c[i]; f,u=pd.factorize(c); n=np.bincount(f); k=w.reindex(u).values; mu=np.bincount(f,d)/n; r=d-mu[f]
    v=np.bincount(f,r*r)/np.maximum(n-1,1); ok=n>1; sd=np.sqrt((v*k)[ok].sum()/k[ok].sum()); wt=np.where(ok[f],(k/n)[f],0)
    if ret_resid: return sd,r,wt,i
    return [sd]+wquant(r,wt,[10,25,50,75,90])
