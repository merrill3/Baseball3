# 7b2f46 (715): part 1, MLB only: doubled off of 100 runners by base and force, launch, year, who caught it.   python3 -I -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib46 import *
proof46(); r=runners(low(mlb44())); LB=(('under 25',-99,25),)+LA[:2]; c=lambda d:'%.1f (%s) %.1f of %d'%(*(lambda s:(s[0],f0(s[2]),s[1]))(sh(d)),len(d)) if len(d) else '-'
for b,w in ((2,'first taken | first empty'),(3,'bases full | not')):
    x=r[r.b==b]; print('BASE %d: %s'%(b,w))
    for n,lo,hi in LB:
        z=x[(x.la>=lo)&(x.la<hi)]; g=gap(z[z.f],z[~z.f]); print('  %-9s %s | %s | gap %+.1f (%.1f), %.1f errors'%(n,c(z[z.f]),c(z[~z.f]),*g,g[0]/g[1]))
    for n,ps in G+tuple((nm46[p],(p,)) for p in (3,4,5,6)):
        z=x[x.who.isin(ps)]; g=gap(z[z.f],z[~z.f]); print('  by %-8s %s | %s | gap %+.1f (%.1f)'%(n,c(z[z.f]),c(z[~z.f]),*g))
    num=den=v=0
    for n,lo,hi in LA[:2]:
        for m,ps in G:
            z=x[(x.la>=lo)&(x.la<hi)&x.who.isin(ps)]; 
            if z.f.sum()<2 or (~z.f).sum()<2: continue
            p,q=100*z.db[z.f].mean(),100*z.db[~z.f].mean(); k=len(z); num+=k*(p-q); den+=k; a=100*z.db.mean(); v+=k*k*a*(100-a)*(1/z.f.sum()+1/(~z.f).sum())
    print('  held level by launch and who: gap %+.1f (%.1f, binomial)'%(num/den,v**.5/den))
    if b==2:
        for o in (0,1): z=x[x.outs==o]; print('  outs %d: %s | %s'%(o,c(z[z.f]),c(z[~z.f])))
        print('  mix of who caught it, of 100: taken %s; empty %s'%tuple(', '.join('%s %.0f'%(m,100*z.who.isin(ps).mean()) for m,ps in G) for z in (x[x.f],x[~x.f])))
        print('  middle seconds in the air: %.2f, %.2f'%(x.tc[x.f].median(),x.tc[~x.f].median()))
x=r[r.b==1]; print('BASE 1 (always forced): %s; second taken %s; empty %s'%(c(x),*(c(x[x.i.isin(r.i[r.b==2])==t]) for t in (True,False))))
