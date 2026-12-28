# 7b2f6h (594), part 2: the backhand sized on MLB's endings (size.py's fit with a side added). Backhand: own < 0 at all three; full past 4 ft. Forms: seconds (one, or one a man), seconds a foot; the no-outs' factor K on `edge`. Then no-outs by the throw and by the side.   python3 -W ignore hand.py [HALF=1|YEARS=2026]
from size import *
cv=curves(tab('n4-Ez')[1]); d=data('n4-Ez'); P_=d.pos.values; A=d.own.abs().values; bk=np.where(d.own.values<0,np.minimum(1,A/4),0.); STEPv=d.pos.map(STEP).values; print('=====',YR,hf if not yy else yy,'plays',len(d),'backhand past 4 ft',int((bk==1).sum()))
N=dict(none=0,one=1,man=3,foot=1,oneft=2)
def lk(q,form,kf):   # q: 7 base, form's, K's
    b=q[7:7+N[form]]; r=q[7+N[form]:]; s=np.zeros(len(d))
    if form=='one': s=b[0]*bk
    if form=='man': s=np.select([P_==5,P_==6,P_==4],b)*bk
    if form=='foot': s=b[0]*bk*A/10
    if form=='oneft': s=bk*(b[0]+b[1]*(A-10)/10)
    K=np.ones(len(d)) if kf==0 else (np.exp(r[0]*bk) if kf==1 else np.exp(np.select([P_==5,P_==6,P_==4],r)*bk))
    dl=STEPv*q[0]+s; at1,fall,past,E0,sc,at=np.exp(q[1]),q[2],1/(1+np.exp(-q[3])),1/(1+np.exp(-q[4])),np.exp(q[5]),q[6]; E=d.e.values-dl; S=np.zeros(len(d)); L=np.zeros(len(d))
    for p in (5,6,4): k=P_==p; S[k]=np.interp(E[k],G_e,cv[p][0]); L[k]=np.interp(E[k],G_e,cv[p][1])
    h=np.minimum(MOST,at1*np.exp(-fall*(d.t.values-1))); u=np.minimum(.95,K*E0*np.exp(-np.maximum(0,E-at)/sc)); by=np.clip(1-S+S*h*past,.003,.997); hit=np.clip(S*(h*(1-past)+(1-h)*(u+(1-u)*L)),.002,.99); rest=np.clip(1-by-hit,.002,1); w=d.w.values
    return -np.sum(w*(d.MT.values*np.log(by)+d.MH.values*np.log(hit)+(1-d.MT.values-d.MH.values)*np.log(rest)))+50*(min(0,q[2])**2+max(0,q[2]-9)**2)
B0=[.7,np.log(.066),5.5,.2,-1.4,np.log(.23),.05]; base=None; out={}
for form,kf in (('none',0),('one',0),('one',1),('man',1),('foot',1),('oneft',1),('man',3),('none',1)):
    x0=np.r_[B0 if base is None else base,[.05]*N[form] if form!='oneft' else [.05,0.] if N[form] else [],[.5]*kf]; r=None
    for _ in range(2): r=minimize(lk,x0,args=(form,kf),method='Nelder-Mead',options=dict(maxiter=5000,maxfev=5000,xatol=1e-3,fatol=.05,adaptive=True)); x0=r.x
    if base is None: base=r.x
    q=r.x; print('  %-6s K %d misfit %.1f | later %.2f | backhand s %s | no-outs times %s | at1 %.3f fall %.2f past %.2f edge %.3f'%(form,kf,r.fun,q[0],' '.join('%+.3f'%v for v in q[7:7+N[form]]),' '.join('%.2f'%np.exp(v) for v in q[7+N[form]:]),np.exp(q[1]),q[2],1/(1+np.exp(-q[3])),1/(1+np.exp(-q[4]))),flush=True)
print('no-outs among balls he had: the batter\'s seconds left after a plain throw (sprint; 1 s to get it away; 115 ft/s): logit on side, seconds to spare, that slack')
h=d[d.MT==0].copy(); v=h.v.fillna(27).clip(23,31).values; h['bk']=bk[(d.MT==0).values]; D=np.hypot(h.tx-63.6,h.ty-63.6).values; h['thr']=D; h['sl']=(90/v+1.1)-(h.t.values+1.+D/115); f1=lambda X,y,w:minimize(lambda q:np.sum(w*(np.logaddexp(0,X@q)-y*(X@q)))+.001*np.sum(q*q),np.zeros(X.shape[1])).x
for p in (5,6,4):
    z=h[h.pos==p]; w=z.w.values; y=z.MH.values.astype(float); e_=np.clip(z.e.values,-.3,1); sl=z.sl.clip(-1,2).values; one=np.ones(len(z)); n0=(z.b==0).values; o=[]; un,k=np.unique(z.id,return_inverse=True); rg=np.random.default_rng(1)
    for X in (np.c_[one,e_,e_**2,z.bk],np.c_[one,e_,e_**2,sl,sl**2,z.bk]):
        c=f1(X,y,w)[-1]; se=np.std([f1(X,y,w*np.bincount(rg.integers(0,len(un),len(un)),minlength=len(un))[k])[-1] for _ in range(20)]); o.append('odds times %.2f (%.2f to %.2f)'%(np.exp(c),np.exp(c-se),np.exp(c+se)))
    B,F=(z.own<-4).values,(z.own>4).values; g=lambda k:'throw %.0f ft, slack %.2f s, no out %.1f'%(np.average(z.thr[k],weights=w[k]),np.average(z.sl[k],weights=w[k]),100*np.average(y[k],weights=w[k])); print('  %s side alone %s | with the slack held %s | backhand: %s; forehand: %s'%(PN[p],o[0],o[1],g(B),g(F)))
