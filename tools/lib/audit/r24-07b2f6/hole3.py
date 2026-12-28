# 7b2f6c (574), 4: the third baseman 7.5 to 22.5 ft toward the hole at 90 mph up: outs of 100, MLB and ours, by the batter's side, where he started (degrees), how deep, the seconds the ball takes to pass him, and which way he moves (in on it or across).   python3 -W ignore hole3.py ARM-3 [YEARS=2026]
from lib66 import *
A=sav(YR); A['w']=1.; o=asked(toss(ARM[0],YR)); o=o[o.who>=2]; F_={'MLB':A,'ours':o}
for d in F_.values(): d['pass']=tt(np.c_[d.ev,d.la if 'la' in d else np.full(len(d),-6.),d.deep*np.cos(np.radians(d.dp-d.ds))])
print(YR); S0=lambda d:d[(d.pos==5)&(d.ev>=90)&(d.feet>=7.5)&(d.feet<22.5)]; C0=lambda d:d[(d.pos==5)&(d.ev>=90)&(d.feet>=-22.5)&(d.feet<-7.5)]
def row(t,k):
    r=[]
    for S_ in (S0,C0):
        x,y=S_(A),S_(o); x,y=x[k(x)],y[k(y)]; a,b=100*x.out.mean(),100*y.out.mean(); r.append('MLB %3.0f (n %4d) ours %3.0f, %+3.0f (%.0f)'%(a,len(x),b,b-a,100*(.2/max(len(x),1))**.5 if len(x) else 0))
    print('  %-34s toward the hole: %s | toward the line: %s'%(t,*r))
row('all',lambda d:d.ev>0)
for R in (True,False):
    row('against '+'LR'[R],lambda d:d.R==R)
    for a,b in ((-45,-33),(-33,-27),(-27,-21),(-21,-10)): row('  started %d to %d degrees'%(a,b),lambda d:(d.R==R)&(d.ds>=a)&(d.ds<b))
for a,b in ((80,110),(110,120),(120,130),(130,160)): row('started %d to %d ft deep'%(a,b),lambda d:(d.deep>=a)&(d.deep<b))
for a,b in ((90,95),(95,100),(100,105),(105,120)): row('%d to %d mph'%(a,b),lambda d:(d.ev>=a)&(d.ev<b))
