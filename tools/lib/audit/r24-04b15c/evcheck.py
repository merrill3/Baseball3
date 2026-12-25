# Part 1: the collision's exit speed against MLB's, by launch less the bat's own angle: MLB's median and 90th percentile as a share of their own best, fair and foul; beside plain and variants.   SCR=.. python3 evcheck.py
import sys,os,numpy as np,pandas as pd; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from coll import hit
d=pd.read_pickle(os.environ['SCR']+'/m/sw.pkl'); d=d[(d.whiff!=1)&d.launch_angle.notna()&d.launch_speed.notna()&(d.bat_speed>55)&d.attack_angle.notna()&d.vaa.notna()&(d.plate_x.abs()<.7)&d.plate_z.between(1.6,3.4)]
d=d.assign(rel=d.launch_angle-d.attack_angle,top=1.2277*d.bat_speed+.2277*.9*d.release_speed); d['sq']=d.launch_speed/d.top
E=[-85,-75,-65,-55,-45,-35,-25,-15,-5,5,15,25,35,45,55,65,75,85]; M=[(a+b)/2 for a,b in zip(E,E[1:])]
SP={'FF':19,'SI':14,'FC':8,'SL':2,'ST':-4,'CU':-17,'CH':10,'FS':7}; V=[('2/7, fixed bounce',dict()),('.33',dict(B=.33)),('2/7, bounce by speed',dict(ES=.00091)),('.33, bounce by speed',dict(B=.33,ES=.00091)),('.33, by speed, slips .5',dict(B=.33,ES=.00091,MU=.5)),('.33, by speed, slips .35',dict(B=.33,ES=.00091,MU=.35)),('.33, bounce x2',dict(B=.33,ES=.0018))]
W={}
for t in ('FF','SI','SL','CU','CH'):
    q=d[d.t==t]; vb=q.release_speed.median()*.915; g=-q.vaa.median(); p=q.attack_angle.median(); va=q.bat_speed.median(); print('\n%s ball %.0f mph down %.1f, bat %.0f up %.1f; rel:'%(t,vb,g,va,p),' '.join('%4d'%m for m in M))
    def row(x,f): v=[f(y) if len(y)>60 else np.nan for a,b in zip(E,E[1:]) for y in [x.sq[(x.rel>=a)&(x.rel<b)]]]; return np.array(v)/np.nanmax(v[6:12])
    R={}
    for n,x in(('fair',q[q.inplay==1]),('foul',q[q.foul==1])):
        for k,f in(('p50',np.median),('p90',lambda y:np.quantile(y,.9))): R[n+k]=row(x,f); print('  MLB %s %s        '%(n,k),' '.join('%4.0f'%(100*v) for v in R[n+k]))
    for n,k in V:
        th=np.radians(np.arange(-88,88.1,.25)); L,ev,_=hit(th,vb,va,g,p,SP[t],**k); r=np.interp(M,np.maximum.accumulate(L-p),ev/ev.max()); e=r-R['fairp90']; W.setdefault(n,[]).append(e); print('  %-24s'%n,' '.join('%4.0f'%(100*v) for v in r),'| mean miss %.3f'%np.nanmean(abs(e)))
print(); [print('%-26s mean miss from the fair 90th percentile, all five types: %.4f; past 40 degrees %.4f'%(n,np.nanmean(np.abs(v)),np.nanmean(np.abs(np.array(v)[:,[0,1,2,3,4,12,13,14,15,16]])))) for n,v in W.items()]
