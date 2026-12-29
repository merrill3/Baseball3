# 7b2q5 part 1: the reader's controls (plan640.md's gate).   python3 -I -W ignore ctl640.py > out/ctl640.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib640 import *; from multiprocessing import Pool
def ref(H,m): k=pd.MultiIndex.from_frame(m[['y','F','ev']]); return H[~pd.MultiIndex.from_frame(H[['y','F','ev']]).isin(k)]   # none of the plays read may be in the plays read by
BASES=((2,'home',(4,5,6)),(1,'third',(2,)))
def job(a):
    l,m,o,fx,seasons=a; r=fit(m,o,fx); 
    if seasons: v=np.array([fit(m[m.y==y],o,fx,err=False,x0=r['t'],edges=r['edges'])['t'] for y in SEEDS]); r['s']=v.std(0,ddof=1)/2; r['e']=np.where(np.isnan(r['e']),np.nan,np.maximum(np.nan_to_num(r['e']),r['s']))
    return l,r
if __name__=='__main__':
    H,K=all_ours(); H.to_pickle('/root/w/H640.pkl'); pd.to_pickle(K,'/root/w/K640.pkl'); print('blur of the written place, feet each way: %.1f %.1f'%tuple(blur()))
    print('F READ LESS F TRUE: mean, spread, of the true spread | what 8 ft nearer is worth, seconds')
    for i,n,oc in BASES:
        for p,q in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')): x=H[(H.i==i)&H.occ.isin(oc)&(H.pos==p)]; print('  %-6s %-8s %6d %+.3f %.3f of %.3f | %.3f'%(n,q,len(x),(x.f-x.F).mean(),(x.f-x.F).std(),x.F.std(),(x.F-x.F8).mean()))
    J=[]; TR={}
    for i,n,oc in BASES:
        X=H[(H.i==i)&H.occ.isin(oc)]; S8=(X.F-X.F8).mean()
        for a in ('hbfw','nearR'): m=X[X.arm==a]; l=n+' '+a+' as played'; J.append((l,m,ref(X,m),{},True)); TR[l]=(0,.12)
        m=X[X.arm=='nearR']; o=ref(X,m); r=np.random.default_rng(5)
        for go,(d,j) in (('at a rate',(-.2,2.5)),('by the race',(.0,.3))):
            for w,st,ak in (('ask .32',0,.32),('start 8 ft',S8,.12),('both',S8,.32)):
                for k in range(10): z=m.copy(); z['k']=draw(z,(st,ak,.1,.1,.07,.95,d,j),r); l='%s %s, %s'%(n,go,w); TR[l]=(st,ak); J.append((l+('' if k==0 else ' #%d'%k),z,o,{},k==0))
    with Pool(4) as p: R=dict(p.map(job,J,1))
    print('\nCONTROLS: start (true), ask (true), off in errors; ten draws: mean, spread'); ok=True
    for l,(s,a) in TR.items():
        r=R[l]; t,e=r['t'],r['e']; q=[(t[0]-s)/e[0],(t[1]-a)/e[1]]; ten=np.array([R[l+('' if k==0 else ' #%d'%k)]['t'][:2] for k in range(10)]) if l+' #1' in R else None; g=r['n'].sum()>0 and e[0]<9 and e[1]<9 and all(abs(x)<=2 for x in q) and (ten is None or (np.abs(ten.mean(0)-(s,a))<=.05).all()); ok&=bool(g)
        print('%-32s start %.3f (%.3f) true %.3f | ask %.3f (%.3f) true %.2f | %+.1f %+.1f errors %s | %s'%(l,t[0],e[0],s,t[1],e[1],a,q[0],q[1],'' if ten is None else '| ten: start %.3f %.3f ask %.3f %.3f'%(ten[:,0].mean(),ten[:,0].std(),ten[:,1].mean(),ten[:,1].std()),'pass' if g else 'FAIL')); say('',r)
    print('ALL PASS' if ok else 'A CONTROL FAILS')
