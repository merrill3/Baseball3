# 7b2f6 (567), B: who has the soft low balls: of 100, pitcher, catcher, first, second, third, short, an outfielder.   python3 -W ignore taken.py ARM ..
from lib66 import *
m=real(); 
for a in [None]+ARM:
    d=m if a is None else toss(a)
    for lo,hi,l0,l1 in ((0,50,-91,10),(50,65,-91,-30),(50,65,-30,10),(65,80,-91,-30),(65,80,-30,10),(80,130,-91,10)):
        z=d[(d.ev>=lo)&(d.ev<hi)&(d.la>=l0)&(d.la<l1)]; print('%-5s %3d-%3d mph %3d to %3d  n %6d |'%(a or 'MLB',lo,hi,l0,l1,len(z)),' '.join('%s %4.1f'%(n,100*k.mean()) for n,k in (('P',z.pos==1),('C',z.pos==2),('1B',z.pos==3),('2B',z.pos==4),('3B',z.pos==5),('SS',z.pos==6),('OF',z.pos>=7))))
