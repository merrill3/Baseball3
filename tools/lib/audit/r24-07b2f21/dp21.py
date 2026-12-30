# 7b2f21 (690), part 2: double plays of 100 chances the four have (681's reader, the four in place of the pitcher).   python3 -I -W ignore dp21.py ARM ..   (from ../r24-07b2f17)
import sys; AR=sys.argv[1:]; sys.path.insert(0,'../r24-07b2f15'); from read15 import *
s=open('../r24-07b2f16/read16.py').read(); exec(s[s.index('def mlball'):s.index('def oursall')])
yr=lambda d:' '.join('%.1f'%cell(q,'dp')[0] for _,q in d.groupby('y'))
B=mlball(); B=B[B.h2f.notna()&(B.la<10)&B.on1&(B.outs<2)&B.man.between(1,6)]
for n,f in (('the four',lambda d:d.man.between(3,6)),('second',lambda d:d.man==4),('short',lambda d:d.man==6),('third',lambda d:d.man==5),('all six',lambda d:d.man>0)):
    b=B[f(B)]; print('%-9s MLB %.1f (%.1f) n %d; %s'%((n,)+cell(b,'dp')+(yr(b),)),end='')
    for a in AR: o=ours(a); o['dp']=(o.code==5)&(o.g==1); d=touch(o); d=d[f(d)&(d.bases.astype(int)%2==1)&(d.outs<2)]; print(' | %s %.1f (%.1f) n %d; %s'%((a,)+cell(d,'dp')+(yr(d),)),end='')
    print()
