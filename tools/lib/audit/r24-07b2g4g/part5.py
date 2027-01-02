# 7b2g4g (752) part 5: bat speed of the missed swings beside the touched, same pitch.   python3 -I -B -W ignore part5.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
m,o=both(); M,U=prep(m),prep(o); f=lambda x:(x.mean(),x.std(),*np.percentile(x,[10,50,90]))
print('bat speed less the own mean: mean, SD, 10, 50, 90 (raw)')
for n,q in (('MLB',M),('ours',U)):
    for r,i in (('missed',q.res==0),('foul',q.res==1),('fair',q.res==2),('two strikes missed',(q.res==0)&q.two),('two strikes touched',(q.res>0)&q.two),('under two missed',(q.res==0)&~q.two),('under two touched',(q.res>0)&~q.two)): print('  %-5s%-20s n %7d'%(n,r,i.sum()),T(f(q.d[i].values),'%+.2f'))
def same(q): # touched reweighted to the misses' cells: kind, speed class, side, height (sixths by thirds), strikes
    c=pd.factorize(q.kind*1000+q.v*100+q.sd*20+q.ht*4+q.two)[0]; a=(q.res==0).values; n1=np.bincount(c[a],minlength=c.max()+1); n0=np.bincount(c[~a],minlength=c.max()+1); w=(n1/np.maximum(n0,1))[c[~a]]; x=q.d.values[~a]; i=np.argsort(x); cw=np.cumsum(w[i])/w.sum(); mu=(x*w).sum()/w.sum(); sd=np.sqrt((w*(x-mu)**2).sum()/w.sum()); return np.array([q.d.values[a].mean()-mu,q.d.values[a].std()-sd,*[np.percentile(q.d.values[a],p)-x[i][np.searchsorted(cw,p/100)] for p in (10,50,90)]])
print('\nmissed less touched at the same pitch (kind, speed class, side, height, strikes): mean, SD, 10, 50, 90 (error of each, the years\' or seasons\' spread)')
for k in (None,0,1,2):
    for n,q in (('MLB',M),('ours',U)):
        x=q if k is None else q[q.kind==k]; v=same(x); Y=np.array([same(x[x.y==y]) for y in sorted(x.y.unique())]); s=Y.std(0,ddof=1)/np.sqrt(len(Y)); print('  %-10s %-5s'%('all' if k is None else KN[k],n),' '.join('%+.2f (%.2f)'%z for z in zip(v,s)))
