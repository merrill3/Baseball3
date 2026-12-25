# What moving home plate in Savant's hit coordinates does to direction's targets: MLB as read before, MLB with home where hc.py finds it, our arms (state.md 508).   SCR=.. python3 home18b.py ARM,.. FROM-TO
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; a,b=map(int,sys.argv[2].split('-')); D=[]
for n,f in(('MLB, old home','mlbg-old'),('MLB, home moved','mlbg')): d=pd.read_pickle(f'{S}/m/{f}.pkl'); d=d[~d.bunt&(d.pull.abs()<60)]; D.append((n,d.la.values,d.ev.values,d.pull.values,d.k.values,d.r.values))
for A in sys.argv[1].split(','): q=np.concatenate([np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17) for s in range(a,b+1)]); c=q[:,5].astype(int); D.append((A,q[:,1],q[:,0],np.where(q[:,4]>0,q[:,2],-q[:,2]),np.where(c>=8,c-7,0),None))
print('%-17s'%''+'  '.join('%16s'%n for n,*_ in D)); P=lambda n,f,k="%16.1f":print("%-17s"%n+"  ".join(k%f(*x[1:]) for x in D))
for t,g in(('pull line 30+',lambda p:p>=30),('middle',lambda p:abs(p)<30),('other line',lambda p:p<=-30)): P('2B '+t,lambda l,e,p,k,r:1000*((k==2)&g(p)).mean())
for t,lo,hi in(('grounders',-91,10),('liners',10,25),('flies',25,50),('pop-ups',50,91)):
    w=lambda l:(l>=lo)&(l<hi)
    P(t+' mean',lambda l,e,p,k,r:p[w(l)].mean()); P('  spread',lambda l,e,p,k,r:p[w(l)].std()); P('  % 15+ pulled',lambda l,e,p,k,r:100*(p[w(l)]>15).mean()); P('  % 15+ other',lambda l,e,p,k,r:100*(p[w(l)]<-15).mean()); P('  % 30+ pulled',lambda l,e,p,k,r:100*(p[w(l)]>30).mean()); P('  % 30+ other',lambda l,e,p,k,r:100*(p[w(l)]<-30).mean())
B=[-60,-35,-25,-12,0,12,25,35,60]; print('hits on grounders of 85+ mph in the outfield, median feet; edges',B)
for n,l,e,p,k,r in D[:2]: print('  %-17s'%n+' '.join('%5.0f'%np.median(r[(l<10)&(e>=85)&(k>0)&(r>150)&(p>=x)&(p<y)]) for x,y in zip(B,B[1:])))
