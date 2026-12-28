# 7b2f6c (574), 4: balls that got through at 90 mph up: how far from his spot was the fielder charged? Savant's own, ours charged by direction (the gate's way since 543), and ours charged to whoever came nearest (539's way). Of 100 of a fielder's balls through, by feet from the spot; and how many of 1,000 balls each is charged.   python3 -W ignore charged.py ARM [YEARS=2026]
from lib66 import *
A=sav(YR); A=A[(A.hit==1)&(A.pd>110)&(A.ev>=90)]; o=toss(ARM[0],YR); D={'MLB':A}
for t,k in (('by direction',False),('nearest',True)): a=asked(o,own=k); D[t]=a[a.thru&(a.ev>=90)]
B=np.r_[-99,np.arange(-32.5,33,5.),99]; print(YR,'feet from the spot: under -30, then',s4(np.arange(-30,31,5.)),'over')
for p in (5,6,4,3):
    for R in (True,False):
        for t,d in D.items(): x=d[(d.pos==p)&(d.R==R)]; print('  %s against %s %-13s n %6d (%4.1f of 100 charged) | %s | 10 50 90 of feet %s'%(PN[p],'LR'[R],t,len(x),100*len(x)/len(d),s4(100*np.histogram(x.feet,B)[0]/len(x),'%4.0f'),f5(x.feet.quantile([.1,.5,.9]))))
