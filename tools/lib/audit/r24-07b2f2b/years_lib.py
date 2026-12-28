# 7b2f2b, 544b's shared parts.   from years_lib import *
import pandas as pd,numpy as np,sys
J=pd.read_pickle('/root/w6/plays.pkl'); J=J[J.L.notna()&(J.A.notna()|(J.kind=='f3h'))&J.w.notna()].copy(); lgt=lambda p:np.log(p/(1-p)); J['lg']=lgt(J.pp.clip(.003,.997)); J['lg2']=J.lg**2; J['lg3']=J.lg**3/10
J['one']=1.; J['ang']=(J.A-90)/60; J['len']=(J.L-200)/50; J['dd']=(J.d2-200)/50; J['line']=(J.p.abs()>=38)*1.; J['low']=(J.la<14)*1.; J['left']=(J.p<0)*1.; J['old']=(J.y<2024)*1.
def fit(d,cols,y='tr',full=False):   # logit; errors that hold whatever the weights (sandwich)
    X=np.c_[np.ones(len(d)),d[cols].values.astype(float)]; t=d[y].values.astype(float); w=(d.w/d.w.mean()).values; b=np.zeros(X.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-np.clip(X@b,-30,30))); H=(X*(w*p*(1-p))[:,None]).T@X+1e-7*np.eye(X.shape[1]); s=np.linalg.solve(H,X.T@(w*(t-p))); b=b+s
        if abs(s).max()<1e-8: break
    p=1/(1+np.exp(-np.clip(X@b,-30,30))); G=X*(w*(t-p))[:,None]; Hi=np.linalg.inv(H); V=Hi@(G.T@G)@Hi; ll=(w*(t*np.log(np.clip(p,1e-9,1))+(1-t)*np.log(np.clip(1-p,1e-9,1)))).sum()
    return (b[1:],np.sqrt(np.diag(V))[1:],ll,p) if full else (dict(zip(cols,b[1:])),dict(zip(cols,np.sqrt(np.diag(V))[1:])),ll)
def say(d,cols,show=None,y='tr'): b,e,l=fit(d,cols,y); return ' '.join('%s %+.2f (%.2f)'%(c,b[c],e[c]) for c in (show or cols))
def mid(d,a=.1,b=.9): return d[d.pp.between(a,b)]
def over(d): return 100*np.average(d.tr-d.exp,weights=d.w),100*(d.tr-d.exp).std()/max(1,len(d))**.5,len(d)   # tried less the estimate mended (exp): 0 on the whole for its kind of play
def cell(d,n=15): return '%+4.0f (%2.0f) %4d'%over(d) if len(d)>=n else '     .  %4d'%len(d)
# Savant's estimate mended for its whole-kind bend (it says 29 where 46 happen): so a cell's figure isn't made by which estimates it holds
J['exp']=np.nan
for k,d in J.groupby(['kind','two']):
    if len(d)>500: J.loc[d.index,'exp']=fit(d,['lg','lg2','lg3'],full=True)[3]
KN={'b2':'second, the batter','b3':'third, the batter','s13':'first to third on a single','s2h':'second to home on a single','d1h':'first to home on a double','f3h':'third to home on a caught fly'}
