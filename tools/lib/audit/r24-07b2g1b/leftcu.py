# 7b2g1c: the one gate left: left-handers' curves met late (the 10th percentile of direction): place or bat? by the pitcher's hand.   python3 -W ignore leftcu.py POINT
from door import *
d=swings(None,(2024,2025,2026),seed=1); d=d[d.k==4].reset_index(drop=True); write(d); e=told(d,run(setup(json.load(open('out/door-%s.json'%sys.argv[1]))),'cu')); i=(d.bat_speed>=50).values
for R in (True,False):
    for S in (True,False):
        w=i&(d.R==R).values&(d.same==S).values; a,b=e[w&(e.c>0).values],d[w&(d.c>0).values&d.ad.notna().values]; f=lambda D,c:T(q5(D[c].values)); near=lambda D:D[D.front.between(20,28)].ad; print('%s v %s curves n %d | place MLB %s ours %s | direction MLB %s ours %s | direction met at 20 to 28 in: MLB %s ours %s | met under 24 in, of 100: %.1f %.1f | height %.2f in %.2f'%('RL'[not R],'RL'[(not R)^(not S)],len(b),f(b,'front'),f(a,'front'),f(b,'ad'),f(a,'ad'),T(q5(near(b).values)),T(q5(near(a).values)),100*(b.front<24).mean(),100*(a.front<24).mean(),b.z.median(),b.ins.median()))
