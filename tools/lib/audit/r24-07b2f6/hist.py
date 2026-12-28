# 7b2f6f (583): the 2 to 3 ft counted: how many low balls, 85 up, of 1,000 of them, lie so many feet aside of the man they're charged to: Savant's plays against MLB's own balls thrown at our men (v0), and our seasons on g4; stopped and got by apart.   python3 -W ignore hist.py ARM-3 [YEARS=2026]
from sec import *
E_=[0,2.5,5,7.5,10,15,20,25,30,40]
q=real(YR); n85=(q.ev>=85).sum()/(1-.0382); m=mlbj(); a=mlb(1); a=a[(a.ev>=85)&a.pos.isin([4,5,6])]; liner=.967   # Denver and liners put level: 579
h=lambda v,w,n:np.histogram(np.abs(v),E_,weights=w)[0]*1000/n
def show(t,d,n,w): 
    for p in (5,6,4): x=d[d.pos==p]; W=w(x); s=h(x.own,W*x.st,n); g=h(x.own,W*(1-x.st),n); print('  %-22s %s stopped %s = %5.0f | got by %s = %5.0f | aside 25 50 75 90 %s'%(t,PN[p],f5(s,'%5.1f'),s.sum(),f5(g,'%5.1f'),g.sum(),f5(wq(x.own.abs(),W,[.25,.5,.75,.9]),'%.0f')))
print(YR,'feet aside from',E_)
W=len(a)*liner/m.w.sum(); show('MLB, Savant',m,n85,lambda x:x.w*W)
for t,nr in (('v0 by direction',False),('v0 nearest',True)): o=toss(ARM[0],YR); d=ourj(oursown(ARM[0],near=nr)); show(t,d,(o.ev>=85).sum(),lambda x:x.w)
s=season43('g4',(545,546,547)); s=s[s.b>=0]
for t,nr in (('seasons by direction',False),('seasons nearest',True)):
    d=ourj(oursown('',near=nr,o=s)); show(t,d,(s.ev>=85).sum(),lambda x:x.w)
