# 7b2g4 part 3c: low, off center and fair by where the bat points (camera error on ours), and the shape.   python3 -W ignore low.py ARM[:seeds] ..
from lawd import *
D=[-90,-20,-12,-4,4,12,20,90]; k=range(7); m=real((2024,2025,2026)); m=m[m.ad.notna()&(m.bat>=50)]; M=mlb(); ev_=((m.yr<2026)&(m.game_pk%2==0)); od=((m.yr<2026)&(m.game_pk%2==1))
def row(d): g=np.digitize(d.ad,D[1:-1]); t=(d.c>0).values&d.la.notna().values; f=(d.c==2).values; la=d.la.values; return np.r_[[100*(la[(g==i)&t]<9.5).mean() for i in k],100*(la[t]<9.5).mean(),[100*(la[(g==i)&t]>=40).mean() for i in k],100*(la[t]>=40).mean(),[100*f[(g==i)&t].mean() for i in k],100*f[t].mean()]
def show(l,v): print('  %-10s low %s all %.1f | over 40 %s all %.1f | fair %s all %.1f'%(l,T(v[:7],'%.0f'),v[7],T(v[8:15],'%.0f'),v[15],T(v[16:23],'%.0f'),v[23]))
def oursT(a,s=None): x=played(a,s or [104,105,106,107]); x=x[x.bat.notna()&~x.parkname.str.contains('Mile|Denver|Colorado')].reset_index(drop=True); x['ad']=x.adt+np.random.default_rng(4).normal(0,3.8,len(x)); return x
if __name__=='__main__':
    X={}
    for a in AR4[1:]: n,_,s=a.partition(':'); X[a]=oursT(n,[int(q) for q in s.split(',')] if s else None)
    for R in (True,False):
        print('right' if R else 'left','by direction under -20, -20, -12, -4, 4, 12, 20 up'); [show(l,row(m[i&(m.R==R)])) for l,i in (('MLB even',ev_),('MLB odd',od),('MLB 2026',m.yr==2026))]
        for a,x in X.items(): show(a,row(x[x.R==R]))
    for a,x in X.items():
        f=x[(x.c==2)]; o=[]
        for R in (True,False):
            q=f[(f.R==R)&(f.la<9.5)&(f.ev>=85)]; z=sel(M[M.yr<2026],'low','85 up',R); o.append('%s hard low %s, 10 50 90 %s, bat 10 50 90 %s'%('right' if R else 'left',T([off(q.land,sel(M[M.yr==y],'low','85 up',R).land) for y in (2024,2025,2026)],'%.0f'),T(q.land.quantile([.1,.5,.9]).values-z.land.quantile([.1,.5,.9]).values,'%+.1f'),T(q.ad.quantile([.1,.5,.9]).values-m[(m.c==2)&(m.R==R)&(m.la<=9)&(m.ev>=85)&(m.yr<2026)].ad.quantile([.1,.5,.9]).values,'%+.1f')))
        print('%-10s'%a,' | '.join(o),'| low of fair %.1f'%(100*(f.la<9.5).mean()))
