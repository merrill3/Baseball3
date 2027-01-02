# (d) MLB with the batter held (within-batter demeaning), raw step effects; depth against the batter's own mean depth. (h) by pitch speed class.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); AT=(26.5,33.5,39.5); P=print
def run(q,s,batter,cells=True,dep=None,draws=200,seed=3,addit=True):
    d=q.dep.values if dep is None else dep; off=AT[s]-1.5-27; j=np.floor((d-off)/3).astype(int); ok=(j>=0)&(j<14); q=q[ok]; j=j[ok]; g=pd.factorize(q.who)[0]; G=g.max()+1; n=len(q)
    cols=[np.eye(14)[j]]
    if cells: cols+=[np.eye(NB)[np.digitize(q.bs,BE)][:,1:],np.eye(NMc)[np.digitize(q.mph,ME)][:,1:]]
    X=np.hstack(cols).astype('f8'); y=q.h.values.astype('f8')
    if batter:
        c=np.bincount(g,minlength=G).astype(float); X=X-(np.array([np.bincount(g,weights=X[:,i],minlength=G) for i in range(X.shape[1])]).T/c[:,None])[g]; y=y-(np.bincount(g,weights=y,minlength=G)/c)[g]
    p=X.shape[1]; o_=np.argsort(g,kind='stable'); X,y,g=X[o_],y[o_],g[o_]; st=np.r_[0,np.cumsum(np.bincount(g,minlength=G))]
    A=np.add.reduceat(np.einsum('ni,nj->nij',X,X).reshape(n,-1),st[:-1],0) if n*p*p<4e8 else np.array([X[a:b].T@X[a:b] for a,b in zip(st[:-1],st[1:])]).reshape(G,-1); b=np.array([X[a_:b_].T@y[a_:b_] for a_,b_ in zip(st[:-1],st[1:])])
    def sol(w): be=np.linalg.lstsq((w@A).reshape(p,p),w@b,rcond=None)[0][:14]; return np.array([be[9]-be[9+k] for k in (-4,-2,2,4)])
    v=sol(np.ones(G)); r=np.random.default_rng(seed); D=np.array([sol(np.bincount(r.integers(0,G,G),minlength=G).astype(float)) for _ in range(draws)]); return fmt(v,D.std(0))
P('MLB, raw step effects in 3-inch bins (additive bat-speed and pitch-speed dummies), loss against the bin centred at 39.5 / 33.5 / 26.5: 12 deeper, 6 deeper, 6 farther, 12 farther',flush=True)
for s in (2,1,0):
    q=m[m.side==s].reset_index(drop=True)
    P('%-8s nothing held            %s'%(SN[s],run(q,s,False,False)),flush=True)
    P('%-8s speeds only             %s'%(SN[s],run(q,s,False)),flush=True)
    P('%-8s speeds + batter         %s'%(SN[s],run(q,s,True)),flush=True)
    P('%-8s batter only, no speeds  %s'%(SN[s],run(q,s,True,False)),flush=True)
    cnt=q.who.map(q.who.value_counts()).values; mu=q.dep.groupby(q.who).transform('mean').values; rel=q.dep.values-mu+q.dep.mean(); k=cnt>=50
    P('%-8s speeds + batter, depth against own mean depth (batters 50+ balls: %d of balls %.0f%%) %s | SD of batters\' mean depth %.1f in'%(SN[s],q.who[k].nunique(),100*k.mean(),run(q[k].reset_index(drop=True),s,True,dep=rel[k]),q.dep.groupby(q.who).mean()[q.who.value_counts()>=50].std()),flush=True)
P('\nOURS the same way (errors: bootstrap over batter ids)')
for s in (2,1,0):
    q=o[o.side==s].reset_index(drop=True)
    P('%-8s speeds only             %s'%(SN[s],run(q,s,False,draws=100)),flush=True); P('%-8s speeds + batter         %s'%(SN[s],run(q,s,True,draws=100)),flush=True)
P('\n(h) by pitch speed class, speeds held inside the class')
for lo,hi,nm in ((0,86,'under 86'),(86,93,'86 to 93'),(93,200,'93 up')):
    for s in (2,1):
        for n,q0 in (('MLB ',m),('ours',o)):
            q=q0[(q0.side==s)&(q0.mph>=lo)&(q0.mph<hi)].reset_index(drop=True); z=q[np.abs(q.dep-AT[s])<1.5]; P('%-9s %-7s %s n %6d hard at ref %.1f (n %d): %s'%(nm,SN[s],n,len(q),z.h.mean(),len(z),run(q,s,False,draws=100)),flush=True)
