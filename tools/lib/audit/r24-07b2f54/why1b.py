# 7b2f54: which way is "in front"? Marks by absolute heading and by heading off the line home, signed (+ toward first), by man.   python3 -I -W ignore why1b.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
t=T(); _,i,a,d=geo(t.sx,t.sy,t.hx,t.hz); m=t.mark.values
hd=np.degrees(np.arctan2(t.hx-t.sx,-(t.hz-t.sy))).values; of=np.degrees(np.arctan2(a,i)).values if hasattr(a,'values') else np.degrees(np.arctan2(a,i))
print('result of the play against mark: front/side/behind'); 
for n,k in (('hit',t.hit==1),('out',t.out==1),('error',t.err==1)): print('  ',n,np.round(np.bincount(m[k.values],minlength=3)/k.sum(),3),k.sum())
for nm,h in (('heading from straight down the field (0 = toward home plate side, + = toward first side)',hd),('off his line home',of)):
    print(nm)
    for p,n in FOUR:
        k=(t.man.values==p)&(d>=25); print('  %-6s'%n,' '.join('%d:%d/%d/%d(%d)'%(c,*(100*np.bincount(m[q],minlength=3)/q.sum()).round(),q.sum()) for c in range(-180,180,20) for q in [k&(h>=c)&(h<c+20)] if q.sum()>30))
