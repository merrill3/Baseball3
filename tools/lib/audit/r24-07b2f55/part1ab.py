# 7b2f55: proof, then parts 1a and 1b.   python3 -I -W ignore part1ab.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib55 import *
if 'noproof' not in sys.argv:
    import importlib.util as U; sys.path.insert(0,os.path.join(H,'../r24-07b2f33')); import lib33; lib33.proof(['t16f','k75'])
p=Out('part1ab.txt'); m=mlb55(); O={a:ours55(a) for a in ('t16f','k75')}
p('low balls a game read here: MLB %d rows in all; ours %s (high parks out)'%(len(m),{a:len(o) for a,o in O.items()}))
p('1a. batter to first, 10 25 50 75 90. MLB: page seconds, weighted by his low balls (rows with no page number: %.1f of 100)'%(100*m.tb.isna().mean()))
def line(nm,f):
    k=f(m)&m.tb.notna(); a=m[k]; s='%-14s MLB %s (+-%.3f, n %d)'%(nm,pc(a.tb),err(a.tb.values,np.ones(len(a)),a.y.values),len(a))
    for n,o in O.items(): b=o[f(o)]; s+=' | %s page-like %s ; as played %s'%(n,pc(b.tbp),pc(b.tbp+b.late))
    p(s)
line('all',lambda d:d.v>0); line('left',lambda d:(d.v>0)&(d.L==1)); line('right',lambda d:(d.v>0)&(d.L==0))
for n,a,b in SB:
    line(n,lambda d:(d.v>=a)&(d.v<b)); 
    for l in (1,0): line(n+' '+'RL'[l],lambda d:(d.v>=a)&(d.v<b)&(d.L==l))
for n,a,b in EB: line('ev '+n,lambda d:(d.v>0)&(d.ev>=a)&(d.ev<b))
p('sprint, 10..90: MLB',pc(m.v),'| ours',pc(O['k75'].v)); f=O['k75']; f=f[f.chose==1]; p('check: tb recorded less rebuilt (page-like + late), largest gap %.4f'%np.abs(f.tb-f.tbp-f.late).max())
p('1b. arm, mph. MLB: the page (top 5%% of throws; first top 1%%), a man a year, weighted by throws; ours: his one speed on every throw, throws to first or any')
A=arms(); o=O['k75']
for q in (3,4,5,6):
    a=A[A.pos==q]; b=o[(o.man==q)&(o.chose==1)]; n=75 if q>3 else 100; c=a[a.n>=n]; e=np.std([np.average(c.mph[c.y==y],weights=c.n[c.y==y]) for y in (2024,2025,2026)],ddof=1)/3**.5
    p('%-6s MLB %s mean %.1f (+-%.2f; men-years %d; spread between men %.1f) | ours %s mean %.1f spread %.1f'%(NM[q],pc(c.mph,c.n,'%.1f'),np.average(c.mph,weights=c.n),e,len(c),c.mph.std(),pc(b.arm,None,'%.1f'),b.arm.mean(),b.groupby(b.arm.round(3)).arm.first().std()))
    p('       seconds in the air at 45 90 120 135 ft: page mph %s | ours %s | page less 5 mph %s'%tuple(' '.join('%.2f'%fly(x,v) for x in (45,90,120,135)) for v in (np.average(c.mph,weights=c.n),b.arm.mean(),np.average(c.mph,weights=c.n)-5)))
    for nm,o2 in O.items(): z=o2[(o2.man==q)&(o2.chose==1)&(o2.cb==1)&(o2.carries==0)]; p('       %s played throws to first: %d; ft %s; s %s; by length 30-60 75-105 110-130 125-145: %s'%(nm,len(z),pc(z.dth,None,'%.0f'),pc(z.flt),' '.join('%.2f'%z.flt[(z.dth>=a)&(z.dth<b)].mean() for a,b in ((30,60),(75,105),(110,130),(125,145)))))
