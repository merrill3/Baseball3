# 7b2f6 (567), B: how he comes in: balls within 8 ft of his line (third, short, second), by the seconds the ball takes to HIS line (g4's clock): feet he came in, seconds when he had it, seconds to spare; chops (under -30) and the rest apart; and the speed his run in would need.   python3 -W ignore come.py ARM [YEARS=2026]
from lib66 import *
F_={'MLB':mlbplays(),**{n:ourplays(n) for n in ARM}}; TB=[.8,1.,1.2,1.4,1.6,1.8,2.,2.25,2.5,2.8,3.2,3.7,4.5]; print(YR)
for t,c,e in (('launch -30 to 10',-30,10),('chops, under -30',-91,-30)):
    print(t)
    for a,b in zip(TB,TB[1:]):
        for n,d in F_.items():
            d=d[~d.thru&(d.pos>=4)&(d.feet.abs()<8)&(d.la>=c)&(d.la<e)&(d.tline>=a)&(d.tline<b)]
            if len(d)<60: continue
            q=lambda c,k='%4.0f':f5(wq(d[c],d.w,P5),k); print('  %.2f to %.2f s %-4s n %5d | in %s | had at s %s | spare %s | mean feet in over seconds after his first step %5.1f | hits %4.1f'%(a,b,n,len(d),q('in'),q('t','%5.2f'),q('spare','%5.2f'),wm(d['in'],d.w)/wm(d.t-d.pos.map(RC),d.w),100*wm(d.hit>0,d.w)))
