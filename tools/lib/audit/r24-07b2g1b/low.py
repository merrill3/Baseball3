# 7b2g1c: where low balls and hard flies land, by 15 degrees from the opposite line, point beside the base and MLB.   python3 -W ignore low.py POINT..
from door import *
d=swings(500000,seed=61); write(d); D6=np.arange(-45,46,15); h=lambda v:T(100*np.histogram(v,D6)[0]/len(v))
for nm in ['MLB','base']+sys.argv[1:]:
    if nm=='MLB': x=d[(d.c==2)&d.p.notna()&d.launch_angle.notna()&(d.p.abs()<=45)].rename(columns=dict(launch_angle='la',launch_speed='ev')); c='p'
    else: e=told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'low')); x=e[(e.c==2)&(e.land.abs()<=45)]; c='land'
    print('%-5s'%nm,' | '.join('%s %s'%(l,h(x[w][c])) for l,w in (('low right',(x.la<10)&x.R),('low left',(x.la<10)&~x.R),('10 to 25',x.la.between(10,25)),('over 25',x.la>25),('hard flies',(x.la>25)&(x.ev>=95)))))
