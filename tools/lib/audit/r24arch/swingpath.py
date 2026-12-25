# What Swing Path is worth to MLB's hitters: runs, homers and misses for an SD of mean launch angle and of attack angle, by hitters and by the same hitter a year apart, and its shape (state.md 496s). python3 -I swingpath.py CONTACT_WHY.py  (writes w.pkl here once)
import sys,os,pandas as pd,numpy as np,glob
src=open(sys.argv[1]).read()
if not os.path.exists('w.pkl'): exec(src.split('def fit')[0])
a=pd.read_pickle('w.pkl')
def fit(T,y,X,k=1):
    D=pd.get_dummies(T.y,drop_first=True).astype(float).values; M=np.column_stack([np.ones(len(T))]+[T[c].values.astype(float) for c in X]+[D]); W=T.pa.values; A=np.linalg.inv(M.T@(M*W[:,None])); b=A@(M.T@(W*T[y].values)); r=T[y].values-M@b; S=np.zeros((M.shape[1],)*2)
    for i in np.unique(T.id): j=T.id.values==i; u=M[j].T@(W[j]*r[j]); S+=np.outer(u,u)
    return b[k],np.sqrt((A@S@A)[k,k])
C=[('bat speed held',['bat']),('and zone sense',['bat','chase','zsw']),('and squared up',['bat','chase','zsw','q'])]
def sd(T,v): return T[v].std()
for lo in (100,200,350):
    T=a[a.pa>=lo].dropna(subset=['lm','aa','bat','q','chase','zsw','xrun']).copy(); print(f'\n{lo}+ PA, n {len(T)}; SD of mean launch {sd(T,"lm"):.2f}, attack angle {sd(T,"aa"):.2f}, r {T.lm.corr(T.aa):.2f}; r launch with bat speed {T.lm.corr(T.bat):.2f}')
    for v in ('lm','aa'):
        for n,X in C: print(f'  {v} {n:16s}',' | '.join('%s %+.3f (%.3f)'%(y,*[q*sd(T,v) for q in fit(T,y,[v]+X)]) for y in ('run','xrun','hrg','misses','Kp')),'  per SD')
    for v in ('lm','aa'):
        T['v']=(T[v]-T[v].mean())/sd(T,v); T['v2']=T.v**2-1; print('  curve',v,'line %+.3f (%.3f)'%fit(T,'run',['v','v2','bat','chase','zsw']),'bend %+.3f (%.3f)'%fit(T,'run',['v','v2','bat','chase','zsw'],2))
b=a.copy(); b['y']+=1
for lo in (150,300):
    W=a[a.pa>=lo].merge(b[b.pa>=lo],on=['id','y'],suffixes=('','0')); cs=['lm','aa','bat','chase','zsw','q','run','xrun','hrg','misses','Kp']; D=pd.DataFrame({c:W[c]-W[c+'0'] for c in cs}); D['id']=W.id; D['y']=W.y; D['pa']=2/(1/W.pa+1/W.pa0); D=D.dropna(); 
    for v in ('lm','aa'): s=sd(a[a.pa>=350],v); print('same hitter a year apart',lo,len(D),v,' | '.join('%s %+.3f (%.3f)'%(y,*[q*s for q in fit(D,y,[v,'bat','chase','zsw'])]) for y in ('run','xrun','hrg','misses','Kp')),' per SD between hitters')
