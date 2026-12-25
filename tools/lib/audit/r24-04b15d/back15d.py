# Three readings for the rule (MLB 2024 to 2026).   SCR=.. PIT=.. python3 back15d.py [ARM SEED,SEED]    after dir15d.py
import sys,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-04b15c',H+'/../r24-04b19']
from dir15d import con; from coll import hit; from scipy.stats import norm
S=os.environ['SCR']; d=con(); SP={'FF':19,'SI':14,'FC':8,'SL':2,'ST':-4,'CU':-17,'CH':10,'FS':7}; d['vp']=.915*d.release_speed
print('1. fouls by launch and by exit speed over the pitch\'s speed at the plate: share in play; expected share kept by the lines (dir15d, 85+ mph rule)')
E=[0,.6,.7,.75,.8,.85,.9,.95,1,1.05,1.1,1.2,2]; R=[(-60,-40,45.4,1.64,16.2),(-40,-25,31.6,1.41,11),(-25,-15,25.3,1.33,9.5),(-15,-5,21.2,1.47,9.6),(-5,5,16.3,1.71,9.8),(5,15,8.4,1.85,10.2),(15,25,-1.7,1.93,11.1),(25,40,-14.5,2.2,14.3),(40,60,-33,2.8,21.3)]
q=d.launch_speed/d.vp; print(' '*9+' '.join('%9.2f'%v for v in E[1:]))
for a,b,A,B,s in R:
    x=d[(d.u>=a)&(d.u<b)]; k=norm.cdf((45-A-B*x.a)/s)-norm.cdf((-45-A-B*x.a)/s); i=np.digitize(q[x.index],E)-1; print('%4d %3d '%(a,b)+' '.join('%4.2f %4.2f'%(x.fair.values[i==j].mean(),k[i==j].mean()) if (i==j).sum()>80 else '    -    ' for j in range(12)),'| n',len(x))
# where the collision puts balls that go back: true angle 90 to 180 read as 180 less it
print('   the collision: exit speed over the pitch\'s for a ball at 150, 140, 130, 120, 110 degrees (Savant would read 30 40 50 60 70), four-seamer 94, sinker, curve 79; bat 71 up 9')
for t,v,g in(('FF',94,4.9),('SI',93.5,5.8),('CU',79,9.2)):
    th=np.arcsin(np.linspace(.3,.999,3000)); L,e,_=hit(th,v*.915,71.,g,9.,SP[t]*1.25/1.25,ES=.00091); L=np.where(L<0,L+360,L); print('   ',t,' '.join('%.2f'%(e[np.argmin(abs(L-w))]/(v*.915)) for w in(170,160,150,140,130,120,110,100)),'(170 160 150 .. 100)')
print('2. the bat\'s direction by depth and what else (degrees); all balls hit, tracked')
d['dv']=d.release_speed-d.groupby('t').release_speed.transform('mean'); d['z0']=d.plate_z-2.5; d['tl']=d.swing_path_tilt-32; d['at']=d.attack_angle-9; d['y0']=d.front-30; d['one']=1.
for c in(['one','y0'],['one','y0','inn'],['one','y0','inn','z0'],['one','y0','inn','z0','tl','at']): X=d[c].values.astype(float); y=d.a.values.astype(float); k=np.isfinite(X).all(1); b,*_=np.linalg.lstsq(X[k],y[k],rcond=None); r=y[k]-X[k]@b; print('  ',' '.join('%s %.2f'%z for z in zip(c,b)),'| left %.2f'%r.std())
c=np.digitize(d.front,[15,20,23,26,29,32,35,38,43]); print('   by depth, middles',[(round(d.front.values[c==i].mean(),1),round(d.a.values[c==i].mean(),1),round(d.a.values[c==i].std(),1)) for i in range(10)]); print('   depth of balls hit 10 25 50 75 90, spread',np.percentile(d.front,[10,25,50,75,90]).round(1),'%.1f'%d.front.std(),'| bat direction',np.percentile(d.a,[10,25,50,75,90]).round(1),'%.1f'%d.a.std())
print('   within hitters: ',end=''); g=d.groupby('batter'); yy=d.a-g.a.transform('mean'); xx=d.front-g.front.transform('mean'); print('%.2f an inch, left %.1f; hitters\' own means differ by %.1f'%((xx*yy).sum()/(xx*xx).sum(),(yy-xx*(xx*yy).sum()/(xx*xx).sum()).std(),g.a.mean()[g.size()>400].std()))
print('3. centre and spread by the share of the collision\'s exit speed kept (fair balls 5 to 25 and -25 to -5; cut-bell fits)')
from dir15d import joint
th=np.radians(np.arange(-88,88.1,4)); f=pd.read_pickle(S+'/m/con.pkl'); D=f.D.reindex(d.index).values; k=np.isfinite(D); x=d[k].copy(); D=D[k]; _,e,_=hit(np.arcsin(np.clip(D/2.7,-.999,.999)),x.vp.values,x.bat_speed.values,-x.vaa.values,x.attack_angle.values,x.t.map(SP).values,ES=.00091); x['k']=x.launch_speed/e; print('   share kept, 10 25 50 75 90, fair:',np.nanpercentile(x.k[x.fair],[10,25,50,75,90]).round(3)); x.to_pickle(S+'/m/dirk.pkl')
for a,b in((-40,-25),(-25,-5),(-5,5),(5,15),(15,25),(25,40)):
    for u,v in((.4,.65),(.65,.75),(.75,.82),(.82,.88),(.88,.94),(.94,1.1)):
        z=x[(x.u>=a)&(x.u<b)&(x.k>=u)&(x.k<v)]; z=z if len(z)<8000 else z.sample(8000,random_state=1); print('  %4d %3d kept %.2f-%.2f n %5d'%(a,b,u,v,len(z)),' '.join('%6.2f'%w for w in joint(z)) if z.fair.sum()>200 else '-')
if len(sys.argv)>1:
    from lib19 import ours; o=ours(sys.argv[1],[int(s) for s in sys.argv[2].split(',')]); o=o[~o.whiff]; T='FF SI FC SL ST CU CH FS'.split(); print('4. depth of balls hit, ours and MLB\'s: middle, 10th, 90th, spread; by place'); P=lambda v:' '.join('%5.1f'%w for w in(*np.nanpercentile(v,[50,10,90]),np.nanstd(v)))
    for i,t in enumerate(T): print('  ',t,P(o.dep[o.t==i]),'|',P(d.front[d.t==t]))
    y=o[o.dep.notna()]; b,c=np.polyfit(y.ins,y.dep,1),np.polyfit(d.inn,d.front,1); print('   an inside foot: ours %.1f, MLB %.1f'%(b[0],c[0]),'| tracked in ours %.3f'%o.dep.notna().mean())
