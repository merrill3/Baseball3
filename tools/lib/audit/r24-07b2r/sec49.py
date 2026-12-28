# 7b2r (549): the clock and the choice told apart on Savant's own estimate. It is put in seconds: a ft/s of sprint speed moves its logit by kv, and is worth a known time over his run (D/v2), so logit/(kv/time) is seconds. Then his true seconds to spare M = d + S + N(0, sig); he goes if M + N(0, tau) > ask, `never` of 100 stay; out by a close-play curve of sd `w`.
#   ask is then in real seconds, and ours less M over the same plays is our clock's error. Caught flies are the check: tagfit.py has them by geometry alone. python3 -W ignore sec49.py
import sys; from apart49 import nm,F,Z,PZ
from both import *
J=pd.read_pickle('/root/w6/plays.pkl'); E=J[J.kind.isin(['b2','s13','s2h','d1h','f3h'])&J.vr.notna()].copy(); lg=lambda p:np.log(p/(1-p)); W=.07
DI={'b2':180,'s13':162,'s2h':154,'d1h':252,'f3h':90}
def scale(q):   # logit a ft/s, from the estimate with this runner and an average fielder against an average runner and this fielder
    x=q[q.pf.between(.1,.9)&q.pr.between(.1,.9)&q.arm.notna()]; X=np.c_[np.ones(len(x)),x.vr-27.4,x.arm-88]; b=np.linalg.lstsq(X,lg(x.pf)-lg(x.pr),rcond=None)[0]; r=lg(x.pf)-lg(x.pr)-X@b; return b[1],b[2],(1-r.var()/(lg(x.pf)-lg(x.pr)).var())
def cells(x): k=np.round(x.S.clip(-2.5,2.5)/.05)*.05; w=x.w; return pd.DataFrame(dict(m=k,h=w*(x.tr==0),s=w*x.made,o=w*(x.res=='Out'))).groupby('m',as_index=False).sum()
def P(p,m,w): d,ls,lt,c,n=p; M=m[:,None]+d+np.exp(ls)*Z[None]; st=1/(1+np.exp(-n)); g=(1-st)*F((M-c)/np.exp(lt)); q=1/(1+np.exp(np.clip(M/w,-50,50))); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
def nll(p,C,w,lt0=None):
    if not(-4<p[1]<.7 and -4<p[2]<.7 and -9<p[4]<2 and abs(p[0])<3): return 1e9
    if lt0 is not None and p[2]<lt0: return 1e9
    h,s,o=P(p,C.m.values,w); return -(C.h*np.log(h+1e-9)+C.s*np.log(s+1e-9)+C.o*np.log(o+1e-9)).sum()
def best(C,w,lt0=None): return min((nm(lambda p:nll(p,C,w,lt0),x0) for x0 in ([.2,-1.5,-1,.2,-3],[.5,-1,-.7,.6,-3],[0,-2,-1.5,0,-4])),key=lambda t:t[1])
if __name__=='__main__':
    H=pd.read_pickle('/root/w9/hits.pkl'); H=H[['ab','kind','m','mt']]; from tag49 import M as TT; T=TT[TT.kind=='f3h'][['ab','kind','m']].assign(mt=lambda x:x.m); H=pd.concat([H.reset_index(drop=True),T]); E=E.merge(H,on=['ab','kind'],how='left'); E['w']=E.w.fillna(1); r=np.random.default_rng(3)
    for k in ('f3h','s13','s2h','d1h','b2'):
        q=E[E.kind==k]; kv,ka,r2=scale(q); sv=DI[k]/27.4**2; q=q.assign(S=lg(q.pp.clip(.004,.996))/(kv/sv)); print('\n== %s: a ft/s is %.2f of its logit (an mph of arm %+.3f; r2 %.2f), %.2f s: 1 s is %.1f of logit'%(k,kv,ka,r2,sv,kv/sv))
        for n,x in ([('all',q)] if k in('b2',) else [('none out',q[q.outs_when_up==0]),('one out',q[q.outs_when_up==1])] if k=='f3h' else [('two out',q[q.two==1]),('fewer',q[q.two==0]),('fewer, 2024 on',q[(q.two==0)&(q.y>2023)])]):
            for w in (.07,.15):
                p,l=best(cells(x),w); e=np.std([best(cells(x.iloc[r.integers(0,len(x),len(x))]),w)[0] for _ in range(3)],0) if w==.07 else p*np.nan; z=x[x.m.notna()] if 'm' in x else x[:0]; Mz=p[0]+z.S.mean() if len(z) else np.nan
                print('  %-15s close plays +-%.2f: asks %+.2f (%.2f) s, knows it to %.2f; sig %.2f; never %2.0f | half go at S %+.2f | his M %.2f, ours on contact %.2f, as our runner starts %.2f: ours is ahead by %+.2f | %.1f'%(n,w,p[3],e[3],np.exp(p[2]),np.exp(p[1]),100/(1+np.exp(-p[4])),p[3]-p[0],Mz,z.m.mean() if len(z) else np.nan,z.mt.mean() if len(z) else np.nan,(z.m.mean()-Mz) if len(z) else np.nan,l))
