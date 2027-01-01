# 7b2f50 (722): read only: the pitcher's own throws gone wild, of 100 balls he had, under and past 45 ft (read49.py's count).   SEEDS=.. python3 -W ignore pit50.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib50 import *; sys.path.insert(0,H5+'/../r24-07b2f47'); from lib47 import cntM,cntO
m=M48(); o=O48('J1'); u=np.concatenate([np.fromfile(W+'s31/J1-%d.f32.p'%s,'f4').reshape(-1,20) for s in SE]); hm=np.hypot(m.x,m.z).values; ho=np.hypot(u[:,18],u[:,19])
for t,f in (('under 45 ft',lambda h:h<45),('45 ft up',lambda h:h>=45)):
    r=[]
    for d,c,q,h in ((m,cntM(m,1,'throw'),m.end==1,hm),(o,cntO(o,1,'throw'),o.qm==1,ho)): k=f(h)&q.values; x=(c*k).sum(); r+=['%.2f (%.2f) n %d'%(100*x/k.sum(),100*max(x,1)**.5/k.sum(),k.sum())]
    print(t,'MLB %s | arm %s'%tuple(r))
