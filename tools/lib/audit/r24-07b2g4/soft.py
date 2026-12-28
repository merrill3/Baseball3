# 7b2g4: soft low balls: why the rule reads worse on MLB's inputs than on ours.   python3 -W ignore soft.py
from lawd import *; m=swung((2024,2025)); x=ours('g8a'); x['ad']=x.adt; x['aa']=x.aat; A=mlb(); A=A[A.yr<2026]; s=lambda d:d[(rnd(d.la)<=9)&(d.ev<85)]; m,x,A=s(m),s(x),s(A)
for R in (True,False):
    a,b,c=m[m.R==R],x[x.R==R],A[A.R==R]; p=law(ST0,inp(a),draws(len(a))); k=abs(p)<=47; pb=law(ST0,inp(b),draws(len(b)))
    print('right' if R else 'left','n',len(a),len(b),'MLB all in the files',len(c)); print('  MLB tracked',T(H(a.land),'%4.0f'),'\n  MLB all    ',T(H(c.land),'%4.0f'),'\n  rule on MLB',T(H(p[k]),'%4.0f'),'kept %.2f'%k.mean(),'\n  ours played',T(H(b.land),'%4.0f'),'\n  rule on ours',T(H(pb[abs(pb)<=47]),'%4.0f'),'kept %.2f'%(abs(pb)<=47).mean())
    for n in ('ad','aa','la','ev','bat','ins'): print('   %-4s MLB %s | ours %s'%(n,T(a[n].quantile(Q5),'%.1f'),T(b[n].quantile(Q5),'%.1f')))
    f=lambda d,l:np.linalg.lstsq(np.c_[np.ones(len(d)),d.ad,d.la-d.aa,d.ins],l,rcond=None)[0]; print('   land = 1, bat, launch less climb, inside: MLB %s | ours %s'%(T(f(a,a.land),'%.2f'),T(f(b,b.land),'%.2f')))
