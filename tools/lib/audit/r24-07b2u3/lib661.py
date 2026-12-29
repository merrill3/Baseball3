# 7b2u3: loads Savant's running-game tables (no names kept) and small fits.
import pandas as pd,numpy as np
Y=(2024,2025,2026); D='/root/w/sv/'
def tab(kind,b,m='All',y=None):
    r=[]
    for q in ([y] if y else Y):
        d=pd.read_csv(D+'%s-%s-%d%s.csv'%(kind,b,q,'-'+m if m else ''),encoding='utf-8-sig').drop(columns=['player_name','team_name'],errors='ignore'); d['y']=q; r.append(d)
    d=pd.concat(r,ignore_index=True).rename(columns=dict(player_id='id',r_primary_lead='L1',r_secondary_lead='L2',r_sec_minus_prim_lead='G',r_primary_lead_sbx='T1',r_secondary_lead_sbx='T2',r_sec_minus_prim_lead_sbx='TG'))
    return d
def speeds():
    s={}
    for q in Y:
        a=pd.read_csv('/root/w/sprint-%d.csv'%q,encoding='utf-8-sig')
        for i,v in zip(a.player_id,a.sprint_speed): s[int(i),q]=v
    return s
SP=speeds()
def speed(i,y):
    for q in (y,y-1,y+1,y-2,y+2):
        if (i,q) in SP: return SP[i,q]
    return np.nan
pc=lambda x,f='%.1f':' '.join(f%q for q in np.nanpercentile(x,[10,50,90]))
def wcorr(a,b,w): a=a-np.average(a,weights=w); b=b-np.average(b,weights=w); return (w*a*b).sum()/np.sqrt((w*a*a).sum()*(w*b*b).sum())
from scipy.optimize import minimize
GX,GW=np.polynomial.hermite_e.hermegauss(31); GW=GW/GW.sum()
def bn(k,n,X,s0=.5,habit=True):
    """k of n, logistic on X, a normal habit by row (sd s): max likelihood. Returns b, s, minus log likelihood, sd errors (from the curvature)"""
    k=np.asarray(k,float); n=np.asarray(n,float); X=np.asarray(X,float); p=k.sum()/n.sum(); b0=np.zeros(X.shape[1]); b0[0]=np.log(p/(1-p))
    def f(z):
        e=(X@z[:-1])[:,None]+(np.exp(z[-1]) if habit else 0)*GX[None,:]; L=k[:,None]*e-n[:,None]*np.logaddexp(0,e); q=L.max(1,keepdims=True); W=np.exp(L-q)*GW; S=W.sum(1); r=(k[:,None]-n[:,None]/(1+np.exp(-e)))*W/S[:,None]; g=np.append(-(X.T@r.sum(1)),-(np.exp(z[-1])*(r*GX).sum()) if habit else 0.); return -(q[:,0]+np.log(S)).sum(),g
    o=minimize(f,np.append(b0,np.log(s0)),jac=True,method='BFGS',options=dict(gtol=1e-4,maxiter=300)); z=o.x; m=len(z); H=np.zeros((m,m))
    for i in range(m): d=np.zeros(m); d[i]=1e-4; H[i]=(f(z+d)[1]-f(z-d)[1])/2e-4
    if not habit: H[-1,-1]=1
    se=np.sqrt(np.abs(np.diag(np.linalg.pinv((H+H.T)/2)))); return z[:-1],np.exp(z[-1]),o.fun,np.append(se[:-1],se[-1]*np.exp(z[-1]))
def spd(v): z=np.asarray(v,float)-27.5; return np.column_stack([np.ones(len(z)),z,np.maximum(z,0),np.maximum(z-1,0),np.maximum(-1-z,0)])
def noise(x,n):
    """x a mean over n: variance between = B, one pitch's = W, by regressing the squared gap on 1/n (weights n)"""
    x=np.asarray(x,float); n=np.asarray(n,float); B,Wv=x.var(),1.
    for _ in range(30): w=1/(B+Wv/n); m=(w*x).sum()/w.sum(); r=(x-m)**2; A=np.column_stack([np.ones(len(x)),1/n])*w[:,None]; B,Wv=np.linalg.lstsq(A,r*w,rcond=None)[0]; B=max(B,1e-6); Wv=max(Wv,1e-6)
    return B**.5,Wv**.5
