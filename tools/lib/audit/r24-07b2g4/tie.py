# 7b2g4 part 2e: is how far off center the ball is met tied to where the bat is (climb, direction)? Ours with the camera's error drawn on, so both are read alike.   python3 -W ignore tie.py
from lawd import *
m=real((2024,2025,2026)); m=m[m.ad.notna()&m.aa.notna()&(m.bat>=50)].copy(); x=played('g8a',[104,105,106,107]); x=x[x.bat.notna()&~x.parkname.str.contains('Mile|Denver|Colorado')].reset_index(drop=True); r=np.random.default_rng(4); x['ad']=x.adt+r.normal(0,3.8,len(x)); x['aa']=x.aat+r.normal(0,3.6,len(x))
A=[-90,-8,-2,4,10,16,22,90]; D=[-90,-20,-12,-4,4,12,20,90]
for R in (True,False):
    for c,B in (('aa',A),('ad',D)):
        print('\n','right' if R else 'left','by the bat\'s','climb' if c=='aa' else 'direction',B[1:-1])
        for l,d in (('MLB 24-25',m[(m.R==R)&(m.yr<2026)]),('MLB 2026',m[(m.R==R)&(m.yr==2026)]),('ours',x[x.R==R])):
            g=np.digitize(d[c],B[1:-1]); t=(d.c>0).values; tl=t&d.la.notna().values; u=(d.la-d.aa).values; k=range(len(B)-1)
            print('  %-9s touched of swings %s | fair of touched %s | launch less climb 10: %s 50: %s 90: %s | launch 50 %s | low of touched %s'%(l,T([100*t[g==i].mean() for i in k],'%.0f'),T([100*(d.c==2).values[(g==i)&t].mean() for i in k],'%.0f'),T([np.quantile(u[(g==i)&tl],.1) for i in k],'%+.0f'),T([np.median(u[(g==i)&tl]) for i in k],'%+.0f'),T([np.quantile(u[(g==i)&tl],.9) for i in k],'%+.0f'),T([np.median(d.la.values[(g==i)&tl]) for i in k],'%+.0f'),T([100*(d.la.values[(g==i)&tl]<9.5).mean() for i in k],'%.0f')))
