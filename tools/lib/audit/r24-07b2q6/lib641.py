# 7b2q6: 640's reader at third only, the runner's start held (plan.md, part 1). ours(), learn/read F with his own lead as a column, fit() the curves with the start given; Fisher scoring in place of the simplex.
# 640's ours() wrote the seed over the ball's y (its columns name both `y`), so that reader never saw how deep the ball was had. Here the place is px, py.
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0); sys.path.insert(0,H0+'/../r24-07b2q4')
import numpy as np,pandas as pd,lib640; from lib640 import Ph,blur
D='/root/w/n641'; SEEDS=(631,632,633,634); C='play outs occ i pos px py T0 ev la sp L v vb F F8 seen go choice m1 s0 carry judge dive near end code park est open up ran xfer thr cov run'.split(); WALK=2.3   # the walk to contact, 550's
def load(a,seeds=SEEDS,d=D):
    o=[]
    for s in seeds: q=pd.DataFrame(np.fromfile('%s/%s-%d.nf'%(d,a,s),'f4').reshape(-1,len(C)).astype('f8'),columns=C); q['y']=s; q['arm']=a; o.append(q)
    q=pd.concat(o,ignore_index=True); return q[(q.i==1)&(q.la<9.5)&(q.code!=4)&~q.park.isin(lib640.parks())].reset_index(drop=True)
def noisy(q,seed=11,nov=False):
    """MLB's noise on ours, as 640: 15 ft cells, the written place's blur, launch in whole degrees, sprint speed by .6 ft/s. nov: 640's fault put back (no depth)"""
    q=q.copy(); r=np.random.default_rng(seed); g=q.pos.between(3,6).values; n=len(q); b=blur(); j=lambda:r.uniform(-7.5,7.5,n); py=q.y*1. if nov else q.py
    q['wx']=np.where(g,np.round(q.px/15)*15+j(),q.px+r.normal(0,b[0],n)); q['wy']=np.where(g,np.round((py-.5)/15)*15+.5+j(),py+r.normal(0,b[1],n)); q['rv']=q.v+r.normal(0,.6,n); q['rb']=q.vb+r.normal(0,.6,n); q['rl']=np.round(q.la); q['b']=q.L; q['lead']=q.s0
    t=q.choice==3; o=t&(q.end==0); q['k']=np.where(o,3,np.where(t,2,np.where(q.go==1,1,0))); return q
def feat(q,lead=True): X=lib640.feat(q,1); return np.column_stack([X,(q['lead'].values-19.5)/2]) if lead else X
def learn(q,lead=True):
    M={}
    for p in range(1,7):
        x=q[q.pos==p]
        if len(x)>60: A=feat(x,lead); M[p]=np.linalg.solve(A.T@A+np.eye(A.shape[1]),A.T@x.F.values)
    return M
def read(q,M,lead=True):
    f=np.full(len(q),np.nan)
    for p,b in M.items(): m=(q.pos==p).values; f[m]=feat(q[m],lead)@b
    q=q.copy(); q['f']=f; return q
def cross(H,lead=True): o=H.y%2; return pd.concat([read(H[o==0],learn(H[o==1],lead),lead),read(H[o==1],learn(H[o==0],lead),lead)]).sort_index()
# the sizes fitted: the fielder's ask and its spread, how often he never looks, the race's width and its top, how sure the runner must be by who has it, and his own error
N='ask sd never width top d0 d1 d2 d3 d4 j'.split(); LO=np.array([-1.5,.01,0,.01,.3,-3,-3,-3,-3,-3,.02]); HI=np.array([3,1.5,.99,.8,1,3,3,3,3,3,3.]); STEP=np.array([.01,.01,.005,.005,.005]+[.01]*6)
DEF=dict(ask=.12,sd=.1,never=.1,width=.07,top=.95,d0=0.,d1=0.,d2=0.,d3=0.,d4=0.,j=.3)
def grp(q): return q.pos.map(GR0).values.astype(int)
GR0={1:0,2:0,3:1,4:2,5:3,6:4}
def probs(t,F,seen,g,start=0.):
    go=Ph((-seen+start-t[5:10][g])/t[10]); z=F-start; th=(1-t[2])*Ph((z-t[0])/t[1]); u=t[4]/(1+np.exp(-np.clip(z/t[3],-40,40))); return np.column_stack([1-go,go*(1-th),go*th*(1-u),go*th*u])
def draw(q,t,r,start=0.): p=probs(np.asarray(t,float),q.F.values,q.seen.values,grp(q),start).cumsum(1); return (r.random(len(q))[:,None]>p[:,:3]).sum(1)
def edges(f,n=20): return np.unique(np.quantile(f,np.arange(1,n)/n))
def fit(m,o,start=0.,ed=None,x0=None,fix={}):
    """m: plays read (f, k, pos); o: our plays (f, true F, seen). Fisher scoring, damped, from three places; the best"""
    m=m[m.f.notna()]; o=o[o.f.notna()]; ed=edges(m.f) if ed is None else ed; cell=lambda q:grp(q)*100+np.digitize(q.f.values,ed); cm,co=cell(m),cell(o); U=[u for u in np.unique(cm) if (co==u).sum()>=15]; a=np.isin(co,U); o=o[a]; co=np.searchsorted(U,co[a]); b=np.isin(cm,U); n=np.zeros((len(U),4)); np.add.at(n,(np.searchsorted(U,cm[b]),m.k.values[b].astype(int)),1); cnt=np.bincount(co,minlength=len(U))[:,None]; F,S,g=o.F.values,o.seen.values,grp(o); T=n.sum(1,keepdims=True)
    fr=[k for k in range(11) if N[k] not in fix]
    def P(t): p=probs(t,F,S,g,start); return np.clip(np.column_stack([np.bincount(co,weights=p[:,c],minlength=len(U)) for c in range(4)])/cnt,1e-5,1)
    def L(p): return -(n*np.log(p)).sum()
    best=None
    for tr in ([x0] if x0 is not None else [DEF,{**DEF,'ask':.5,'sd':.4,'never':.6,'j':.8},{**DEF,'ask':0.,'sd':.25,'never':.4,'width':.2,'j':1.5}]):
        t=np.array([tr[k] for k in N],float) if isinstance(tr,dict) else np.array(tr,float)
        for k,v in fix.items(): t[N.index(k)]=v
        p=P(t); l=L(p); lam=1e-2
        for it in range(80):
            J=np.zeros((len(fr),)+p.shape)
            for a,k in enumerate(fr):
                h=STEP[k] if t[k]+STEP[k]<=HI[k] else -STEP[k]; q=t.copy(); q[k]+=h; J[a]=(P(q)-p)/h
            G=np.einsum('abc,bc->a',J,n/p); I=np.einsum('abc,dbc,bc->ad',J,J,T/p); ok=False
            for _ in range(8):
                fl=np.array([not((t[k]<=LO[k]+1e-9 and G[a]<0) or (t[k]>=HI[k]-1e-9 and G[a]>0)) for a,k in enumerate(fr)]); s=np.zeros(len(fr)); A=I[np.ix_(fl,fl)]; s[fl]=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-3),G[fl]); q=t.copy(); q[fr]=np.clip(t[fr]+np.clip(s,-.4,.4),LO[fr],HI[fr]); pq=P(q); lq=L(pq)
                if lq<l-1e-9: ok=True; break
                lam*=5
            if not ok: break
            d=l-lq; t,p,l=q,pq,lq; lam=max(lam/5,1e-6)
            if d<1e-4: break
        if best is None or l<best[0]-1e-6: best=(l,t,p,I)
    l,t,p,I=best; e=np.full(11,np.nan); fl=np.array([LO[k]+1e-3<t[k]<HI[k]-1e-3 for k in fr]); V=np.linalg.pinv(I[np.ix_(fl,fl)]+1e-6*np.eye(fl.sum()))
    for k,v in zip(np.array(fr)[fl],np.diag(V)): e[k]=max(v,0)**.5
    s=n/np.maximum(T,1); return dict(t=t,e=e,mis=2*(n*np.log(np.maximum(s,1e-9)/p)).sum(),df=int(3*len(U)-len(fr)),n=n,q=p,U=np.array(U),ed=ed)
def full(m,o,start=0.,shift=None,seasons=True):
    """the ask with its errors: over the plays, over the seasons, and the start's 2 ft"""
    r=fit(m,o,start); a=r['t'][0]; r['plays']=r['e'][0]; r['by']={}; r['season']=np.nan
    if seasons:
        for y,x in m.groupby('y'): r['by'][y]=fit(x,o,start,ed=edges(x.f,10))
        v=[q['t'][0] for q in r['by'].values()]; r['season']=np.std(v,ddof=1)/len(v)**.5
    if shift: r['up'],r['dn']=(fit(m,o,start+s,ed=r['ed'])['t'][0]-a for s in (shift,-shift)); r['shift']=max(abs(r['up']),abs(r['dn']))
    v=[x for x in (r['plays'],r['season']) if x==x]; r['err']=max(v) if v else 9.; return r
def say(r): return ' '.join('%s %.2f(%s)'%(a,b,'%.2f'%c if c==c else '-') for a,b,c in zip(N,r['t'],r['e']))+' | misfit %.0f of %d, plays %d'%(r['mis'],r['df'],r['n'].sum())

# the one mend (plan.md, part 2): how often he's looked at, by who has the ball: n0..n4 in place of `never`
N5='ask sd width top d0 d1 d2 d3 d4 j n0 n1 n2 n3 n4'.split(); LO5=np.array([-1.5,.01,.01,.3]+[-3]*5+[.02]+[0.]*5); HI5=np.array([3,1.5,.8,1]+[3.]*6+[1.]*5); ST5=np.array([.01,.01,.005,.005]+[.01]*6+[.005]*5)
def probs5(t,F,seen,g,start=0.):
    go=Ph((-seen+start-t[4:9][g])/t[9]); z=F-start; th=(1-t[10:15][g])*Ph((z-t[0])/t[1]); u=t[3]/(1+np.exp(-np.clip(z/t[2],-40,40))); return np.column_stack([1-go,go*(1-th),go*th*(1-u),go*th*u])
def draw5(q,t,r): p=probs5(np.asarray(t,float),q.F.values,q.seen.values,grp(q)).cumsum(1); return (r.random(len(q))[:,None]>p[:,:3]).sum(1)
def fit5(m,o,start=0.,fix={},ed=None,outs=False):
    """fit() with the five shares; outs: throws that got nobody are hidden (counted with `went`)"""
    m=m[m.f.notna()]; o=o[o.f.notna()]; ed=edges(m.f) if ed is None else ed; cell=lambda q:grp(q)*100+np.digitize(q.f.values,ed); cm,co=cell(m),cell(o); U=[u for u in np.unique(cm) if (co==u).sum()>=15]; a=np.isin(co,U); o=o[a]; co=np.searchsorted(U,co[a]); b=np.isin(cm,U); kk=m.k.values[b].astype(int); n=np.zeros((len(U),4)); np.add.at(n,(np.searchsorted(U,cm[b]),kk),1); cnt=np.bincount(co,minlength=len(U))[:,None]; F,S,g=o.F.values,o.seen.values,grp(o)
    if outs: n=np.column_stack([n[:,0],n[:,1]+n[:,2],n[:,3]])
    T=n.sum(1,keepdims=True); fr=[k for k in range(15) if N5[k] not in fix]
    def P(t):
        p=probs5(t,F,S,g,start); p=np.column_stack([p[:,0],p[:,1]+p[:,2],p[:,3]]) if outs else p; return np.clip(np.column_stack([np.bincount(co,weights=p[:,c],minlength=len(U)) for c in range(p.shape[1])])/cnt,1e-6,1)
    L=lambda p:-(n*np.log(p)).sum(); best=None
    for ak,sd in ((0.,.1),(.3,.2),(.6,.5)):
        t=np.array([ak,sd,.07,.95,0,0,0,0,0,.8,.8,.9,.9,.8,.6]); 
        for k,v in fix.items(): t[N5.index(k)]=v
        p=P(t); l=L(p); lam=1e-2
        for it in range(120):
            J=np.zeros((len(fr),)+p.shape)
            for a,k in enumerate(fr): h=ST5[k] if t[k]+ST5[k]<=HI5[k] else -ST5[k]; q=t.copy(); q[k]+=h; J[a]=(P(q)-p)/h
            G=np.einsum('abc,bc->a',J,n/p); I=np.einsum('abc,dbc,bc->ad',J,J,T/p); ok=False
            for _ in range(8):
                fl=np.array([not((t[k]<=LO5[k]+1e-9 and G[a]<0) or (t[k]>=HI5[k]-1e-9 and G[a]>0)) for a,k in enumerate(fr)]); s=np.zeros(len(fr)); A=I[np.ix_(fl,fl)]; s[fl]=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-3),G[fl]); q=t.copy(); q[fr]=np.clip(t[fr]+np.clip(s,-.4,.4),LO5[fr],HI5[fr]); pq=P(q); lq=L(pq)
                if lq<l-1e-9: ok=True; break
                lam*=5
            if not ok: break
            d=l-lq; t,p,l=q,pq,lq; lam=max(lam/5,1e-6)
            if d<1e-4: break
        if best is None or l<best[0]-1e-6: best=(l,t,p,I)
    l,t,p,I=best; e=np.full(15,np.nan); fl=np.array([LO5[k]+1e-3<t[k]<HI5[k]-1e-3 for k in fr]); V=np.linalg.pinv(I[np.ix_(fl,fl)]+1e-6*np.eye(fl.sum()))
    for k,v in zip(np.array(fr)[fl],np.diag(V)): e[k]=max(v,0)**.5
    s=n/np.maximum(T,1); return dict(t=t,e=e,mis=2*(n*np.log(np.maximum(s,1e-9)/p)).sum(),df=int((n.shape[1]-1)*len(U)-len(fr)),n=n,q=p,U=np.array(U),ed=ed,l=l)
def full5(m,o,shift,outs=False,fix={},seasons=True):
    r=fit5(m,o,0.,fix,outs=outs); a=r['t'][0]; r['plays']=r['e'][0]; v=[fit5(x,o,0.,fix,ed=edges(x.f,10),outs=outs)['t'][0] for _,x in m.groupby('y')] if seasons else []; r['by']=v; r['season']=np.std(v,ddof=1)/len(v)**.5 if v else np.nan
    r['up'],r['dn']=(fit5(m,o,s,fix,ed=r['ed'],outs=outs)['t'][0]-a for s in (shift,-shift)); w=[x for x in (r['plays'],r['season']) if x==x]; r['err']=max(w) if w else 9.; return r
def say5(r): return ' '.join('%s %.2f(%s)'%(a,b,'%.2f'%c if c==c else '-') for a,b,c in zip(N5,r['t'],r['e']))+' | misfit %.0f of %d, plays %d'%(r['mis'],r['df'],r['n'].sum())
