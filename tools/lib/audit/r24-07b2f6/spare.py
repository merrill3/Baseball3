# 7b2f6 (567), B: the seconds an infielder has to spare where he meets a ball (g4's clock at the place less what our legs need to get there: first step, 20 ft/s per second, 27.5 ft/s, 4.4 ft of glove), 10 25 50 75 90, MLB and ours read the same way, by exit speed and launch; then by feet to the side; then by the batter's speed.   python3 -W ignore spare.py ARM [YEARS=2026]
from lib66 import *
m=mlbplays(); F_={'MLB':m,**{n:ourplays(n) for n in ARM}}; F_={k:d[~d.thru] for k,d in F_.items()}; EV_=((50,60),(60,70),(70,80),(80,90),(90,130)); LA_=((-91,-30),(-30,-15),(-15,-5),(-5,10)); print(YR,{k:len(d) for k,d in F_.items()})
q=lambda d,c,k='%4.0f':f5(wq(d[c],d.w,P5),k)
def row(t,sel):
    print(t)
    for n,d in F_.items(): x=d[sel(d)]; print('   %-5s n %5d | met at %s | came in %s | ran %s | sec to spare %s | hits %4.1f'%(n,len(x),q(x,'pd'),q(x,'in'),q(x,'ran'),q(x,'spare','%5.2f'),100*wm(x.hit>0,x.w)))
print('1. by exit speed and launch, third, short, second')
for a,b in EV_:
    for c,e in LA_: row('%d to %d mph, %d to %d'%(a,b,c,e),lambda d:(d.pos>=4)&(d.ev>=a)&(d.ev<b)&(d.la>=c)&(d.la<e))
print('2. each fielder, under 80 mph, launch -30 to 10')
for p in (5,6,4,3): row(PN[p],lambda d:(d.pos==p)&(d.ev<80)&(d.la>=-30))
print('3. by feet to the side, 90 mph up, third short second')
for a,b in ((0,5),(5,10),(10,15),(15,20),(20,25),(25,35)): row('%d to %d ft'%(a,b),lambda d:(d.pos>=4)&(d.ev>=90)&(d.feet.abs()>=a)&(d.feet.abs()<b))
print('3b. the same, 60 to 80 mph')
for a,b in ((0,5),(5,10),(10,15),(15,20),(20,25),(25,35)): row('%d to %d ft'%(a,b),lambda d:(d.pos>=4)&(d.ev>=60)&(d.ev<80)&(d.feet.abs()>=a)&(d.feet.abs()<b))
