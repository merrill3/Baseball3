import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from load import *
SC=[-.304,.168]; SN=('outside','middle','inside'); BE=[62,65,68,70,72,74,76,79]; ME=[82,86,90,93,96]; NB=len(BE)+1; NMc=len(ME)+1; NC=NB*NMc; K1=36
F=['ad','aa','bs','ins','la','ev','dep','mph']
def prep(q,dep=None):
    q=q.copy(); q['side']=np.digitize(q.ins,SC); d=q.dep.values if dep is None else dep; q['k1']=np.floor(d-12).astype(int); q['c']=np.digitize(q.bs,BE)*NMc+np.digitize(q.mph,ME); q['h']=100.*(q.ev>=95); return q
def get():
    m=mlb(); m=m[m[F].notna().all(axis=1)].reset_index(drop=True); m['g']=pd.factorize(m.who)[0]; o=ours(); o['g']=o.y-631; return prep(m),prep(o)
def stats(q,y='h',G=None,sel=None):
    # sums by group, side, 1-inch step, cell
    if sel is not None: q=q[sel]
    q=q[(q.k1>=0)&(q.k1<K1)]; G=G or int(q.g.max())+1; f=((q.g.values*3+q.side.values)*K1+q.k1.values)*NC+q.c.values; L=G*3*K1*NC
    N=np.bincount(f,minlength=L).reshape(G,3,K1,NC).astype(float); Y=np.bincount(f,weights=q[y].values,minlength=L).reshape(G,3,K1,NC); return N,Y
def win(A,w=3): # sliding w-inch windows over the 1-inch axis (axis -2): K1-w+1 windows, centre 12+i+w/2
    c=np.cumsum(np.concatenate([np.zeros(A.shape[:-2]+(1,A.shape[-1])),A],-2),-2); return c[...,w:,:]-c[...,:-w,:]
def curve(N,Y,ref=None,w=3):
    # N,Y: (K1,NC) for one side. ref None: raw. ref (NC,): direct standardisation. ref (nw,NC): per-window reference (reweight to another system's joint)
    n,y=win(N,w),win(Y,w)
    if ref is None: return y.sum(1)/n.sum(1)
    r=np.broadcast_to(ref,n.shape)*(n>0); p=np.where(n>0,y/np.maximum(n,1),0); return (r*p).sum(1)/r.sum(1)
X=12+np.arange(K1-2)+1.5  # window centres for w=3
def form(z,at=None): # no smoothing: best window (or the window at 'at'), loss at 12, 6 deeper, 6, 12 farther
    p=int(np.nanargmax(z)) if at is None else int(round(at-13.5)); return np.array([X[p],z[p]]+[z[p]-z[p+j] if 0<=p+j<len(z) else np.nan for j in (-12,-6,6,12)])
def boot(Nb,Yb,fn,draws=200,seed=1):
    r=np.random.default_rng(seed); G=Nb.shape[0]; D=[]
    for _ in range(draws):
        w=np.bincount(r.integers(0,G,G),minlength=G).astype(float); D.append(fn(np.tensordot(w,Nb,1),np.tensordot(w,Yb,1)))
    return np.nanstd(np.array(D),0)
def seas(Nb,Yb,fn):
    D=np.array([fn(Nb[i],Yb[i]) for i in range(Nb.shape[0])]); return np.nanstd(D,0,ddof=1)/np.sqrt(Nb.shape[0])
fmt=lambda v,e:' '.join('   na      ' if np.isnan(a) else '%5.1f (%.1f)'%(a,b) for a,b in zip(v,e))
