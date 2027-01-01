# 7b2f31 (700), after rows were seen: the chosen numbers on the other arms' balls; 90 up for the three, and why they stayed home.   python3 -I -W ignore after31.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib31 import *; from scipy.optimize import differential_evolution
m=F1(mlb27()); m6=mlb26(); O={a:F1(ours31(m6,a)) for a in ('t7b','t7bn','t8')}; W1=lambda d:d.went; X=(.1012,.0297)
CE=[(p,i) for p in (4,5,6) for i in (0,1)]; cell=lambda d,p,i:(d.end==p).values&(d.ev>=EV[i][0]).values&(d.ev<EV[i][1]).values; M=[pc(m[cell(m,p,i)],W1) for p,i in CE]
def rows(o,g): return [(lambda x,y:(100*x.mean(),100*se(x.mean(),len(x),[x[y==s].mean() for s in np.unique(y)])))(g[cell(o,p,i)],o.y.values[cell(o,p,i)]) for p,i in CE]
mis=lambda o,g:sum(((b[0]-a[0])/np.hypot(a[1],b[1]))**2 for a,b in zip(M,rows(o,g)))
allo=pd.concat([o.assign(y=o.y+10*j) for j,o in enumerate(O.values())],ignore_index=True)
for n,o in list(O.items())+[('all three',allo)]:
    print(n,'(b) as fitted:',' '.join('%.1f'%b[0] for b in rows(o,replay(o,'b',X))),'misfit %.1f'%mis(o,replay(o,'b',X)),'| refitted',end=' '); s=differential_evolution(lambda x:mis(o,replay(o,'b',x)),[(-.5,1.2),(-.1,.3)],seed=5,popsize=12,maxiter=30); print('%.3f %.4f misfit %.1f'%(*s.x,s.fun))
for k,x in (('a',(.2155,)),('c',(.3024,-.0083)),('d',(.1571,.3154))): print('all three, form',k,'as fitted, misfit %.1f'%mis(allo,replay(allo,k,x)))
h=lambda d:d[d.end.isin([4,5,6])&(d.ev>=90)]; print('90 up, the three, went: MLB %.1f (%.1f)'%pc(h(m),W1)[:2],*['%s %.1f (%.1f)'%(a,*pc(h(o),W1)[:2]) for a,o in O.items()])
o=h(O['t8']); z=o[~o.went]; n=len(o); g=z.mar.values; r=(z.inf==1).values&(z.f31==1).values
l=(z.lost_>0).values; print('of 100 of them not gone: no race (caught in the air) %.1f; after a misplay %.1f; else the runner beats the ball %.1f; race 0 to .12 %.1f; .12 to his bar %.1f; over the bar %.1f'%tuple(100*q.sum()/n for q in (~r,r&l,r&~l&(g<=0),r&~l&(g>0)&(g<=.12),r&~l&(g>.12)&(g<=ask(z,'b',X)),r&~l&(g>.12)&(g>ask(z,'b',X)))))
