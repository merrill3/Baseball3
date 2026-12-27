# Part 1.1 B: our own balls beside MLB's in the same cell: what differs besides speed, launch and direction, and what each difference is worth in homers.   python3 swap.py OURS.fly ..
from lib7d import *; from fork import reps
from scipy.spatial import cKDTree
o=ours(*sys.argv[1:]); o=o[o.foul==0]; N=len(o); o=o[o.la.between(12,62)&(o.ev>=80)&(o.park!=MTL)].reset_index(drop=True); N=N*29/30
m,NM=mlb((2024,2025,2026)); m=aim(m)
T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
for d in (o,m): d['D']=pd.cut(d.p,D6,labels=False); d['in_']=(d.p.abs()<=45)
f=lambda d:d[(d.ev>=98)&d.la.between(20,40)]
print('98 up, 20 to 40, six directions, opposite to pulled')
for n,d in (('MLB',m),('ours',o)):
    q=f(d); g=q.groupby('D'); print(n,'share',T(g.size()/len(q)*100),'| homers',T(100*(g.hr.mean() if n=='MLB' else (q.hit==4).groupby(q.D).mean())))
    for k,w in (('ev',1),('la',1),('p',1),('aa',1),('s0',1)): print('    ',k,T(g[k].mean(),6,w),'| spread',T(g[k].std(),6,w))
    print('     turn in the air',T((q.p-q.s0).groupby(q.D).mean()))
# homers of our balls flown again: as they are; with the attack angle of the MLB ball nearest in speed, launch and direction; with its start direction too
X=lambda d:np.c_[d.ev/1.5,d.la/1.5,d.p/3]
t=cKDTree(X(m)); i=t.query(X(o),k=4)[1][np.arange(len(o)),np.random.default_rng(1).integers(0,4,len(o))]; H={}
def run(d): return np.mean([(x.clear>=0).values for x in reps(d)],0)
a=aim(o); H['as played (its own draws and parks)']=(o.hit==4).values*1.; H['flown again']=run(o); H['aimed at where it was fielded']=run(a); b=o.copy(); b['aa']=m.aa.values[i]; b['p']=o.p; H["MLB's attack, aimed the same"]=run(aim(b)); b['s0']=o.s0; H["MLB's attack, our start"]=run(b)
mm=m.iloc[i].reset_index(drop=True); H["the nearest MLB ball itself, in our game"]=run(mm); H['what that MLB ball did']=mm.hr.values
for k,h in H.items(): q=(o.ev>=98)&o.la.between(20,40); print('%-42s of 100 fair %.2f |'%(k,h.sum()/N*100),T(100*pd.Series(h[q]).groupby(o.D[q].values).mean()))
