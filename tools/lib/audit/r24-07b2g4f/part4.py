# 7b2g4f part 4: inside pitches, 38 to 41 inches out against 26 to 29, speeds held, then kind and height too.   python3 -I -B -W ignore part4.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib750 import *
BE=[62,65,68,70,72,74,76,79]; ME=[82,86,90,93,96]; ZE=[2.,3.]
def w(q,c): # overlap weights by cell: both windows get the same cells
    n=[np.bincount(c[q.near==i],minlength=c.max()+1).astype(float) for i in (1,0)]; t=n[0]*n[1]/np.maximum(n[0]+n[1],1); i=q.near.values; N=np.where(i==1,n[0][c],n[1][c]); return t[c]/np.maximum(N,1),t.sum()
def qt(x,ww,p): i=np.argsort(x); k=np.cumsum(ww[i]); return x[i][np.searchsorted(k,np.array(p)*k[-1])]
def loss(q,c):
    u,_=w(q,c); a=(q.near==1).values; e=q.ev.values; h=100.*(e>=95); f=lambda s:np.r_[np.average(h[s],weights=u[s]),np.average(e[s],weights=u[s]),qt(e[s],u[s],[.25,.5,.75,.9])]; return f(a)-f(~a)
for n,q in sides():
    q=full(q); q=q[(q.ins>=SC[1])&(q.dep.between(38,41,inclusive='left')|q.dep.between(26,29,inclusive='left'))].reset_index(drop=True); q['near']=(q.dep>=38)*1
    for g,a,b in (('all launches',-99,99),('under 10',-99,10),('10 to 25',10,25),('25 up',25,99)):
        x=q[(q.la>=a)&(q.la<b)].reset_index(drop=True); s=np.digitize(x.bs,BE)*6+np.digitize(x.mph,ME); z=np.digitize(x.z,ZE)
        for t,c in (('speeds',s),('+ kind',s*3+x.kind),('+ kind, height',(s*3+x.kind)*3+z),('mph, kind, height (bat speed free)',(np.digitize(x.mph,ME)*3+x.kind)*3+z)):
            c=pd.factorize(c)[0]; v=loss(x,c)
            if n=='MLB':
                r=np.random.default_rng(1); ids=pd.factorize(x.cl)[0]; I=pd.Series(np.arange(len(x))).groupby(ids).indices; D=[]
                for _ in range(40): k=np.concatenate([I[j] for j in r.integers(0,len(I),len(I))]); D.append(loss(x.iloc[k].reset_index(drop=True),c[k]))
                e=np.std(D,0)
            else: e=np.std([loss(x[x.y==y].reset_index(drop=True),c[(x.y==y).values]) for y in SEEDS],0,ddof=1)/2
            yy=[loss(x[x.y==y].reset_index(drop=True),c[(x.y==y).values])[0] for y in sorted(x.y.unique())]
            print('%-5s %-13s %-36s lost, 12 deeper: hard %.1f (%.1f) | mean %.1f (%.1f), 25th %.1f (%.1f), 50th %.1f, 75th %.1f, 90th %.1f (%.1f) | hard, each'%(n,g,t,v[0],e[0],v[1],e[1],v[2],e[2],v[3],v[4],v[5],e[5]),T(yy),'n',len(x))
