# 7b2f (543): how far from home each infielder has his outs, by feet he goes sideways (90 mph up): MLB's tracked place, and MLB's balls through our field on the same cells: middle and 90 %, feet; how much deeper than he stood.   python3 -W ignore deep.py ARM
from lib43 import *
n=sys.argv[1]; A=sav(); O=asked(toss(n)); print('feet from the spot',s4(F[:-1]+2.5))
for p in (5,3,6,4):
    for t,d in (('MLB',A),(n,O)):
        d=d[(d.pos==p)&(d.ev>=90)]; o=d[d.out]; k=pd.cut(o.feet,F,labels=False); x=o.pd-o.deep; g=lambda v,q:v.groupby(k).quantile(q).reindex(range(11)); print('%s %-4s depth of outs: middle %s | 90%% %s | past his own depth, middle %s 90%% %s'%(PN[p],t,s4(g(o.pd,.5)),s4(g(o.pd,.9)),s4(g(x,.5)),s4(g(x,.9))))
