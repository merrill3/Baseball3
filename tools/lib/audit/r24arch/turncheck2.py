# 544b's point, checked on the architect's own three seasons: with the angle as a ramp (none to 60 degrees, whole at 120) does it hold against the distance?
import pandas as pd,numpy as np
J=pd.read_pickle('/root/w/sv.pkl'); J=J[J.q_ang.notna()&J.pp.notna()].copy(); J['y']=(J.res!='Hold')*1.
pc=J.pp.clip(.005,.995); J['lg']=np.log(pc/(1-pc)); J['lg2']=J.lg**2; J['ang']=(J.q_ang-90)/60; J['ramp']=((J.q_ang-60)/60).clip(0,1); J['d2']=(J.q_d2-200)/50; J['near']=((J.q_d2.clip(upper=200)-200)/50); J['far']=((J.q_d2.clip(lower=200)-200)/50)
def fit(d,cols):
    X=np.c_[np.ones(len(d)),d[cols].values.astype(float)]; yy=d.y.values; w=(d.w/d.w.mean()).values; b=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-X@b)); H=(X*(w*p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H,X.T@(w*(yy-p)))
    ll=(w*(yy*np.log(p)+(1-yy)*np.log(1-p))).sum(); se=np.sqrt(np.diag(np.linalg.inv(H))); return ' '.join('%s %+.2f (%.2f)'%(c,b[i+1],se[i+1]) for i,c in enumerate(cols))+' | loglik %.1f'%ll
M=J[J.pp.between(.1,.9)]; print('n',len(M),'corr angle, distance %.2f'%np.corrcoef(M.q_ang,M.q_d2)[0,1])
for cols in (['lg','lg2','ang','d2'],['lg','lg2','ramp','d2'],['lg','lg2','ramp'],['lg','lg2','d2'],['lg','lg2','ramp','near','far'],['lg','lg2','ang','near','far'],['lg','lg2','near','far']): print(fit(M,cols))
print('tried less estimate, of 100 (plays): rows the angle, columns the distance from second 120-170, 170-200, 200-230, 230-270, 270 up')
for a,b in ((0,60),(60,80),(80,100),(100,120),(120,181)):
    r=[]; 
    for u,v in ((120,170),(170,200),(200,230),(230,270),(270,400)):
        d=M[M.q_ang.between(a,b)&(M.q_d2>=u)&(M.q_d2<v)]; r.append('%+4.0f (%4d)'%(100*np.average(d.y-d.pp,weights=d.w),len(d)) if len(d)>=25 else '     .     ')
    print('%3d-%3d'%(a,b),' | '.join(r))
