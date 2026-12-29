# 7b2h9: shared parts: MLB's low balls and the bench's, one row a ball, and the slope on the batter's speed.   from lib9 import *
import os; os.environ.setdefault('OMP_NUM_THREADS','2'); os.environ.setdefault('OMP_WAIT_POLICY','PASSIVE')
import sys,numpy as np,pandas as pd; from sklearn.ensemble import HistGradientBoostingRegressor as HG; from sklearn.model_selection import GroupKFold

OC='i code who t x yy tb r sx sy ft s ix iy go foul dive how bases d x3 y3 x4 y4 x5 y5 x6 y6'.split()+['%s%s'%(a,p) for p in 'PC1234' for a in ('t','x','y')]   # t1 x1 y1: first base; 2 second; 3 third; 4 short
YS=(2024,2025,2026); PN={1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS'}; Q=pd.read_pickle('/root/w/q9.pkl'); Q['f1']=(Q.b%2)*1
XC=['ev','la','q','R','f1','outs']
def real(y=YS): d=Q[Q.y.isin(y)&Q.v.notna()&(Q.pos_>0)].copy(); d['pos']=np.where(d.off&(os.environ.get('NAMED')!='1'),8,d.pos_).astype(int); d['err']=(d.err>0)*1; d['x'],d['yy']=np.where(d.trk,d.tx,d.wx),np.where(d.trk,d.ty,d.wy); return d
def toss(n,y=YS,T=os.environ.get('T','/root/w/t9')):   # the bench: foul balls left out; outs as the bench dealt them
    o=pd.DataFrame(np.fromfile('%s/%s.f32'%(T,n),'f4').reshape(-1,46).astype('f8'),columns=OC); j=o.i.astype(int).values
    for c in 'y ev la q R batter v b f1 ab stand'.split(): o[c]=Q[c].values[j]
    o['outs']=np.where(o.b>0,(j+o.d)%3,0); o=o[(o.foul==0)&o.y.isin(y)&o.v.notna()].copy(); o['pos']=(o.who+1).astype(int); o['hit']=(o.code>=8)*1; o['err']=(o.code==7)*1; o['inh']=((o.hit==1)&(o.pos<=6))*1; o['ofh']=((o.hit==1)&(o.pos>6))*1; o['inf']=(o.pos<=6)*1; return o.reset_index(drop=True)
def resid(d,ys=('hit','inh','ofh'),k=5):   # each outcome and the speed, less what the kind of ball says (folds by batter)
    X=d[XC].astype(float).values; G=GroupKFold(k)
    for c in ('v',)+tuple(ys):
        p=np.zeros(len(d)); t=d[c].astype(float).values
        for a,b in G.split(X,groups=d.batter): p[b]=HG(max_iter=120,learning_rate=.08,max_leaf_nodes=24,min_samples_leaf=200,l2_regularization=5).fit(X[a],t[a]).predict(X[b])
        d['r_'+c]=t-p
    return d
def slope(d,c='hit',raw=False,B=200,seed=1):   # hits of 100 a ft/s, and its error by dealing batters again
    x=d.v.values if raw else d.r_v.values; y=100*(d[c].astype(float).values if raw else d['r_'+c].values); g=pd.factorize(d.batter)[0]; n=g.max()+1 if len(g) else 0
    if n<20: return np.nan,np.nan
    S=np.stack([np.bincount(g,w,n) for w in (np.ones(len(x)),x,y,x*x,x*y)]); f=lambda W:(lambda s:(s[4]-s[1]*s[2]/s[0])/(s[3]-s[1]**2/s[0]))(S@W); r=np.random.default_rng(seed); return f(np.ones(n)),np.std([f(np.bincount(r.integers(0,n,n),minlength=n).astype(float)) for _ in range(B)])
sl=lambda d,c='hit',raw=False: '%5.2f (%.2f)'%slope(d,c,raw)
pc=lambda v,k='%.0f':' '.join(k%x for x in np.percentile(v,[10,25,50,75,90])) if len(v)>=20 else '.'
