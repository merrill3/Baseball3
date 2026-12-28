# 7b2f6 (567), B: how often a ball he has becomes an out, by the seconds the batter has left when he has it: the batter's time to first (Savant's home to first by speed: 4.49 s right-handed at 27.5 ft/s, .128 less a ft/s, .12 less left-handed) less the ball's clock at the place and the throw's flight there (our throwTime). What is left is his hands and feet. MLB and ours alike; nobody on or two out not asked. By launch, by speed, by feet to the side.   python3 -W ignore margin.py ARM [YEARS=2026]
from lib66 import *
AR={3:74.7,4:78,5:84,6:83.5}
def add(d):
    d=d[~d.thru&(d.pos>=4)&d.v.notna()].copy(); a=np.radians(d.dp); X=d.pd*np.sin(a)-63.64; Y_=d.pd*np.cos(a)-63.64; f=np.hypot(X,Y_); u=((f-100)/200).clip(0,1); d['far']=f; d['left']=4.49-.128*(d.v-27.5)-.12*(~d.R)-d.t-(.05+f/(d.pos.map(AR)*1.46667*(.9-.22*u))); d['h']=100.*(d.hit>0); return d
if __name__=='__main__':
    F_={'MLB':add(mlbplays()),**{n:add(ourplays(n)) for n in ARM}}; LB=np.array([-9,.0,.3,.5,.7,.9,1.1,1.3,1.6,2.,9]); print(YR,'seconds left for his hands, from:','  '.join('%.1f'%v for v in LB[:-1]))
    def row(t,s):
        print(t)
        for n,d in F_.items(): x=d[s(d)]; k=np.digitize(x.left,LB)-1; print('   %-4s hits of 100 %s | share %s | left 10 to 90 %s | hits %.1f, n %d'%(n,f5([wm(x.h[k==i],x.w[k==i]) if (k==i).sum()>=40 else np.nan for i in range(10)]),f5([100*x.w[k==i].sum()/x.w.sum() for i in range(10)]),f5(wq(x.left,x.w,P5),'%5.2f'),wm(x.h,x.w),len(x)))
    row('all',lambda d:d.ev>0); row('all, nobody on',lambda d:d.b==0)
    for c,e in ((-91,-45),(-45,-30),(-30,-15),(-15,-5),(-5,10)): row('nobody on, launch %d to %d'%(c,e),lambda d:(d.b==0)&(d.la>=c)&(d.la<e))
    for a,b in ((50,70),(70,80),(80,90),(90,130)): row('nobody on, %d to %d mph, -30 to 10'%(a,b),lambda d:(d.b==0)&(d.la>=-30)&(d.ev>=a)&(d.ev<b))
    for a,b in ((0,10),(10,20),(20,35)): row('nobody on, 90 mph up, %d to %d ft aside'%(a,b),lambda d:(d.b==0)&(d.ev>=90)&(d.feet.abs()>=a)&(d.feet.abs()<b))
