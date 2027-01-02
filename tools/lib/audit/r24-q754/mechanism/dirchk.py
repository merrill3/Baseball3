import sys,numpy as np,pandas as pd
m=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v752/turn/mlb.pkl')
q=m[m[['bs','ins','mph','z']].notna().all(axis=1)&(m.bs>=50)]
g=q.groupby('unit').bs; q=q.assign(d=q.bs-q.unit.map(g.mean()),nu=q.unit.map(g.size())); q=q[(q.nu>=50)&(q.d.abs()<=10)]
h=q[(q.kind==0)&(q.ins.abs()<=.558)&q.z.between(1.83,3.17)&(q.st<2)&(q.d.abs()<=6)]
t=h[(h.res>0)&h.dep.notna()&h.ad.notna()&h.aa.notna()].copy(); print('MLB heart fastballs touched with depth, bat direction and climb read:',len(t),'of touched',int((h.res>0).sum()))
def fe(t,y,c):
    c=pd.factorize(c)[0]; n=np.bincount(c); dm=t.d.values-(np.bincount(c,t.d.values)/n)[c]; ym=y-(np.bincount(c,y)/n)[c]; return (dm*ym).sum()/(dm*dm).sum()
y=100.*(t.res==2).values; sp=np.digitize(t.mph,[93,96]); dp=np.floor(t.dep/3); adb=np.floor(t.ad/5); aab=np.floor(t.aa/4)
print('fair of 100 touched, slope per mph of bat speed over own mean: raw %+.2f | same speed class and depth (3 in) %+.2f | + same bat direction (5 deg) %+.2f | + same climb (4 deg) %+.2f'%(fe(t,y,np.zeros(len(t))),fe(t,y,sp*1e3+dp),fe(t,y,sp*1e6+dp*1e3+adb),fe(t,y,sp*1e9+dp*1e6+adb*1e3+aab)))
# how depth, direction go with bat speed
for nm,c in (('depth, inches',t.dep),('bat direction, degrees',t.ad),('climb, degrees',t.aa)): print('   %s a mph of bat speed: %+.2f'%(nm,np.polyfit(t.d,c,1)[0]))
