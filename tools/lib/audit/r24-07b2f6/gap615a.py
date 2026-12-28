# 7b2f6j (615): the straight reads of the tosses.   python3 -W ignore gap615a.py
import numpy as np,pandas as pd
q=pd.read_pickle('/root/w/q.pkl')
def r(f,y=None):
    o=np.fromfile('/root/w/t/v0-%s.f32'%f,'f4').reshape(-1,28); o=o[o[:,15]==0]; i=o[:,0].astype(int); t=(o[:,2]>=6)&(o[:,2]<=8); h=o[:,18]>0
    if y: k=np.isin(q.y.values[i],y); t,h=t[k],h[k]
    print(f,y or '','through %.1f infield hits %.1f'%(1000*t.mean(),1000*(h&~t).mean()))
for f in ('g8A','g8O','g8F','cAA','cAF'): r(f)
for f in ('O','F'): r(f,(2024,2025)); r(f,(2026,))
