# 7b2g4d (737) part 1: fouls by how well the ball was hit.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
a=mlb(); f=fouls(); o=us(); bips(o,a); o=o[~o.high]; a,f=a[~a.high],f[~f.high]; ga=a[['la','ev']].notna().all(axis=1); gf=f[['la','ev']].notna().all(axis=1); print('MLB with exit speed and launch: in play %.3f, fouls %.3f'%(ga.mean(),gf.mean())); wf,wa=1/gf.mean(),1/ga.mean(); A,F_=a[ga],f[gf]
E5=((-9,65,'under 65'),(65,75,'65 to 75'),(75,85,'75 to 85'),(85,95,'85 to 95'),(95,199,'95 up'),(95,105,'95 to 105'),(-9,199,'all'))
def cell(q,lo,hi,e0,e1): return q[(q.la>=lo)&(q.la<hi)&(q.ev>=e0)&(q.ev<e1)]
def m(lo,hi,e0,e1):
    x,y=cell(A,lo,hi,e0,e1),cell(F_,lo,hi,e0,e1); v=lambda wf,wa:[100*wf*(y.y==k).sum()/(wf*(y.y==k).sum()+wa*(x.y==k).sum()) for k in sorted(a.y.unique())]; p,q=v(1,1),v(wf,wa); return np.mean(p),np.mean(q),np.std(q,ddof=1)/3**.5
print('of 100 touched, foul: MLB as tracked, MLB with the untracked spread (error), ours (error) | our routes: glanced, backward, beaten down, uncaught in foul ground')
for lo,hi,n in LG+((-99,99,'all launches'),):
    for e0,e1,en in E5:
        x=cell(o,lo,hi,e0,e1); g=x.groupby('y').fair.mean(); s=np.std(100*g,ddof=1)/2; k=m(lo,hi,e0,e1); print('  %-12s %-9s %5.1f %5.1f (%.1f) | %5.1f (%.1f) |'%(n,en,*k,100-100*x.fair.mean(),s),T([100*(x.route==r).mean() for r in (1,2,3,4)]))
d=them(); c=cuts(d)
print('by depth, tracked, deepest first: MLB | ours | our glanced and backward')
for lo,hi,n in LG+((-99,99,'all launches'),):
    D,O=[q[(q.la>=lo)&(q.la<hi)] for q in (d,o)]; bd,bo=band(D,c),band(O,c); print('  %-12s'%n,T([100-100*D.fair[bd==j].mean() for j in range(6)]),'|',T([100-100*O.fair[bo==j].mean() for j in range(6)]),'|',T([100*(O.route[bo==j]<3).mean() for j in range(6)]))
