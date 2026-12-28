# 7b2g4 part 2c: where our bat differs from MLB's, both as a camera sees them (ours with 3.8 and 3.6 drawn on): direction and climb by launch, touched balls fair and foul.   python3 -W ignore bat4.py
from lawd import *
m=real((2024,2025,2026)); m=m[(m.c>0)&m.ev.notna()&m.la.notna()&m.ad.notna()&m.aa.notna()&(m.bat>=50)].copy()
x=played('g8a',[104,105,106,107]); x=x[(x.c>0)&x.bat.notna()&~x.parkname.str.contains('Mile|Denver|Colorado')].reset_index(drop=True); r=np.random.default_rng(4); x['ad']=x.adt+r.normal(0,3.8,len(x)); x['aa']=x.aat+r.normal(0,3.6,len(x))
BL=[-91,-20,0,9.5,25,40,91]
for fair in (0,1):
    print('\n###','fair only' if fair else 'fair and foul, every touched ball','; ours less MLB, ev 85 up; direction 10 50 90, climb 50, share of 100')
    for R in (True,False):
        for yr in ((2024,2025),(2026,)):
            a=m[(m.R==R)&m.yr.isin(yr)&(m.ev>=85)]; b=x[(x.R==R)&(x.ev>=85)]
            if fair: a,b=a[a.c==2],b[b.c==2]
            o=[]
            for lo,hi in zip(BL[:-1],BL[1:]): p,q=a[(a.la>=lo)&(a.la<hi)],b[(b.la>=lo)&(b.la<hi)]; o.append('%4.0f..%-4.0f %s | %+.1f | %.1f v %.1f'%(lo,hi,T(q.ad.quantile([.1,.5,.9]).values-p.ad.quantile([.1,.5,.9]).values,'%+.1f'),q.aa.median()-p.aa.median(),100*len(q)/len(b),100*len(p)/len(a)))
            print(' %s %s all %s'%('right' if R else 'left',yr,T(b.ad.quantile([.1,.5,.9]).values-a.ad.quantile([.1,.5,.9]).values,'%+.1f'))); print('    '+'\n    '.join(o))
print('\nlow hard fair balls, direction less MLB (middle | 10 | 90), 2024-25')
a=m[(m.yr<2026)&(m.la<=9)&(m.ev>=85)&(m.c==2)]; b=x[(x.la<9.5)&(x.ev>=85)&(x.c==2)]
G=lambda d:{'kind':d.t.map({0:'fast',1:'sink',2:'cut',3:'break',4:'break',5:'break',6:'slow',7:'slow'}),'side':pd.cut(d.ins,[-9,-.5,-.1,.35,9],labels=['away','off mid away','mid','in']),'height':pd.cut(d.z,[-9,1.9,2.5,9],labels=['down','mid','up']),'timing (climb)':pd.cut(d.aa,[-90,0,8,16,90],labels=['<0','0-8','8-16','16+']),'turn (la-aa)':pd.cut(d.la-d.aa,[-90,-25,-12,-4,60],labels=['far topped','topped','a bit','square+'])}
ga,gb=G(a),G(b)
for k in ga:
    for v in pd.unique(gb[k].dropna()):
        print('  %-15s %-13s'%(k,v),' | '.join('%s %s, share %.0f v %.0f'%('R' if R else 'L',T(b[(gb[k]==v)&(b.R==R)].ad.quantile([.5,.1,.9]).values-a[(ga[k]==v)&(a.R==R)].ad.quantile([.5,.1,.9]).values,'%+.1f'),100*(gb[k]==v)[b.R==R].mean(),100*(ga[k]==v)[a.R==R].mean()) for R in (True,False)))
