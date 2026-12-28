# 7b2f6 (question 11): balls stopped of 100 by the third baseman, split by speed, hand and start; MLB / ours (plays).   python3 -W ignore q11b.py ARM-3 [YEARS=2026]
from lib66 import *
m,g=mlbplays(),ourplays(ARM[0]); print(YR,'balls stopped of 100, third baseman, ball level with him at .8 to 1.6 s: MLB / ours (MLB plays)')
FT=((0,5),(5,10),(10,15),(15,20),(20,27))
def line(t,k):
    r=[]
    for s in (1,-1):
        for a,b in FT:
            q=[]
            for d in (m,g): x=d[(d.pos==5)&(d.tline>=.8)&(d.tline<1.6)&k(d)&(s*d.feet>=a)&(s*d.feet<b)]; q+=[100*wm(1.-x.thru,x.w),len(x)]
            r.append('%3.0f/%3.0f (%4d)'%(q[0],q[2],q[1]) if q[1]>=30 and q[3]>=30 else '      .      ')
    print('  %-34s hole side 0-5 5-10 10-15 15-20 20-27 ft: %s | line side: %s'%(t,' '.join(r[:5]),' '.join(r[5:])))
for n,e in (('85 to 98 mph',(85,98)),('98 up',(98,130))): line(n,lambda d:(d.ev>=e[0])&(d.ev<e[1]))
for R in (True,False):
    line('85 up, against '+'LR'[R],lambda d:(d.ev>=85)&(d.R==R))
    for a,b in (((-45,-38),(-38,-34),(-34,-28)) if R else ((-34,-28),(-28,-22),(-22,-14))): line('  started %d to %d degrees'%(a,b),lambda d:(d.ev>=85)&(d.R==R)&(d.ds>=a)&(d.ds<b))
for a,b in ((100,114),(114,124),(124,140)): line('85 up, started %d to %d ft deep'%(a,b),lambda d:(d.ev>=85)&(d.deep>=a)&(d.deep<b))
