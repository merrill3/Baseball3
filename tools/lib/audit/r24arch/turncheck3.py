# 548 says the ramp starts at 30 degrees, not 60. On the architect's three seasons (second base): which ends fit best?
import pandas as pd,numpy as np
J=pd.read_pickle('/root/w/sv.pkl'); J=J[J.q_ang.notna()&J.pp.notna()].copy(); J['y']=(J.res!='Hold')*1.
pc=J.pp.clip(.005,.995); J['lg']=np.log(pc/(1-pc)); J['lg2']=J.lg**2
M=J[J.pp.between(.1,.9)]
def fit(d,cols):
    X=np.c_[np.ones(len(d)),np.column_stack(cols)]; yy=d.y.values; w=(d.w/d.w.mean()).values; b=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-X@b)); H=(X*(w*p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H,X.T@(w*(yy-p)))
    return (w*(yy*np.log(p)+(1-yy)*np.log(1-p))).sum(),b,np.sqrt(np.diag(np.linalg.inv(H)))
print('plays',len(M))
for a,b in ((0,120),(30,120),(45,120),(60,120),(30,100),(60,100),(30,140),(60,140),(75,120)):
    ll,bb,se=fit(M,[M.lg,M.lg2,((M.q_ang-a)/(b-a)).clip(0,1)]); print('ramp %3d to %3d: log likelihood %.1f, height %+.2f (%.2f)'%(a,b,ll,bb[3],se[3]))
st=[(M.q_ang.between(lo,hi,inclusive='left'))*1. for lo,hi in ((30,45),(45,60),(60,75),(75,90),(90,105),(105,120),(120,181))]
ll,bb,se=fit(M,[M.lg,M.lg2]+st); print('free steps (under 30 is 0): log likelihood %.1f; 30-45 45-60 60-75 75-90 90-105 105-120 120 up: %s'%(ll,' '.join('%+.2f (%.2f)'%(v,e) for v,e in zip(bb[3:],se[3:]))))
print('plays by step:',[int(s.sum()) for s in st], 'under 30:',int((M.q_ang<30).sum()))
