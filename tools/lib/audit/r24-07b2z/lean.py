# 7b2z: the reader. A lean is (tries less expected)/(sum of p(1-p)), on the log-odds; every size and link is a mean of products of different games of one runner, so a play's own luck never meets itself. Errors: runners drawn again, all their seasons together.
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ.setdefault(k,'1')
import pandas as pd,numpy as np
K=['grounder','1to3','2toH','1toH','tag3','tag2','steal','mark']; NM=dict(zip(K,['grounder','first to third','second to home','first to home','tag from third','tag from second','steal','going mark'])); Y3=(2024,2025,2026)
class R:
    """built from rows kind, who, y, gid, go, p"""
    def __init__(s,d,p='p',k2=None,kinds=K):
        d=d[d[p].notna()&d.kind.isin(kinds)].reset_index(drop=True); s.kinds=[k for k in kinds if k in set(d.kind)]; n=len(s.kinds); s.w,s.y=[np.array(x) for x in zip(*sorted(set(zip(d.who,d.y))))]; key={z:i for i,z in enumerate(zip(s.w,s.y))}; i=np.array([key[z] for z in zip(d.who,d.y)]); k=d.kind.map({a:b for b,a in enumerate(s.kinds)}).values
        pv=d[p].values; f=pv*(1-pv); N=len(s.w); g=pd.factorize(pd.Series(i).astype(str)+'/'+d.gid.astype(str))[0]; G=g.max()+1; own=np.zeros(G,int); own[g]=i
        s.I=np.zeros((N,n)); np.add.at(s.I,(i,k),f); s.n=np.zeros((N,n)); np.add.at(s.n,(i,k),1); s.go=np.zeros((N,n)); np.add.at(s.go,(i,k),d.go.values); s.ex=np.zeros((N,n)); np.add.at(s.ex,(i,k),pv)
        s.k2=np.full(n,.4) if k2 is None else np.asarray(k2); s.U=np.zeros((N,n)); ug=np.zeros((G,n)); ig=np.zeros((G,n)); np.add.at(ug,(g,k),d.go.values-pv); np.add.at(ig,(g,k),f)
        U=np.zeros((N,n)); np.add.at(U,own,ug); W=s.wt(); m=(W*np.divide(U,s.I,out=np.zeros_like(U),where=s.I>0)).sum(0)/W.sum(0); s.m=m; ug-=m*ig; np.add.at(s.U,own,ug); s.UU=np.zeros((N,n,n)); np.add.at(s.UU,own,ug[:,:,None]*ug[:,None]); s.II=np.zeros((N,n,n)); np.add.at(s.II,own,ig[:,:,None]*ig[:,None]); s.nk=n; s.who=np.unique(s.w,return_inverse=True)[1]
    def wt(s): return s.I/(1+s.I*s.k2)
    def th(s): return np.divide(s.U,s.I,out=np.zeros_like(s.U),where=s.I>0)
    def parts(s,x=None,other=False,mask=None):
        """for each runner: top and bottom of the mean products, lean by lean (same season, different games), or lean of one season with lean of another"""
        W=s.wt(); a=np.divide(W,s.I,out=np.zeros_like(W),where=s.I>0); nW=s.who.max()+1; mk=np.ones(len(W)) if mask is None else mask*1.
        A=s.U*a*mk[:,None]; B=W*mk[:,None]
        if not other: T=A[:,:,None]*A[:,None]-s.UU*a[:,:,None]*a[:,None]*mk[:,None,None]; Q=B[:,:,None]*B[:,None]-s.II*a[:,:,None]*a[:,None]*mk[:,None,None]; t=np.zeros((nW,s.nk,s.nk)); q=t.copy(); np.add.at(t,s.who,T); np.add.at(q,s.who,Q); return t,q
        sa=np.zeros((nW,s.nk)); sb=sa.copy(); np.add.at(sa,s.who,A); np.add.at(sb,s.who,B); t=sa[:,:,None]*sa[:,None]; q=sb[:,:,None]*sb[:,None]; t0=np.zeros_like(t); q0=t0.copy(); np.add.at(t0,s.who,A[:,:,None]*A[:,None]); np.add.at(q0,s.who,B[:,:,None]*B[:,None]); return t-t0,q-q0
def boot(n,B=1000,seed=3): r=np.random.default_rng(seed); return np.array([np.bincount(r.integers(0,n,n),minlength=n) for _ in range(B)],float)
def corr(C): v=np.clip(np.einsum('...ii->...i',C),1e-6,None); return C/np.sqrt(v[...,:,None]*v[...,None,:])
def link(t,q,B=None):
    """covariance, corrected correlation, and their drawn-again copies"""
    C=t.sum(0)/q.sum(0); 
    if B is None: return C,corr(C)
    n=t.shape[1]; Cb=(B@t.reshape(len(t),-1)/(B@q.reshape(len(q),-1))).reshape(-1,n,n); return C,corr(C),Cb,corr(Cb)
def err(rb): return np.nanstd(np.clip(rb,-2,2),axis=0)
def show(M,E,names,f='%+.2f (%.2f)',w=15):
    """a link whose own error is over .45 can't be read: a dash"""
    print(' '*18+''.join('%*s'%(w,n[:w-1]) for n in names))
    for i,a in enumerate(names): print('  %-16s'%a+''.join('%*s'%(w,'.' if j==i else '-' if E[i,j]>.45 or abs(M[i,j])>1.6 else f%(M[i,j],E[i,j])) for j in range(len(names))))
