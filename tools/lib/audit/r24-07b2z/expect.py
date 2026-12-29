# 7b2z part 1: what an average runner does on that ball in that state (p), for every chance, fitted on other runners only; and the same with his sprint speed in it (pv). Writes /root/w/ex.pkl.   python3 -I -W ignore expect.py > out/expect.txt
#   Boosted trees in five groups of runners (a runner is never in the fit that judges him), then one straight line on the log-odds with each year's own level. The grounder is 642's play and 642's own cells (ten slices, the pitcher's ball apart), each less the runner himself, and outs.
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2q7',H+'/../r24-07b2q4',H+'/../r24-07b2q6']
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
import pandas as pd,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
lo=lambda p:np.log(np.clip(p,1e-4,1-1e-4)/(1-np.clip(p,1e-4,1-1e-4)))
BIP=['dir','ft','hit_distance_sc','launch_speed','launch_angle','fl','stand','outs','occ','lead','inn','full']
F={'1to3':BIP,'2toH':BIP,'1toH':BIP,'tag3':BIP,'tag2':BIP,'steal':['outs','occ','lead','inn','ph'],'mark':['outs','occ','lead','inn','ph','balls','strikes'],'grounder':['dir','P','outs','launch_speed','lead','inn']}
def speed(d): 
    V=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed; return V.reindex(pd.MultiIndex.from_arrays([d.who,d.y])).values
def irls(y,X,off=0):
    b=np.zeros(X.shape[1])
    for _ in range(50): p=1/(1+np.exp(-np.clip(off+X@b,-20,20))); W=p*(1-p)+1e-9; b=b+np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    p=1/(1+np.exp(-(off+X@b))); return b,np.linalg.inv(X.T@(X*(p*(1-p))[:,None])+1e-8*np.eye(X.shape[1]))**1.,p
def one(q):
    n,d=q; from sklearn.ensemble import HistGradientBoostingClassifier as G; d=d.reset_index(drop=True); X=d[F[n]].astype(float).values; y=d.go.values; r=np.random.default_rng(5); u,ix=np.unique(d.who,return_inverse=True); fold=r.permutation(len(u))[ix]%5; p=np.zeros(len(d)); big=len(d)>60000
    for f in range(5):
        for s in range(1 if big else 4): p[fold==f]+=G(learning_rate=.05,max_iter=120 if big else 220,max_leaf_nodes=12,min_samples_leaf=100 if big else 40,l2_regularization=5,max_features=.6,random_state=s,early_stopping=False).fit(X[fold!=f],y[fold!=f]).predict_proba(X[fold==f])[:,1]/(1 if big else 4)
    Y=np.array([(d.y==k)*1. for k in (2024,2025,2026)]).T; b,_,p0=irls(y,np.c_[Y,lo(p)]); d['p']=p0; d['v']=speed(d); k=d.v.notna().values; v=np.where(k,d.v-27.5,0); b1,C1,p1=irls(y[k],np.c_[Y,lo(p),v,v**2][k]); d['pv']=np.nan; d.loc[k,'pv']=p1
    b2,C2,_=irls(y[k],np.c_[Y,lo(p),v][k]); ys=[irls(y[k&(d.y==t)],np.c_[np.ones(len(d)),lo(p),v][k&(d.y==t)]) for t in (2024,2025,2026)]; dv=lambda p:-2*np.sum(y*np.log(p)+(1-y)*np.log(1-p)); c=np.quantile(p0,np.linspace(0,1,11)); s=np.clip(np.digitize(p0,c)-1,0,9)
    t=['%-8s chances %6d, tried %5.1f of 100 | the ball and state explain %.0f of 100 of the misfit | slope %.2f'%(n,len(d),100*y.mean(),100*(1-dv(p0)/dv(np.full(len(d),y.mean()))),b[3]),
       '    told and seen by tenths: '+' '.join('%.0f/%.0f'%(100*p0[s==i].mean(),100*y[s==i].mean()) for i in range(10)),
       '    speed, log-odds a ft/s %+.3f (%.3f; years %s) | no speed known %d'%(b2[4],C2[4,4]**.5,' '.join('%+.2f (%.2f)'%(z[0][2],z[1][2,2]**.5) for z in ys),int((~k).sum()))]
    return d,t
if __name__=='__main__':
    d=pd.read_pickle('/root/w/ch.pkl'); g=pd.read_pickle('/root/w/gr.pkl') if os.path.exists('/root/w/gr.pkl') else None
    if g is not None: d=pd.concat([d,g],ignore_index=True)
    K=[k for k in F if k in set(d.kind)]
    with Pool(4) as p: Z=list(p.map(one,[(k,d[d.kind==k]) for k in sorted(K,key=lambda k:-(d.kind==k).sum())]))
    for _,t in Z: print('\n'.join(t))
    pd.concat([z[0] for z in Z],ignore_index=True).to_pickle('/root/w/ex.pkl')
