# 7b2f (543): what the pitcher gets: of 1,000 low balls who had them, of 100 balls by the feet the line passes from the middle of the mound (at 55 ft) and exit speed; what became of the rest. MLB as written for him, tracked for the infielders; ours read the same way.   python3 -W ignore pitcher.py ARM ..
from lib43 import *
m=real(); FT=[0,1,2,3,4,6,8,11,15]; E=[0,50,60,70,80,90,98,130]
def tab(d):
    d=d.copy(); d['ft']=55*np.sin(np.radians(d.q.abs())); d['p1']=d.pos==1; e=pd.cut(d.ev,E,labels=False,right=False); f=pd.cut(d.ft,FT,labels=False,right=False)
    print('   he has them, of 1,000 low balls: %.0f (outs %.0f, hits %.0f, errors %.0f); by speed from'%tuple(1000*x.mean() for x in (d.p1,d.p1&d.out,d.p1&(d.hit>0),d.p1&(d.err>0))),s4(E[:-1]),'|',s4(1000*d.p1.groupby(e).sum().reindex(range(7))/len(d),'%5.1f'),'| by launch from -91 -25 -10 -4 0 4 7:',s4(1000*d.p1.groupby(pd.cut(d.la,[-91,-25,-10,-4,0,4,7,10.1],labels=False,right=False)).sum()/len(d),'%5.1f'))
    print('   how far off his line, of 1,000 low balls (feet from %s): %s'%(s4(FT[:-1]),s4(1000*d.p1.groupby(f).sum().reindex(range(8))/len(d),'%5.1f')))
    for i in range(7): q=d[e==i]; print('   %3d mph up: of 100 going there he has %s | all balls there of 1,000 %s'%(E[i],s4(100*q.p1.groupby(f).mean().reindex(range(8))),s4(1000*q.groupby(f).size().reindex(range(8))/len(d),'%5.1f')))
    n=d[d.q.abs()<6]; print('   within 6 degrees of second base, of 100: pitcher %.0f, catcher %.0f, middle infielders %.0f, corners %.0f, through %.0f; outs %.0f'%tuple(100*x.mean() for x in (n.pos==1,n.pos==2,n.pos.isin((4,6)),n.pos.isin((3,5)),n.thru,n.out)))
print('MLB 2024-25'); tab(m); print('MLB 2026'); tab(real((2026,)))
for a in sys.argv[1:]: print(a); tab(toss(a))
