# How far an outfielder stands from his usual spot on one pitch: the feet a ball asked of him less the feet from his usual spot, MLB (range.pkl) beside a toss read the same way (usual spot: his mean one; spots and landings rounded to 10 ft as MLB's).   SCR=.. python3 jitter25.py BALLS NAME=TOSS.f32 ..
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from spare import *
b=balls(sys.argv[1]); Z=[('MLB',mlb())]; R=lambda x:(x/10).round()*10
for a in sys.argv[2:]:
    n,v=a.split('='); d=ours(v,b); d['pos']=np.select([np.degrees(np.arctan2(d.sx,d.sy))<-13,np.degrees(np.arctan2(d.sx,d.sy))>13],[7,9],8); m=d.groupby('pos')[['sx','sy']].transform('mean'); d['sx'],d['sy'],d['lx'],d['ly'],d['t']=R(m.sx),R(m.sy),R(d.lx),R(d.ly),d['T']+.427; Z.append((n,d))
for n,d in Z:
    d=d[(d.wall==0)&(d.r>200)].copy(); d['g']=np.hypot(d.lx-d.sx,d.ly-d.sy); d['x']=d.d-d.g; ux,uy=(d.lx-d.sx)/d.g,(d.ly-d.sy)/d.g; q=np.hypot(d.sx,d.sy); d['dir']=(ux*d.sx+uy*d.sy)/q
    for l,m in(('straight back',d.dir>.9),('back and across',d.dir.between(.4,.9)),('across',d.dir.abs()<.4),('in and across',d.dir.between(-.9,-.4)),('straight in',d.dir<-.9)):
        w=d[m&(d.g>=40)]; print('%-5s %-16s n %5d mean %5.1f sd %.1f | 5 25 50 75 95: %s'%(n,l,len(w),w.x.mean(),w.x.std(),w.x.quantile([.05,.25,.5,.75,.95]).round(0).tolist()))
