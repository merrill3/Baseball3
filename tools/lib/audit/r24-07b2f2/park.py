# 7b2f2: by park, low balls picked up by the lines, bases empty: doubles up of 100 at 225 to 300 ft, and how much more the parks differ than chance (chi-square a park; 1 = chance), 2024-25 beside 2026.   python3 -I -W ignore park.py
import pandas as pd,numpy as np
L=pd.read_pickle('/root/w/low.pkl'); H=pd.read_pickle('/root/w/high.pkl')
for t,a,b in (('left -47 to -42',-47,-42),('left -42 to -38',-42,-38),('left -38 to -32',-38,-32),('right 32 to 38',32,38),('right 38 to 42',38,42),('right 42 to 47',42,47)):
    o=[]
    for d in (L[L.la<14],H):
        m=d[(d.h.between(1,3))&(d.pos>=7)&(d.p>=a)&(d.p<b)&(d.b==0)]
        for q,nm in ((m[(m.far>=225)&(m.far<300)].assign(x=lambda z:z.h>1),'dbl'),(m.assign(x=m.far<230),'near')):
            g=q.groupby('home_team').x.agg(['mean','size']); p=q.x.mean(); chi=((g['mean']-p)**2*g['size']/(p*(1-p))).sum()/(len(g)-1); h=[q[k].groupby('home_team').x.mean() for k in (q.y<2026,q.y==2026)]; o.append('%s %.0f, chi %.1f, half to half r %.2f'%(nm,100*p,chi,h[0].corr(h[1])))
    print('%-16s low: %s | above 14: %s'%(t,'; '.join(o[:2]),'; '.join(o[2:])))
