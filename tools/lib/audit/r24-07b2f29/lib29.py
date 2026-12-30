# 7b2f29 (698): shared. 697's tables with the ball at his stop (rec29's OUT.h). Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f28')); from lib28 import *
import json
def both29(arm):
    m,o=both(arm); a=np.concatenate([np.fromfile(W+'s28/%s-%d.f32.h'%(arm,s),'f4').reshape(-1,4) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns=['up9','fly9','fall9','mph9']))
    o['x_la']=o.la/10; o['x_up']=o.up9; o['x_fly']=o.fly9; o['x_fall']=o.fall9
    o['P']=(o.end==1); m['P']=(m.end==1); o['air']=(o.P&(o.kind==5))*1.; o['wild']=(o.kind==3)
    for d in (m,o): d['s3']=np.digitize(d.ev,[70,90]); d['s2']=(d.ev>=70)*1
    return m,o
SIX=[(l,s) for l in (0,1,2) for s in (0,1)]
AIR=dict(all=(911,39.2,24.6,35.3,.7),b=[(0,1,119,19.3,46.2,32.8,.8),(0,2,326,25.5,27.6,45.4,1.2),(1,1,230,55.7,20.4,23.5,.4),(1,2,236,52.1,13.6,34.3,0.)])   # MLB, r24arch/out/liner.txt: launch half, speed, balls, caught, other outs, hits, errors
