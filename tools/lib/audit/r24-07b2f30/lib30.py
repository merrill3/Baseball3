# 7b2f30 (699): shared. 698's tables; k30() adds rec30's clock of the balls `air` knocked down. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f29')); from lib29 import *
KC='a_lost a_tb a_t1 a_cov a_b a_m a_clean air9'.split()
def k30(o,arm): a=np.concatenate([np.fromfile(W+'s28/%s-%d.f32.k'%(arm,s),'f4').reshape(-1,8) for s in SE]).astype(float); assert len(a)==len(o); return o.join(pd.DataFrame(a,columns=KC))
