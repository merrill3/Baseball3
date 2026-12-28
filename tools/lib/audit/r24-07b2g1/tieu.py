# 7b2g1 part 1.3: the bat by the ball's launch, fair balls: direction and climb at each launch, MLB beside ours.   python3 -W ignore tieu.py Q.json
from sim46 import *
m=real(); d=prep(ours('r2','104 105')); x=replay(d,json.load(open(sys.argv[1]))); x['dv']=d.dv; x=x[x.fair]; b=d[d.fair]; b=b.assign(ad=b.ad+b.lean/C['bat']); E=[-91,-45,-30,-20,-10,0,10,20,30,40,50,65,91]
for c in ('ad','aa','front'):
    for R in (True,False):
        for n,e in (('MLB',m),('base',b),('told',x)): e=S(e,R); g=e.groupby(np.digitize(e.la,E)); print(c,'RL'[not R],'%-5s middle %s | sd %s'%(n,T(g[c].median()),T(g[c].std())))
print('our dv by launch',T(x.groupby(np.digitize(x.la,E)).dv.median()),'| dv 1 10 50 90 99',T(np.quantile(x.dv,[.01,.1,.5,.9,.99])))
