# 7b2g6: how far the game's own flight carries a ball sideways between the bat and where it lands (lands less p), by launch and the side it left on
from g6 import *; x=ours6('g8'); x=x[(x.r==3)]; c=(x.land-x.p).values; print('all: 1 10 50 90 99',T(np.quantile(c,[.01,.1,.5,.9,.99]),'%.1f'))
for l0,l1 in ((-90,10),(10,25),(25,40),(40,60),(60,90)):
    k=x.la0.between(l0,l1).values; print('  launch %d to %d'%(l0,l1),'by direction off the bat -45 -30 -15 0 15 30 45:',T([np.median(c[k&(np.digitize(x.p,[-30,-15,0,15,30])==i)]) for i in range(6)],'%+.1f'))
