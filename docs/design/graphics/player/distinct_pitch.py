# How far apart the kinds of delivery are: python distinct_pitch.py. The mean distance between the same joints of every two kinds, inches, the hips laid on each other; and the closest pair.
import numpy as np,motion as M,pitching as Q
N=[k for k in Q.KINDS if k!='plain']; K=('head','elbF','elbB','handF','handB','kneeF','kneeB','ankF','ankB')
for t in(-.8,-.64,-.4,-.3,-.145,0,.2,.3,.4,.5,.6):
    P=np.array([(lambda J:[J[k]-J['pc'] for k in K])(M.pitch(t,kind=n)) for n in N]); d=[(np.linalg.norm(P[i]-P[j],axis=1).mean(),N[i],N[j]) for i in range(len(N)) for j in range(i)]; lo=min(d); print(f'{t*1000:5.0f} ms  mean {np.mean([x[0] for x in d]):4.1f} in, closest {lo[0]:4.1f} ({lo[1]}, {lo[2]})')
