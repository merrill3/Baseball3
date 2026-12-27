# 7b2f2b, cause 3: seconds late by degrees and by feet from the line (at the bases, 90 ft out; at our plain pick-up), by how near a corner infielder it passes, by exit speed and launch; and up the middle beside the shortstop and second baseman.   python3 -W ignore lines.py [LOW HIGH]
from lib import *; a=sys.argv[1:] or ['il','ih']; L,H=load(a[0]),load(a[1],'hh'); s=lambda r:'%5.2f (%.2f) %3.0f>%3.0f %5d'%r if r[0]==r[0] else '   .                  '
for t,D in (('under 14',L),('14 to 28',H)):
    D=D[D.b==0]; print('\n%s, by degrees from center: left line | right line'%t)
    for u,w in ((45,50),(44,45),(43,44),(42,43),(41,42),(40,41),(39,40),(38,39),(36,38),(34,36),(32,34),(28,32),(24,28),(18,24),(12,18)): print('%2d-%2d '%(u,w),s(late(D[(-D.p>=u)&(-D.p<w)])),'|',s(late(D[(D.p>=u)&(D.p<w)])),'| most likely s, width: %.1f %.1f | %.1f %.1f'%(ml(D[(-D.p>=u)&(-D.p<w)])[1:]+ml(D[(D.p>=u)&(D.p<w)])[1:]))
    d=D.copy(); d['fl']=np.where(d.a<45,d.q_out*np.sin(np.radians(45-d.a)),0); print('by feet inside the line where ours is picked up (as written): left | right')
    for u,w in ((-1,.01),(.01,8),(8,16),(16,24),(24,32),(32,40),(40,55),(55,75),(75,110)): print('%3d-%3d '%(max(u,0),w),s(late(d[(d.p<0)&(d.fl>u)&(d.fl<=w)])),'|',s(late(d[(d.p>0)&(d.fl>u)&(d.fl<=w)])))
D=L[L.b==0].copy(); D['n']=D.a>=38; print('\nlow balls by exit speed: lines | gaps, 10 to 24 | center')
for u,w in ((0,75),(75,85),(85,90),(90,95),(95,100),(100,105),(105,125)): q=D[(D.ev>=u)&(D.ev<w)]; print('%3d-%3d '%(u,w),' | '.join(s(late(x)) for x in (q[q.n],q[q.a.between(10,24)],q[q.a<10])))
print('by launch')
for u,w in ((-25,-10),(-10,-5),(-5,0),(0,4),(4,7),(7,10),(10,14)): q=D[(D.la>=u)&(D.la<w)]; print('%3d-%3d '%(u,w),' | '.join(s(late(x)) for x in (q[q.n],q[q.a.between(10,24)],q[q.a<10])))
# infielders: Savant's average spots, nobody on (BALL.spots): degrees at his depth; feet the ball passes him
import json,re; sp={'L':{'1B':(124.6,37.89),'2B':(148,19.59),'3B':(124,-24.12),'SS':(152.9,-4.72)},'R':{'1B':(113.6,29.62),'2B':(153,10),'3B':(122.1,-36.63),'SS':(148.2,-18.51)}}
D['past']=9e9; D['side']=0
for k in sp:
    for p,(r,g) in sp[k].items(): m=D.R==(k=='R'); f=r*np.radians(D.p-g); z=m&(f.abs()<D.past.abs()); D.loc[z,'past']=f[z]; D.loc[z,'who2']=p
print('\nlow balls by feet from the nearest infielder\'s spot (as written): third or first baseman, on the line side of him | on the middle side of him | shortstop or second baseman')
c=D.who2.isin(['3B','1B']); out=np.where(D.who2=='3B',-D.past,D.past)
for u,w in ((0,6),(6,10),(10,15),(15,20),(20,30),(30,45)): m=D.past.abs().between(u,w); print('%2d-%2d ft '%(u,w),' | '.join(s(late(D[m&x])) for x in (c&(out>0),c&(out<0),~c)))
print('the same at one place, 38 to 42 degrees from center: by feet from the corner infielder'); m0=D.a.between(38,42)
for h,m1 in (('right-handed',D.R),('left-handed',~D.R)): print(h,' left',s(late(D[m0&m1&(D.p<0)])),' right',s(late(D[m0&m1&(D.p>0)])))
