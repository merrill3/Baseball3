# 7b2f38b (707b): shared. 706's ours with rec38.js's rows. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f38')); from lib38 import *
NQ='q0 qc qe e0 bt qo qm qE qu e1'.split()
def ours38(m,arm):
    o=ours37(m,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.q'%(arm,s),'f4').reshape(-1,10) for s in SE]).astype(float); assert len(a)==len(o)
    o=o.join(pd.DataFrame(a,columns=NQ)); assert (o.qE==(o.code==7)).all(); return o
