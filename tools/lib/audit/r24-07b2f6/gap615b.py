# 7b2f6j (615): the balls' share, by part: our balls (tossed) weighted to MLB's mix of one thing more at a time, both starts, both legs; zeros by halves; 598b's own way (middle.py's) beside it.   python3 -W ignore gap615b.py
import numpy as np,pandas as pd; from sklearn.ensemble import HistGradientBoostingClassifier as GB
q=pd.read_pickle('/root/w/q.pkl'); QX=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); rr=np.random.default_rng(1)
def T(f): o=np.fromfile('/root/w/t/%s.f32'%f,'f4').reshape(-1,28); o=o[o[:,15]==0]; return o[:,0].astype(int),((o[:,2]>=6)&(o[:,2]<=8)).astype(float)
def mlb(f,y=(2024,2025)):
    i,t=T(f); k=np.isin(q.y.values[i],y); i,t=i[k],t[k]; return pd.DataFrame(dict(i=i,ev=q.ev.values[i],la=QX[i,1],g=q.q.values[i],gw=q.p.values[i],R=q.R.values[i].astype(int),b=np.nan_to_num(q.b.values[i]),aa=QX[i,3],y=q.y.values[i],t=t))
def our(f,d): i,t=T(f); d=d.iloc[i]; return pd.DataFrame(dict(i=i,ev=d.ev.values,la=d.la.values+rr.uniform(-.05,.05,len(i)),g=d.g.values,gw=d.g.values,R=(d.L.values==0)*1,b=d.bases.values,aa=d.aa.values,y=d.seed.values,t=t))
def wt(B,A,cols):   # weights on B giving A's mix of cols, by a model of which file a ball is from (out of fold)
    X=np.r_[B[cols].values,A[cols].values]; y=np.r_[np.zeros(len(B)),np.ones(len(A))]; W=np.r_[np.full(len(B),1/len(B)),np.full(len(A),1/len(A))]*len(y)/2; g=np.r_[B.i.values,A.i.values]%5; p=np.zeros(len(B))
    for f in range(5): m=GB(max_iter=120,max_leaf_nodes=31,min_samples_leaf=400,learning_rate=.1,random_state=f).fit(X[g!=f],y[g!=f],sample_weight=W[g!=f]); z=g[:len(B)]==f; p[z]=m.predict_proba(X[:len(B)][z])[:,1]
    r=np.clip(p/(1-p),.02,50); return r/r.mean()
av=lambda B,w=None:1000*np.average(B.t,weights=w)
D={a:pd.read_pickle('/root/w/s6/%s.pkl'%a) for a in ('g8','cA')}
def walk(n,B,A,orders):
    print('%s: our balls %.1f, MLB\'s balls %.1f'%(n,av(B),av(A)))
    for o in orders:
        p=av(B); r=[]
        for k in range(1,len(o)+1): v=av(B,wt(B,A,o[:k])); r.append('%s %+.1f'%(o[k-1],v-p)); p=v
        print('    ',' | '.join(r),'| all laid on: %.1f, not in them %+.1f'%(p,av(A)-p),flush=True)
O1=[['R','g','ev','la','aa','b'],['R','ev','la','aa','b','g']]
if __name__=='__main__':
    import sys
    if 'SMEAR' in sys.argv:
        D={a:pd.read_pickle('/root/w/s6/%sS.pkl'%a) for a in ('g8','cA')}
        for l,z,a in (('v0','O','g8'),('v0','F','g8'),('P0','F','g8'),('v0','O','cA'),('v0','F','cA')):
            A=mlb('%s-%s'%(l,z)); B=our('%s-%sS%s'%(l,a,z),D[a]); print('\nboth lists written Savant\'s way; legs',l,'starts',{'O':'ours','F':'MLB\'s'}[z]); walk(a,B,A,O1 if a=='g8' and l=='v0' else O1[:1]); print('     2026: MLB\'s balls %.1f, ours laid on them %.1f'%(av(mlb('%s-%s'%(l,z),(2026,))),av(B,wt(B,mlb('%s-%s'%(l,z),(2026,)),['R','g','ev','la']))))
        sys.exit()
    for z in 'OF':
        A=mlb('v0-'+z); B=our('v0-g8'+z,D['g8']); print('\nstarts',{'O':'ours','F':'MLB\'s'}[z]); walk('g8',B,A,O1); w=B.copy(); Aw=A.assign(g=A.gw.clip(-46,46)); print('     to MLB\'s direction, speed, launch, hand: put right %.1f, as written %.1f'%(av(B,wt(B,A,['R','g','ev','la'])),av(B,wt(B,Aw,['R','g','ev','la']))))
        h=B.y<547; print('     zero: seeds 545-6 to 547-8 laid %.1f, plain %.1f and %.1f; MLB 2024 to 2025 laid %.1f, plain %.1f and %.1f'%(av(B[h],wt(B[h],B[~h],['R','g','ev','la'])),av(B[h]),av(B[~h]),av(A[A.y==2024],wt(A[A.y==2024],A[A.y==2025],['R','g','ev','la'])),av(A[A.y==2024]),av(A[A.y==2025])))
    A=mlb('v0-F'); walk('cA, MLB\'s starts',our('v0-cAF',D['cA']),A,O1[:1])
