# 7b2f (543): is our ball's clock right? At one time to a fielder's depth (our flight) and the same feet to go (10 to 25 ft sideways), how many balls get by, by launch: if a chopped ball takes longer in our flight than in MLB's parks, MLB's chopped balls get by oftener than flat ones at "one time"; ours can't.   python3 -W ignore clock.py ARM
from lib43 import *; src=open('cover.py').read().split('TB=')[0].replace('from lib43 import *; ',''); exec(src)
LB=[-60,-15,-10,-5,0,5,10]; TB=[.9,1.05,1.2,1.35,1.5,1.75]; print('launch from                      ',s4(LB[:-1]))
for n,P in (('corners',(3,5)),('middle',(4,6))):
    for lo,hi in ((0,6),(10,17),(17,25)):
        for a,b in zip(TB,TB[1:]):
            t=''
            for d in (j,O):
                if 't0' not in d: d['t0']=tt(np.c_[d.ev,d.la,d.deep])
                q=d[d.pos.isin(P)&(d.t0>=a)&(d.t0<b)&d.feet.abs().between(lo,hi)&(d.ev>=70)]; c=pd.cut(q.la,LB,labels=False,right=False); g=((100.*q.thru*q.w).groupby(c).sum()/q.w.groupby(c).sum()).where(q.groupby(c).size()>=50).reindex(range(6)); t+=' | %s %s'%('ours' if d is O else 'MLB',s4(g))
            print('%-8s %2d-%2d ft %.2f to %.2f s%s'%(n,lo,hi,a,b,t))
