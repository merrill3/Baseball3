# 7b2r5d: shared. MLB's flies (577's frame), the reading (577's race.py) with room for a term, and the built game's own parts.   from base import *
import sys,os; H5=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H5+'/../r24-07b2r5c')
from lean import *
from multiprocessing import Pool
Z=np.linspace(-4,4,161); WZ=np.exp(-Z*Z/2); WZ/=WZ.sum(); ERR=.23   # his error in the built game, his view of the arm in it
def nll(m,ask,go,out,S):   # m with the clock's change in, ask with his in; S one number
    t=m[:,None]+S*Z[None,:]; g=PHI((t-ask[:,None])/ERR); sa=1/(1+np.exp(-np.clip(t/.07,-60,60))); G=g@WZ; O=(g*(1-sa))@WZ; f=lambda x:np.log(np.clip(x,1e-4,1)); return -(f(1-G)[~go].sum()+f(G-O)[go&~out].sum()+f(O)[out].sum())
def fit(d,X=(),Y=(),S=None,c=None,x0=None):   # c: the clock's change (None free) | S: luck (None free) | X: terms on the clock, Y: terms on the asking (arrays) -> [c a S x.. y..], ll
    m,ask,go,out=d.m.values,d.ask.values,d.went.values.astype(bool),d.o.values.astype(bool); X=[np.asarray(x,float) for x in X]; Y=[np.asarray(y,float) for y in Y]
    def un(q): q=list(q); C=q.pop(0) if c is None else c; a=q.pop(0); s=q.pop(0) if S is None else S; return C,a,s,q
    def f(q):
        C,a,s,r=un(q)
        if not(.01<s<1.2) or max(abs(C),abs(a),*[abs(v) for v in r],0)>2: return 1e9
        mm=m+C; aa=ask+a
        for v,x in zip(r,X): mm=mm+v*x
        for v,y in zip(r[len(X):],Y): aa=aa+v*y
        return nll(mm,aa,go,out,s)
    q0=([0.] if c is None else [])+[0.]+([.35] if S is None else [])+[0.]*(len(X)+len(Y))
    q=np.array(q0)
    for st in (.12,.06): q,l=clock.nm(f,q,600,st,.01)
    C,a,s,r=un(q); return np.r_[C,a,s,r],-l
def redraw(d,k,seed): r=np.random.default_rng(seed); i=r.integers(0,len(d),len(d)); return d.iloc[i].reset_index(drop=True)
Q0={'all':lambda d:d.m>-99,'none out':lambda d:d.outs==0,'one out':lambda d:d.outs==1,'left':lambda d:d.pos==7,'center':lambda d:d.pos==8,'right':lambda d:d.pos==9}
def parts():   # what the built game adds that the ruler can't see, its arms, legs and his error (seeds 549 to 554)
    U=ours(); g=U[U.spare==U.pos]; o=ruler(g,spot=False)[0]; return dict(U=U,rs=(g.own-o).values,sp=(o-g.m).values,J=(g.est-g.true).values,AR={p:g.arm[g.pos==p].values for p in (7,8,9)},V=g.v.values)
def play(d,P,c=0.,a=0.,S=0.,reps=40,seed=5,more=None):   # MLB's flies, the game's parts; s: seconds to spare on part A's clock, as the table reads both sides
    R=np.random.default_rng(seed); L=[]
    for _ in range(reps):
        x=d[['x','y_','L','occ','pos','outs','ask']].copy(); n=len(x); x['arm']=0.
        for p in (7,8,9): k=(x.pos==p).values; x.loc[k,'arm']=R.choice(P['AR'][p],k.sum())
        x['v']=R.choice(P['V'],n); m=ruler(x)[0].values; x['m']=m; x['s']=m-x.ask.values; t=m+(0. if more is None else more)+R.choice(P['rs'],n)+R.choice(P['sp'],n)+c+S*R.standard_normal(n); x['went']=t+R.choice(P['J'],n)>x.ask.values+a; x['o']=x.went&(R.random(n)>1/(1+np.exp(-np.clip(t/.07,-60,60)))); L.append(x)
    return pd.concat(L,ignore_index=True)
