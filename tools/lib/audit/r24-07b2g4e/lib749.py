# 7b2g4e (749): shared. 737's names and MLB's touched balls; ours from joined3; the ridge's judging form. Counts only.
import sys,os; HE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HE,'../r24-07b2g4d')); import lib737; from lib737 import *
import scipy.sparse as sp
O=W+'/s749/'; CUT=[17.8,24.0,28.4,32.9,39.6]; SC=[-.304,.168]; SN=('outside','middle','inside'); ED=np.arange(12,49,3)
def ours3():
    p=W+'/o749.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    lib737.raw=lambda s,a='joined3':np.fromfile(O+'%s-%d.f32'%(a,s),'f4').reshape(-1,41)
    o=lib737.us(); q=o[NM].copy(); q['la']=o.la0; q.values.astype('f4').tofile(W+'/i749.f32'); np.zeros((len(q),2),'f4').tofile(W+'/m749.f32'); env=dict(os.environ)
    def go(**e): subprocess.check_call(['node',HD+'/coll737.js',W+'/i749.f32',W+'/m749.f32',W+'/u749.f32'],env=dict(env,**e)); return np.fromfile(W+'/u749.f32','f4').reshape(-1,3,len(q))[0].astype(float)
    b=go(PAID='1'); ok=(o.route>=3).values; print('bench gives back balls on the field: exit speed gap most %.3f'%np.abs(b[1]-o.ev.clip(lower=20))[ok].max())
    o['evw']=o.ev; o['ev']=np.where(ok,o.ev,b[1]); o['lostw']=o.lost; o['lost']=(1-o.ev/(1.23*o.bs+.2116*o.mph)).clip(0,.7); o['who']=o.who.astype(int); o.to_pickle(p); return o
def load():
    d=them(); o=ours3(); a=o; o=o[~o.high].reset_index(drop=True)
    for q in (d,o): q['b']=np.digitize(q.dep,CUT); q['side']=np.digitize(q.ins,SC); q['h']=100.*(q.ev>=95); q['lo']=100*q.lost; q['k']=np.digitize(q.dep,ED)-1
    return d,o,a
class Ridge: # one side's balls: within-cell sums by batter, so a draw of batters is a product
    def __init__(s,q,cell=None):
        q=q[(q.k>=0)&(q.k<12)]; s.n=np.bincount(q.k,minlength=12); c=pd.factorize(pd.MultiIndex.from_arrays([np.round(q.bs/3),np.round(q.mph/4)]))[0]; w,s.ids=pd.factorize(q.who); s.C=c.max()+1; s.B=len(s.ids); f=c*12+q.k.values; m=lambda v:sp.csr_matrix((v,(f,w)),shape=(s.C*12,s.B)); s.N=m(np.ones(len(q))); s.Y={y:m(q[y].values.astype(float)) for y in ('h','lo')}
    def curve(s,y,w=None):
        w=np.ones(s.B) if w is None else w; N=(s.N@w).reshape(s.C,12); Y=(s.Y[y]@w).reshape(s.C,12); t=N.sum(1); g=t>0; N,Y,t=N[g],Y[g],t[g]; A=np.diag(N.sum(0))-(N.T/t)@N; r=Y.sum(0)-(N.T/t)@Y.sum(1); return np.linalg.pinv(A)@r
def form(e,y): # smoothed curve -> best depth, loss at 12, 6 deeper, 6, 12 farther (positive = worse)
    g=e if y=='h' else -e; z=np.convolve(g,[.25,.5,.25],'same'); z[0],z[-1]=g[0],g[-1]; p=int(np.argmax(z)); x=ED[p]+1.5
    if 0<p<11: a,b,c=z[p-1:p+2]; x+=3*.5*(a-c)/(a-2*b+c) if a-2*b+c<0 else 0
    return np.array([x]+[z[p]-z[p+j] if 0<=p+j<12 else np.nan for j in (-4,-2,2,4)])
def ridge(q,y,mlb_,draws=200,seed=749): # value, error, each year
    R=Ridge(q); v=form(R.curve(y),y); yr=np.array([form(Ridge(q[q.y==k]).curve(y),y) for k in sorted(q.y.unique())])
    if mlb_: r=np.random.default_rng(seed); D=np.array([form(R.curve(y,np.bincount(r.integers(0,R.B,R.B),minlength=R.B).astype(float)),y) for _ in range(draws)]); s=np.nanstd(D,0)
    else: D=None; s=np.nanstd(yr,0,ddof=1)/np.sqrt((~np.isnan(yr)).sum(0))
    return v,s,yr,R
