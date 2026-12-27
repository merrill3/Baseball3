# 7b2a: our bats' direction beside MLB's, all balls touched (the rule's own middle, before any draw), and how it goes with the rest.   python3 bats7.py F32 ..
from lib7 import *
m=mlb(); m=m[m.la.notna()&m.ad.between(-50,50)&m.aa.between(-30,50)&m.ins.notna()&m.z.notna()]; o=ours(*sys.argv[1:]); o=o[o.ad.between(-60,60)]; P=[1,5,10,25,50,75,90,95,99]; q=lambda v:' '.join('%6.1f'%x for x in np.nanpercentile(v,P))
for n,i in (('all',lambda d:d.la>-99),('turn -60..-20',lambda d:d.u.between(-60,-20)),('turn -20..0',lambda d:d.u.between(-20,0)),('turn 0..15',lambda d:d.u.between(0,15)),('turn 15..35',lambda d:d.u.between(15,35)),('launch <10',lambda d:d.la<10),('10..25',lambda d:d.la.between(10,25)),('25..50',lambda d:d.la.between(25,50))): print('%-14s MLB '%n,q(m.ad[i(m)]),'sd %.1f'%m.ad[i(m)].std(),'\n%14s ours'%'',q(o.ad[i(o)]),'sd %.1f'%o.ad[i(o)].std())
C=['ad','aa','u','ins','z','ev']; print('ties of the bat\'s direction: MLB',m[C].corr().ad.round(2).to_dict(),'\n                       ours',o[C].corr().ad.round(2).to_dict())
f=lambda d:np.linalg.lstsq(np.c_[np.ones(len(d)),d.aa-9,d.ins,d.z-2.4],d.ad,rcond=None)[0].round(2); print('direction = const, a degree of climb, a foot inside, a foot up: MLB',f(m),'ours',f(o))
for n,i in (('fastballs',[0,1,2]),('slow',[3,4,5,6,7])):
    T='FF SI FC SL ST CU CH FS'.split(); a=m[m.pitch_type.replace({'KC':'CU'}).isin([T[k] for k in i])]; b=o[o.t.isin(i)]; print(n,'MLB',q(a.ad),'\n    ours',q(b.ad))
