# how much of the judged rows is implied by the inputs: the tables played on MLB's own states against MLB's own endings (exact sums, no draws)
import sys,os,json,math,collections
import numpy as np, pandas as pd
A=sys.argv[2]; sys.path.insert(0,A+'/r24-07b2y3d2'); sys.path.insert(0,A+'/r24-07b2y3d')
import rows747 as Rw, shares744 as Z
RE=pd.read_pickle(sys.argv[1]+'/re645.pkl'); Y=json.load(open(sys.argv[3]))['ERR.bases']
M=Z.kinds(Rw.mlb()); M=M[M.K.isin(Rw.K5)]
def val(occ,o,e):
    runs=sum(1 for v in e if v==4); occ2=sum(1<<(v-1) for v in e if v and 0<v<4); return runs+RE[occ2,o]-RE[occ,o], runs, sum(max(0,v-(i if i else 0)) for i,v in enumerate(e) if v)
R=collections.defaultdict(lambda:np.zeros(7)); 
for k,occ,o,bt,r1,r2,r3 in zip(M.K,M.occ.astype(int),M.o.astype(int),M.bt,M.r1,M.r2,M.r3):
    e=(int(bt),)+tuple(int(r) if occ>>i&1 else 0 for i,r in enumerate((r1,r2,r3))); a=val(occ,o,e); t=Y[k][int(o==2)][occ]; tw=tr=tb=0
    for row in t:
        ee=(row[1],)+tuple(x or 0 for x in row[2:]); v=val(occ,o,ee); tw+=row[0]*v[0]; tr+=row[0]*v[1]; tb+=row[0]*v[2]
    for key in (k,'ALL'): R[key]+=np.array([1,a[0],tw,a[1],tr,a[2],tb])
G=7288/2430
for k in Rw.K5+['ALL']:
    n,aw,tw,ar,tr,ab,tb=R[k]; print('%-8s n %4d  run value of the ending, MLB %.4f, tables on MLB\'s states %.4f (diff %+.4f) | runs on the play a season MLB %.1f tables %.1f | bases taken a play MLB %.3f tables %.3f'%(k,n,aw/n,tw/n,(tw-aw)/n,ar/G,tr/G,ab/n,tb/n))
