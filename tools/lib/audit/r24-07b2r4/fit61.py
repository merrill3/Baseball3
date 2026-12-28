# 7b2r4 (561): the clock's error and the choice, fitted together, kind by kind. His true seconds to spare = ours + d + N(0, sig); he goes if they beat what he asks after an error of tau; out by the close-play curve (.07 s), a throw that beats him being good `1-e` of the time. A play is the mix of its tosses, so our own luck is inside. from fit61 import *
from clock import *
from multiprocessing import Pool
MG=np.linspace(-6,6,1201); Z=np.linspace(-3.2,3.2,33); PZ=np.exp(-Z*Z/2); PZ/=PZ.sum()
def curves(d,sig,tau,ask,e=0.,never=0.,w=.07):   # over our margin: held, safe, out
    M=MG[:,None]+d+sig*Z[None]; g=(1-never)*F((M-ask)/tau); q=(1-e)/(1+np.exp(np.clip(M/w,-60,60))); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
class Data:   # plays of one kind, ready for the likelihood
    def __init__(s,x,m='m'):
        u,s.inv=np.unique(x.id.values,return_inverse=True); s.n=len(u); s.w=x.w.values; s.m=np.clip(x[m].values,-5.9,5.9); f=x.groupby('id')[['tried','out']].first().loc[u]; s.t=f.tried.values; s.o=f.out.values
        k=np.clip(((s.m+6)/.01).astype(int),0,1200); s.k=k
    def ll(s,c): h,a,o=(np.bincount(s.inv,s.w*z[s.k],s.n) for z in c); return (np.log(np.clip(np.where(s.t==0,h,np.where(s.o==1,o,a)),1e-7,1))).sum()
    def rate(s,c): h,a,o=(np.bincount(s.inv,s.w*z[s.k],s.n) for z in c); return 100*(1-h.mean()),100*o.sum()/(a+o).sum()
    def fit(s,d=None,sig=None,e=0.,tau=None,x0=(-.5,-1,-1,.3)):
        def un(p):
            p=list(p); D=d if d is not None else p.pop(0); S=sig if sig is not None else np.exp(p.pop(0)); T=tau if tau is not None else np.exp(p.pop(0)); return D,S,T,p.pop(0)
        def f(p):
            D,S,T,A=un(p)
            if not(abs(D)<3 and .005<S<2 and .02<T<2 and abs(A)<4): return 1e9
            return -s.ll(curves(D,S,T,A,e))
        q=[v for v,on in zip(x0,(d is None,sig is None,tau is None,True)) if on]; p,l=nm(f,q,260,.3,.02); return un(p),-l
