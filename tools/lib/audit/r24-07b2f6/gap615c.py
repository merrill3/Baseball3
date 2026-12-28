# 7b2f6j (615): why 598b read 13: its way (each hand's and speed's directions stretched onto MLB's whole shape, read by a model of the MLB bench) and the weighting way, on both legs; each with a zero.   python3 -W ignore gap615c.py
from gap615b import *; from sklearn.ensemble import HistGradientBoostingClassifier as GB
X=['ev','la','g','R','b']; bd=[0,70,85,95,140]
def old(A,B,M,fine=False):   # M: whose shape
    key=lambda d:d.R.values*100+np.digitize(d.ev,bd)*10+(np.digitize(d.la,[-20,-5,3]) if fine else 0); ka,kb=key(M),key(B); g=B.g.values.copy()
    for k in np.unique(kb): a,z=M.g.values[ka==k],B.g.values[kb==k]; g[kb==k]=np.quantile(a,(np.argsort(np.argsort(z,kind='stable'),kind='stable')+.5)/len(z))
    return g
def model(A): F=A.i.values%5; return [GB(max_iter=250,max_leaf_nodes=48,min_samples_leaf=150,learning_rate=.08,random_state=f).fit(A[F!=f][X],A.t[F!=f]) for f in range(5)]
rd=lambda MS,B,g:1000*np.mean([m.predict_proba(B.assign(g=np.clip(g,-46,46))[X])[:,1].mean() for m in MS])
if __name__=="__main__":
  for l in ("P0","v0"):
      A=mlb(l+'-F'); B=our(l+'-g8F',D['g8']); MA,MB=model(A),model(B); h=B.y<547
      print(l,'g8\'s balls tossed %.1f, MLB\'s %.1f'%(av(B),av(A)))
      print('   model of MLB\'s bench: our balls as they are %.1f, MLB\'s shape by hand and speed %.1f, by launch too %.1f | zero, half our seasons laid on the other half\'s shape %.1f from %.1f'%(rd(MA,B,B.g.values),rd(MA,B,old(A,B,A)),rd(MA,B,old(A,B,A,True)),rd(MA,B[h],old(A,B[h],B[~h])),rd(MA,B[h],B[h].g.values)))
      print('   model of OUR balls on the bench: as they are %.1f, MLB\'s shape %.1f, by launch too %.1f; MLB\'s balls read by it %.1f'%(rd(MB,B,B.g.values),rd(MB,B,old(A,B,A)),rd(MB,B,old(A,B,A,True)),rd(MB,A,A.g.values)))
      print('   weighting: direction by hand and speed %.1f, with launch %.1f'%(av(B,wt(B,A,['R','g','ev'])),av(B,wt(B,A,['R','g','ev','la']))),flush=True)
  for y in (2024,2025,2026): m=q[(q.y==y)]; A=mlb('v0-F',(y,)); print(y,'MLB\'s true through %.1f; today\'s legs on those balls %.1f; share past 95 mph %.1f'%(1000*(m.pos>=7).mean(),av(A),100*(m.ev>=95).mean()))
