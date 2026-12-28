# 7b2f6 (567), B: is meeting it deeper a choice or his legs? The place met and the seconds to spare by the batter's speed (fifths), by who is on base, and the same place as written by the scorer (hc_x, hc_y; a second reading, not Savant's track). Balls under 80 mph, launch -30 to 10, third short second, outs.   python3 -W ignore choice.py [ARM] [YEARS=2026]
from lib66 import *
m=mlbplays(); m['wd']=np.hypot(m.wx,m.wy); F_={'MLB':m,**{n:ourplays(n) for n in ARM}}; print(YR); cut=np.nanquantile(m.v,[.2,.4,.6,.8])
def se(x,w): return 1.25*np.std(x)/max(1,len(x))**.5
for t,lo,hi in (('60 to 80 mph',60,80),('90 mph up, within 10 ft of him',90,130)):
    for n,d in F_.items():
        d=d[(d.pos>=4)&(d.ev>=lo)&(d.ev<hi)&(d.la>=-30)&~d.thru&d.v.notna()]; d=d[(d.feet.abs()<10)] if lo==90 else d; g=np.digitize(d.v,cut)
        # even out the balls: each ball's met place less the mean of its cell (fielder, 5 mph, 5 degrees, 5 ft aside, side), so fifths face the same balls
        c=[d.pos,d.ev//5,d.la//5,(d.feet//5).clip(-8,8),d.R]
        for col,k in (('pd','%5.1f'),('spare','%5.2f')): d['z']=d[col]-d.groupby(c)[col].transform('mean'); print('%s, %s: %s against its own cell, batter slowest fifth to fastest: %s (+- %s)'%(t,n,col,' '.join(k%d.z[g==i].mean() for i in range(5)),k%(d.z.std()/(len(d)/5)**.5)))
        d['z']=d.pd-d.groupby(c).pd.transform('mean'); print('    nobody on; a man on first, under... : '+' '.join('%s %.1f'%(q,d.z[s].mean()) for q,s in (('empty',d.b==0),('first',d.b%2==1),('other',(d.b%2==0)&(d.b>0)))))
o=m[~m.thru&(m.hit==0)&(m.pos>=4)]
print('the place of outs, tracked and written, middle ft (third, short, second)')
for a,b in ((50,60),(60,70),(70,80),(80,90),(90,130)):
    for c,e in ((-91,-30),(-30,-15),(-15,-5),(-5,10)): x=o[(o.ev>=a)&(o.ev<b)&(o.la>=c)&(o.la<e)]; print('  %d %d to %d: tracked %4.0f written %4.0f, spread of the difference %4.0f, n %d'%(a,c,e,x.pd.median(),x.wd.median(),(x.wd-x.pd).std(),len(x)))
