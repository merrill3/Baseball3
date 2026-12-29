# 7b2f9 (651), part 3: a map of hc (shift, two scales, turn) fitted on outfielders' catches, then laid on the infield.   python3 -I -W ignore map3.py
import pandas as pd,numpy as np
from scipy.optimize import least_squares
j=pd.read_pickle('/root/w/jb.pkl'); j=j[j.wp.notna()&~j.bunt]; N={3:'1B',4:'2B',5:'3B',6:'SS'}; dg=lambda x,y:np.degrees(np.arctan2(x,y))
print('the grid: every value of starts and points less 8, over 15, whole: %s'%{c:round(100*(((j[c]-8)%15)==0).mean(),2) for c in ('sx','sy','ix','iy')},'| x values',sorted(j.ix.unique())[10:18],'y values',sorted(j.iy.unique())[4:12])
o=j[(j.pos>=7)&(j.pos_==j.pos)&(j.hit==0)&(j.err==0)&(j.launch_angle>=20)]; o=o[np.hypot(o.tx-o.wx,o.ty-o.wy)<60]
raw=lambda z:(z.ix-1,z.iy-1)   # the cell's middle if the number is its middle less 1 (15k+8 = middle + .5..): kept apart from the +7, -6.5 below
def fit(z,X,Y):   # X = ax + sx (c wx + s wy); Y = ay + sy (-s wx + c wy)
    f=lambda p:np.r_[p[0]+p[2]*(np.cos(p[4])*z.wx+np.sin(p[4])*z.wy)-X,p[1]+p[3]*(-np.sin(p[4])*z.wx+np.cos(p[4])*z.wy)-Y]; s=least_squares(f,[0,0,1,1,0],loss='soft_l1',f_scale=10); return s.x
def lay(p,z): return p[0]+p[2]*(np.cos(p[4])*z.wx+np.sin(p[4])*z.wy),p[1]+p[3]*(-np.sin(p[4])*z.wx+np.cos(p[4])*z.wy)
say=lambda p:'shift %+.1f %+.1f ft, scales %.4f %.4f (%.3f %.3f ft a unit), turn %+.2f degrees'%(p[0],p[1],p[2],p[3],2.375*p[2],2.375*p[3],np.degrees(p[4]))
A=o[o.y<2026]; P=fit(A,A.tx,A.ty); print('outfield catches: 2024-25 n %d, 2026 n %d'%(len(A),(o.y==2026).sum())); print('  to our cell middles (ix+7, iy-6.5): 2024-25 '+say(P)); C=o[o.y==2026]; print('  2026 alone '+say(fit(C,C.tx,C.ty)))
print('  to the numbers as given (ix, iy): '+say(fit(A,A.ix,A.iy)))
for y,z in (('2024-25',A),('2026',C)): x,Y=lay(P,z); print('  left over %s, ft: x %+.2f sd %.1f, y %+.2f sd %.1f | by x (left, middle, right): %s'%(y,(z.tx-x).mean(),(z.tx-x).std(),(z.ty-Y).mean(),(z.ty-Y).std(),' '.join('%+.1f %+.1f;'%((z.tx-x)[k].mean(),(z.ty-Y)[k].mean()) for k in (z.tx<-80,z.tx.between(-80,80),z.tx>80))))
PK={h:fit(g,g.tx,g.ty) for h,g in A.groupby('home_team')}; print('  park maps, 10th to 90th: shift x %+.1f %+.1f, y %+.1f %+.1f, scales %.3f %.3f; %.3f %.3f, turn %+.2f %+.2f'%tuple(np.percentile([v[i]*(180/np.pi if i==4 else 1) for v in PK.values()],k) for i in range(5) for k in (10,90)))
q=j[(j.pos<7)&(j.launch_angle<10)&(j.mph>=60)&((j.wp-j.tp).abs()<=25)&(((j.hit==0)&(j.pos==j.pos_))|((j.hit==1)&(j.pos_>=7)))].copy(); q['thru']=q.hit==1
x,y=lay(P,q); q['m']=dg(x,y); X=np.zeros(len(q)); Y=np.zeros(len(q)); h=q.home_team.values
for k in PK: i=h==k; X[i],Y[i]=lay(PK[k],q[i])
q['mp']=dg(X,Y); S=j[(j.pos<7)]
print('the infield: written less tracked, degrees: as written | the outfield map laid on | each park\'s own map (error; 2026 alone for the map) | feet left, x y')
for t in (False,True):
    for p in (5,6,4,3):
        for s in 'RL':
            i=(q.thru==t)&(q.pos==p)&(q.stand==s); z=q[i]; e=lambda c:(z[c]-z.tp).mean(); print('  %s %s v %s n %6d  %+.1f | %+.1f | %+.1f (%.2f; %+.1f) | %+.1f %+.1f'%('through' if t else 'outs   ',N[p],s,len(z),e('wp'),e('m'),e('mp'),(z.m-z.tp).std()/len(z)**.5,(z.m-z.tp)[z.y==2026].mean(),(x[i]-z.tx).mean(),(y[i]-z.ty).mean()))
d=lambda c,k:np.average((q[c]-q.tp)[k]**2)**.5
for t,k in (('outs',~q.thru),('through',q.thru)): print('  %s, all: root mean square of the difference: written %.2f, mapped %.2f, by park %.2f'%(t,d('wp',k),d('m',k),d('mp',k)))
# the bag as a mark: is an out drawn toward the man's usual spot? written less tracked against where the ball was from the man's usual spot
q['u']=q.groupby(['pos'])['tp'].transform('mean'); 
for c,n in (('wp','written'),('m','mapped')):
    print('  how much of a ball\'s distance from the infielder\'s usual spot the %s place keeps, by tracked (slope of its direction on tracked, outs; the square\'s blur put right):'%n,' '.join('%s %.2f'%(N[p],np.cov(z[c],z.tp)[0,1]/(z.tp.var()-(np.degrees(4.33/np.hypot(z.tx,z.ty))**2).mean())) for p in (5,6,4,3) for z in [q[~q.thru&(q.pos==p)]]))
