# 7b2f6g (588): the reach and the hot ball sized together on MLB's endings of the very same balls (even-numbered games of 2024-25), by our man's seconds to spare; the shapes of ours (who has it, who is late) from tosses with no hot ball at all (n4; n3 n2 n1: the dive cut to 3 2 1 ft).   python3 -W ignore size.py [HALF=1 or YEARS=2026 to size on others, a check]
import sys; Z0=[a for a in sys.argv[1:]]; hf=next((a for a in Z0 if a[:4]=='HALF'),'HALF=0'); yy=[a for a in Z0 if a[:5]=='YEARS']; sys.argv=['x','n4-Ez']+(yy if yy else [hf])
from near2 import *; from scipy.optimize import minimize
STEP={5:.10,6:.06,4:.06}
def tab(a):
    O=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28),columns=C); i=O.i.astype(int).values; p=m.pos.values[i]; j=np.arange(len(O)); Z=O[C[20:]].values; O['e']=Z[j,2*(p-3)]; O['te']=Z[j,2*(p-3)+1]; O['pos']=p; O['ii']=i; same=O.who.values+1==p; thru=O.who.isin([6,7,8]).values|(O.who.values<0); k=(same|thru)&(O.foul.values==0)&(O.e.values>-8); O['S']=np.where(thru,0.,1.); O['late']=(O.bases>0)&(O.code!=7)&~thru; q=O[k]
    return O,q
G_e=np.arange(-1.2,1.6,.05)
def curves(q):   # by ease: share he has; share of those late, by position (smoothed over .05 s)
    r={}
    for p in (5,6,4):
        x=q[q.pos==p]; K=lambda v,w:np.array([np.sum(np.exp(-.5*((x.e.values-g)/.03)**2)*w*v)/max(1e-9,np.sum(np.exp(-.5*((x.e.values-g)/.03)**2)*w)) for g in G_e]); s=x.S.values; r[p]=(np.maximum.accumulate(K(s,1.)),K(x.late.values*1.,s+1e-9))
    return r
def data(a):
    O,q=tab(a); e=O.groupby('ii').e.mean(); t=O.groupby('ii').te.mean(); th=q[q.S==1].groupby('ii').t.mean(); d=m.loc[ok].copy(); d['e']=e.reindex(d.index); d['t']=th.reindex(d.index).fillna(t.reindex(d.index)); return d[(d.e>-8)&(d.w>0)]
def like(q,d,cv,free=False,full=False):
    c=q[0]; dl=d.pos.map(STEP).values*c if not free else d.pos.map(dict(zip((5,6,4),q[7:10]))).values; at1,fall,past,E0,sc,at=np.exp(q[1]),q[2],1/(1+np.exp(-q[3])),1/(1+np.exp(-q[4])),np.exp(q[5]),q[6]; E=d.e.values-dl; S=np.zeros(len(d)); L=np.zeros(len(d))
    for p in (5,6,4): k=d.pos.values==p; S[k]=np.interp(E[k],G_e,cv[p][0]); L[k]=np.interp(E[k],G_e,cv[p][1])
    h=np.minimum(MOST,at1*np.exp(-fall*(d.t.values-1))); u=E0*np.exp(-np.maximum(0,E-at)/sc); by=np.clip(1-S+S*h*past,.003,.997); hit=np.clip(S*(h*(1-past)+(1-h)*(u+(1-u)*L)),.002,.99); rest=np.clip(1-by-hit,.002,1); w=d.w.values; T_=d.MT.values; H_=d.MH.values
    return -np.sum(w*(T_*np.log(by)+H_*np.log(hit)+(1-T_-H_)*np.log(rest))) if not full else (by,hit)
MOST=next((float(a[5:]) for a in Z0 if a[:5]=='MOST='),.45)
def fit(a,cv,fix=None,free=False):
    d=data(a); x0=[.7,np.log(.05),4.,-1.,-1.4,np.log(.25),.05]+([.07,.05,.05] if free else []); f=lambda q:like(np.r_[fix,q[1:]] if fix is not None else q,d,cv,free)+50*(min(0,q[2])**2+max(0,q[2]-9)**2); r=min((minimize(f,x,method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-3,fatol=.05,adaptive=True)) for x in (x0,[.3,np.log(.1),6.,-2.,-1.,np.log(.15),0.]+x0[7:])),key=lambda r:r.fun); return r,d
def say(n,r,free=False): q=r.x; print('%-34s misfit %.1f | %s at1 %.3f fall %.2f past %.2f edge %.3f s %.3f at %+.3f'%(n,r.fun,('later 3B %.3f SS %.3f 2B %.3f'%tuple(q[7:10])) if free else 'scale %.2f'%q[0],np.exp(q[1]),q[2],1/(1+np.exp(-q[3])),1/(1+np.exp(-q[4])),np.exp(q[5]),q[6]),flush=True)
if __name__=='__main__':
    cv=curves(tab('n4-Ez')[1]); print(YR,hf,'plays',ok.sum())
    for p in (5,6,4): print(PN[p],'ours has it, by seconds to spare -.5 to .3:',' '.join('%.2f'%np.interp(g,G_e,cv[p][0]) for g in np.arange(-.5,.31,.1)),'| late',' '.join('%.2f'%np.interp(g,G_e,cv[p][1]) for g in np.arange(-.5,.31,.1)))
    for a,t in (('n4-Ez','P0, point as it is'),('n4-Hz','P5, .5 ft drawn in'),('n4-Oz','P10, 1 ft drawn in')): r,d=fit(a,cv); say(t,r); 
    r,d=fit('n4-Ez',cv,free=True); say('P0, positions free',r,True)
    r,d=fit('n4-Ez',cv,fix=0.); say('no later step at all',r)
    for a in ('n3','n2','n1'): r,d=fit('n4-Ez',curves(tab(a+'-Ez')[1]),fix=0.); say('no later step, dive to %s ft'%a[1],r)
