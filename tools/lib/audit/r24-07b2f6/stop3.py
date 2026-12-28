# 7b2f6c (574), 4: how many of 100 he stops, toward the hole and toward the line, by feet aside and the seconds till the ball is level with him.  python3 -W ignore stop3.py ARM-3 [YEARS=2026]
from lib66 import *
m,g=mlbplays(),ourplays(ARM[0]); print(YR,'balls stopped of 100, MLB / ours (MLB plays); 85 mph up')
for p,n,s in ((5,'3B toward the hole',1),(5,'3B toward the line',-1),(6,'SS toward the hole',-1),(6,'SS toward the middle',1),(4,'2B toward the middle',-1),(4,'2B toward first',1)):
    print(n)
    for a,b in ((.5,.8),(.8,.95),(.95,1.1),(1.1,1.3),(1.3,1.6)):
        r=[]
        for f0,f1 in ((0,5),(5,10),(10,15),(15,20),(20,27)):
            q=[]
            for d in (m,g): x=d[(d.pos==p)&(d.ev>=85)&(d.tline>=a)&(d.tline<b)&(s*d.feet>=f0)&(s*d.feet<f1)]; q+=[100*wm(1.-x.thru,x.w),len(x)]
            r.append('%3.0f/%3.0f %+3.0f (%4d)'%(q[0],q[2],q[2]-q[0],q[1]) if q[1]>=40 and q[3]>=40 else '      .          ')
        print('   %.2f to %.2f s | %s'%(a,b,' | '.join(r)))
