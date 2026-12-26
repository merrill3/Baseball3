# 4b10e's shared parts: offset.py's table by level of use, the ties between counts (walkparts.py's), and the walk rate each pitcher's places alone would bring (a chain over the counts), for MLB, played seasons and re-thrown ones.
import pandas as pd,numpy as np,glob,sys,os; A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24arch'); sys.path.insert(0,A); from multiprocessing import Pool; import homeedge as H, walkspread as W, offset as O
T=['FF','SI','FC','SL','ST','CU','CH','FS']; CELL=lambda z,x:pd.cut(z,np.r_[-9,np.arange(.2,4.9,.3),12],labels=False)*100+pd.cut(abs(x),np.r_[-1,np.arange(.2,2.5,.2),12],labels=False)
USE=((300,800),(800,1500),(1500,99999)); G=['first pitch','behind','even, 0-1','2 strikes','3 balls']
def mlb(p='/root/w/he.pkl'): return W.prep(pd.read_pickle(p))
def played(x):
    F=[p for q in x.split(',') for p in sorted(glob.glob(q+'/pitches-*'))]
    with Pool(4) as P: return W.prep(pd.concat(P.map(H.one,F)))
def again(x):
    "re-thrown files (rethrow.js), one a season"
    L=[]
    for i,p in enumerate(x.split(',')): a=np.fromfile(p,'<f4').reshape(-1,8); d=pd.DataFrame(a,columns=['pid','g','ti','same','c','x','z','role']); d['u']=d.pid.astype(int).astype(str)+'|%d'%i; L.append(d)
    d=pd.concat(L,ignore_index=True); d['t']=np.array(T)[d.ti.astype(int)]; d['c']=d.c.astype(int); d['same']=d.same.astype(int); d['g']=d.g.astype(int); d['cell']=CELL(d.z,d.x); return d
def balls(M): return M.assign(b=M.description.isin(['ball','blocked_ball','hit_by_pitch'])*100.).groupby([M.c%3,'cell']).b.mean()
def val(D,ball): D=D.assign(v=ball.reindex(pd.MultiIndex.from_arrays([D.c%3,D.cell])).values); return D[D.v.notna()].reset_index(drop=True)
def table(n,D):
    q=O.parts(D); t=q.n.sum(axis=1); r=[]
    for a,b in USE:
        e=q[(t>=a)&(t<b)]; s=lambda v:max(0,O.C(e,v,v))**.5; k=[s('far0'),s('size0'),s('mz0'),s('ball0')]; r.append(k); print('%-10s %5d-%-4s (%d) | middle %.3f | scatter %.3f | height %.3f | balls %.2f | tie middle~scatter %+.2f'%(n,a,b if b<9e4 else 'up',len(e),*k,O.C(e,'far0','size0')/max(1e-9,k[0]*k[1])))
    return r
def grp(c): return np.where(c>=9,4,np.where(c%3==2,3,np.where(c==0,0,np.where(np.isin(c,[3,6,7]),1,2))))
def ties(n,D,rep=1):
    D=D.assign(d=D.v-D.groupby(['t','same','c']).v.transform('mean'),k=grp(D.c)); q=D.groupby(['u','g','k']).d.agg(['mean','size']); a=q['mean'].unstack(['g','k']); m=q['size'].unstack(['g','k']); lo=25*rep
    def cov(i,j): x=a[[(0,i),(1,i),(0,j),(1,j)]]; ok=(m[[(0,i),(1,i),(0,j),(1,j)]]>=lo).all(axis=1); x=x[ok].values; return (np.cov(x[:,0],x[:,3])[0,1]+np.cov(x[:,1],x[:,2])[0,1])/2
    # walkparts.py asks only for the two groups at hand; a (g, k) pair listed twice when i == j is the same thing
    s=[max(cov(i,i) if False else np.cov(*a[[(0,i),(1,i)]][(m[[(0,i),(1,i)]]>=lo).all(axis=1)].values.T)[0,1],0)**.5 for i in range(5)]; R=np.array([[cov(i,j)/s[i]/s[j] if i!=j else 1 for j in range(5)] for i in range(5)])
    print('%-10s balls by count group, true sd: %s | ties: %s'%(n,' '.join('%s %.2f'%(G[i],s[i]) for i in range(5)),' '.join('%s~%s %.2f'%(G[i],G[j],R[i,j]) for i in range(5) for j in range(i+1,5)))); return s,R
