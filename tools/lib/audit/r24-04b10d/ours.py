# Our recorded swings (rec.js) and what they would miss with other timing and other shares of the where error.   from ours import *
from swings import *; from scipy.special import ndtr
TM=np.array([-76,-29,-23,-19,-15,-12,-10,-7,-5,-3,-1,2,4,6,9,12,15,19,24,31,78.]); DE=np.array([71.59,43.08,40.09,38.12,36.58,35.25,34.04,32.95,31.92,30.92,29.94,28.96,27.98,26.97,25.92,24.77,23.51,22.05,20.2,17.43,-5]); DEEP=np.array([2.8,2.9,5.2,6.3,5.2,8.7,3.4,4.3])
def read(*f):
    a=np.concatenate([np.fromfile(p,np.float32).reshape(-1,16) for p in f]).astype(float); d=pd.DataFrame(a[:,:15],columns='s b t in_ z v tm mean sd reach r ev la pull bat'.split()); 
    for c in 'sbtr': d[c]=d[c].astype(int)
    d['pull']=-d['pull']; d.loc[(d.r==2)&(d['pull'].abs()>45),'r']=1; d['miss']=d.r==0;   # rec.js writes the pull side below 0; past the lines is a foul
    d['g']=GR[d.t.values]; d['c']=cell(d); return d
def front(d,tm): return 30+(np.interp(tm,TM,DE)-30)*.886*(86/d.v.values)**.8857+1.9935*d.in_.values-1.6-.3652*DEEP[d.t.values]*np.clip(d.z.values-2.4,-1.2,1.2)
def point(d,tm): return -(2.302*(front(d,tm)-28.8)+3.1*d.in_.values+.2)    # where the bat points, degrees, MLB's sign (below 0: early)
def pmiss(d,tm,k,rad=.7):
    R=d.reach.values*np.maximum(0,1-rad*(tm/80)**2); s=d.sd.values*k; m=d['mean'].values; return np.where(abs(tm)>80,1.,1-(ndtr((R-m)/s)-ndtr((-R-m)/s)))
SH=np.array([1.0338,.9013,.6459])
