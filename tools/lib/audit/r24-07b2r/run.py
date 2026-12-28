# 7b2r: rec49.js's rows.   from run import *
import pandas as pd,numpy as np,glob,sys
C='play kind frm nb outs est dare true atnb atprev t0 s0 v0 speed sk airm ball tp ready px py sx sy pos arm armSeen ev la sp L inn diff occ park code end thr go err steal vb dir last spare'.split()
Q=[.1,.25,.5,.75,.9]
def runs(arm='t1',S=(104,105,106,107),D='/root/w/r9'):
    d=pd.concat([pd.DataFrame(np.fromfile('%s/%s-%d.run'%(D,arm,s),'f4').reshape(-1,44).astype('f8'),columns=C).assign(seed=s) for s in S],ignore_index=True); d['dist']=np.hypot(d.px,d.py); d['asked']=d.est>d.dare; return d
pc=lambda x,k='%5.2f':' '.join(k%v for v in np.nanquantile(x,Q)) if len(x) else '-'
