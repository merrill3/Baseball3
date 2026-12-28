# 7b2g8: a barrel hanging a fixed number of degrees less than its path: the ceiling (our replay) and a fair ball's direction (MLB alone, one set of balls for every form).   python -W ignore fixed.py
import os,sys; H8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H8+'/../r24-07b2g7'); src=open(H8+'/fall.py').read().split("for c in (1.,")[0]; exec(src.replace("os.path.abspath(__file__)","H8+'/x'"))
base=x.h.values
for o in (0,5,8,11,14):
    L=turn7(x.assign(h=np.clip(base-o,3,75)),D,W)[4]; fall('barrel %d less than its path'%o,base,np.round(L)-x.aa.values,x.ad.values,x.z.values)
from mech2 import *
for y in (2024,2025,2026):
    q=mlbf((y,),n=40000); O=(-5,0,3,5,8,11,14); G={}; k=q.laj.between(-30,50).values.copy()
    for o in O: G[o]=given(q,np.clip(q.h.values-o,3,75)); k&=(q._e<1).values&(abs(G[o]-q.ad)<60).values
    v=q[k].reset_index(drop=True); g=np.array([like(v,[G[o][k]])[0] for o in O]); P=np.polyfit(O,g,2); print(y,'direction, n %d: gain per 1,000 against 0 less, at'%len(v),O,T(1000*(g[1]-g),'%+.0f'),'| best %.1f less'%(-P[1]/2/P[0]))
