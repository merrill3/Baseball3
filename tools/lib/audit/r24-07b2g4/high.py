# 7b2g4 part 2d: direction by height, every swing, touched, low and hard: is the height told alike, and is the tie a rule's or only the low balls'?   python3 -W ignore high.py
from lawd import *
m=real((2024,2025,2026)); x=played('g8a',[104,105,106,107]); x=x[~x.parkname.str.contains('Mile|Denver|Colorado')].reset_index(drop=True); r=np.random.default_rng(4); x['ad']=x.adt+r.normal(0,3.8,len(x)); x['aa']=x.aat+r.normal(0,3.6,len(x)); m=m[m.ad.notna()&m.aa.notna()&(m.bat>=50)]; x=x[x.bat.notna()]
Z=[-9,1.5,1.9,2.2,2.5,2.8,3.2,9]
for l,f in (('every swing',lambda d:d.z>-9),('touched',lambda d:d.c>0),('fair',lambda d:d.c==2),('fair, 85 up',lambda d:(d.c==2)&(d.ev>=85)),('fair, 85 up, low',lambda d:(d.c==2)&(d.ev>=85)&(d.la<9.5))):
    a,b=m[f(m)],x[f(x)]; print('\n',l,'height 5 10 25 50 75 90 95: MLB',T(a.z.quantile(Q7),'%.2f'),'| ours',T(b.z.quantile(Q7),'%.2f'))
    for R in (True,False):
        for yr in ((2024,2025),(2026,)):
            p,q=a[(a.R==R)&a.yr.isin(yr)],b[b.R==R]; pg,qg=np.digitize(p.z,Z[1:-1]),np.digitize(q.z,Z[1:-1]); n=len(Z)-1
            print('  %s %s share MLB %s ours %s | direction MLB %s ours %s | climb MLB %s ours %s'%('R' if R else 'L',yr[0]%100,T([100*(pg==k).mean() for k in range(n)],'%.0f'),T([100*(qg==k).mean() for k in range(n)],'%.0f'),T([p.ad[pg==k].median() for k in range(n)],'%+.1f'),T([q.ad[qg==k].median() for k in range(n)],'%+.1f'),T([p.aa[pg==k].median() for k in range(n)],'%+.1f'),T([q.aa[qg==k].median() for k in range(n)],'%+.1f')))
