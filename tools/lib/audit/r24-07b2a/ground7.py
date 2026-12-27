# 7b2a: do balls hit alike (same bat direction, same turn) go elsewhere when they are on the ground? Median direction of fair balls.   python3 -I ground7.py  (from this folder: python3 ground7.py)
from lib7 import *
m=mlb(); m=m[m.la.notna()&m.fair&m.ad.notna()&m.aa.notna()]
A=np.arange(-26,15,4.); print('bat direction from      '+' '.join('%6d'%a for a in A))
for a,b in ((-25,-10),(-8,2),(0,8)):
    for n,i in (('launch < 0',m.la<0),('launch 0..8',m.la.between(0,8)),('launch 8..16',m.la.between(8.01,16)),('launch 16..30',m.la.between(16.01,30)),('<8, past 200 ft',(m.la<8)&(m.far>200)),('<8, short of 160 ft',(m.la<8)&(m.far<160)),('<8, 95 mph up',(m.la<8)&(m.ev>=95)),('<8, under 85 mph',(m.la<8)&(m.ev<85))):
        q=m[i&m.u.between(a,b)]; r=[q[q.ad.between(x,x+4)] for x in A]; print('turn %3d..%-3d %-20s'%(a,b,n)+' '.join('%6.1f'%x.p.median() if len(x)>80 else '     .' for x in r)); 
        if n in('launch < 0','launch 8..16'): print('%34s'%'... half its balls within '+' '.join('%6.1f'%((x.p.quantile(.75)-x.p.quantile(.25))/2) if len(x)>80 else '     .' for x in r))
