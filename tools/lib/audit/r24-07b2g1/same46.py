# 7b2g1 part 1.1: does the side or the platoon part the kinds? Direction and front by kind, side and same or opposite hand, with the place taken out.   python3 -W ignore same46.py [Q.json]
from sim46 import *
m=real(); X=[('MLB',m)]
if len(sys.argv)>1: x=replay(prep(ours('r2','104 105')),json.load(open(sys.argv[1]))); X.append(('told',x[x.fair]))
for n,d in X:
    for R in (True,False):
        for s in (True,False):
            e=d[(d.R==R)&(d.same==s)]; g=[e[e.k==k] for k in range(6)]; print('%-5s %s %s n %s | direction %s | front %s | speed %s | inside %s'%(n,'RL'[not R],'same' if s else 'opp ',T([len(y)/len(d[d.R==R])*100 for y in g],'%4.1f'),T([y.ad.mean() for y in g],'%5.1f'),T([y.front.mean() for y in g],'%5.1f'),T([y.release_speed.mean() for y in g],'%5.1f'),T([y.ins.mean() for y in g],'%5.2f')))
