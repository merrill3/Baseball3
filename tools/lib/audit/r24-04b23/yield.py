# MLB: the ball's direction less what the bat's direction and the launch tell, by the place along the bat: does the bat's end give way?   SCR=.. python3 yield.py
import os,numpy as np,pandas as pd; from scipy.optimize import least_squares; S=os.environ['SCR']; o=pd.read_pickle(S+'/m/own.pkl'); o=o[(o.pull.abs()<45)&o.attack_angle.notna()&o.swing_path_tilt.notna()]; o['bd']=-o.attack_direction
tz=np.radians(np.clip(33.2-7*(o.plate_z-2.25),15,45)); u=np.clip(o.launch_angle-o.attack_angle,-70,70); X=np.column_stack([np.ones(len(o)),o.bd,-np.tan(tz)*u,o.ins]); f=o.place.between(30,42); b=np.linalg.lstsq(X[f],o.pull[f],rcond=None)[0]; r=o.pull-X@b; print('pull = %.1f + %.2f bat + %.2f tilt x launch less bat + %.1f ft inside (balls met 30 to 42 in)'%tuple(b))
E=[-9,26,30,34,38,42,46,50,54,58,99]; c=pd.cut(o.place,E,labels=E[:-1])
P=lambda n,g:print(n.ljust(26),' '.join('%6.1f'%x for x in g))
print(' '*26,' '.join('%6d'%e for e in E[:-1]))
for n,m in(('all',f|True),('launch under 0',o.launch_angle<0),('0 to 10',o.launch_angle.between(0,10)),('10 to 25',o.launch_angle.between(10,25)),('25 to 50',o.launch_angle.between(25,50)),('over 50',o.launch_angle>50),('fast',o.k=='fast'),('breaking',o.k=='breaking'),('slow',o.k=='slow')): g=r[m].groupby(c[m],observed=False); P(n+': median',g.median()); P('   spread',g.std())
l=1-o.kept; q=pd.cut(l,[-9,.03,.06,.09,.13,.18,.25,.35,.5,1],labels=False)
for n,m in(('end (place 42+)',o.place>42),('middle',o.place.between(34,42)),('hands (under 34)',o.place<34)): g=r[m].groupby(q[m]); P('by exit speed lost, '+n,g.median()); P('   spread',g.std())
# is the place's left spread the bat's direction?
g=o; A=np.column_stack([g.front-30,g.ins,g.plate_z-2.4,np.ones(len(g))]); e=lambda y:y-A@np.linalg.lstsq(A,y,rcond=None)[0]; d,a=e(g.bd),e(g.place); print('bat direction left %.1f degrees, place left %.1f in, together %.2f; degrees an inch %.2f'%(d.std(),a.std(),np.corrcoef(d,a)[0,1],np.polyfit(a,d,1)[0]),'left over then %.1f'%(d-np.polyval(np.polyfit(a,d,1),a)).std()); q=pd.cut(a,[-30,-8,-5,-3,-1,1,3,5,8,30],labels=False); print('bat direction by place left:',d.groupby(q).mean().round(1).tolist()); 
D=pd.cut(g.front,[0,18,24,30,36,42,48,70],labels=False); print('by depth: degrees an inch',[round(np.polyfit(a[D==i],d[D==i],1)[0],2) for i in range(7)],'place left',[round(a[D==i].std(),1) for i in range(7)])
z=(o.pull-X@b); w=-np.tan(tz)*u*b[2]+b[1]*o.bd+b[3]*o.ins+b[0]
for lo,hi in((38,42),(42,46),(46,50),(50,54),(54,58)): m=o.place.between(lo,hi)&o.launch_angle.between(-60,75); s=np.polyfit(w[m],o.pull[m],1); print('place %d to %d: pull = %.2f x told %+.1f, spread left %.1f'%(lo,hi,*s,(o.pull[m]-np.polyval(s,w[m])).std()))
