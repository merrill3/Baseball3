# 7b2a2, Part 2 on paper: SWING.steer's ground map (and the ground's left less right) fitted again on corrected places, fair and foul low balls together, everything else held at arm g's. Fitted on 2024-25, read on 2026, told on our own balls.
#   An out's place is a cell of 15 ft, so a ball counts by the rule's mean chance over its cell, not at one point of it.   python3 fit72.py [KNOTS=9|4.5|..] [how1] [written] [OUT.json]
import jax,jax.numpy as J,json,sys; from jax.scipy.stats import norm; from scipy.optimize import minimize; jax.config.update('jax_enable_x64',True); import lib72; from lib72 import *
G=json.load(open('../r24-07b2d/arms/g.json')); C=G['SWING.steer']; F0=np.array(C['field']); KN=np.array([-90,-60,-45,-30,-20,-10,0,10,20,30,45,60,90.]); soft=lambda x:3*np.logaddexp(0,x/3)
def bell(d,lean=0.,wild=1.):   # what arm g's rule makes of the bat, before the map: middle, width, chance of a stray
    u=np.clip((d.la-d.aa).values,-70,70); lost=np.clip(1-d.ev.values/(1.23*d.bat_speed.values+.2116*d.release_speed.values),0,.7); q=u*u/1600; st=C['stray']
    return u,lost,C['A']+C['bat']*d.ad.values+C['inside']*d.ins.values-C['topped']*u-(C['under']-C['topped'])*soft(u)+lean,np.exp(C['sd']+C['lost']*lost+C['turned']*q/(1+q))*wild,1/(1+np.exp(-(st['at']+st['turned']*np.clip(-u,0,40)/20+st['lost']*lost)))
def have(d): return d.dropna(subset=['ad','aa','ins','la','ev','bat_speed','release_speed'])
R0=np.random.default_rng(8); OFF=np.array([[i,j] for i in (-5,0,5) for j in (-5,0,5)],float)
def table(y,how1=False,written=False):
    m=pd.read_pickle('/root/w/m.pkl'); f=have(m[~m.fair&(m.la<10)&m.y.isin(y)]); f=f.assign(cx=np.nan,cy=np.nan,p=0.,fair=False,w=1.,how=0); c=have(mlb(y)); c['fair']=True; c['w']=1.
    if how1:   # only plays alone on their key, weighted to stand for the rest of their kind
        t=c.how>0; g=['pos','R','hit',pd.cut(c.ev,[0,80,90,98,200],labels=False).rename('e'),pd.cut(c.la,[-91,-10,0,10],labels=False,right=False).rename('l')]; n=c[t].groupby([x if isinstance(x,str) else x[t] for x in g]).size(); k=c.assign(e=g[3],l=g[4]); n1=k[k.how==1].groupby(['pos','R','hit','e','l']).size(); r=(n/n1.values if len(n)==len(n1) else n/n1.reindex(n.index)); i=pd.MultiIndex.from_frame(k[['pos','R','hit','e','l']]); c['w']=np.where(t,r.reindex(i).values,1.); c=c[(c.how<2)]
    if written: c['cx']=np.nan
    else: pass
    c=c.assign(p=c.P if False else c.p); return pd.concat([f[['ad','aa','ins','la','ev','bat_speed','release_speed','R','fair','cx','cy','p','w','y','how']],c[['ad','aa','ins','la','ev','bat_speed','release_speed','R','fair','cx','cy','p','w','y','how']]],ignore_index=True)
def pack(d,fld):
    u,lost,mid,sd,w=bell(d); L=~d.R.values.astype(bool); s=np.where(L,1.,-1.); P=np.repeat((np.where(d.fair,d.p,0.)*s)[:,None],9,1); t=d.cx.notna().values   # foul-side directions of the pull: plus is pulled
    P[t]=(np.degrees(np.arctan2(d.cx.values[t][:,None]+OFF[:,0],d.cy.values[t][:,None]+OFF[:,1]))*s[t][:,None]); air=1/(1+np.exp((10-d.la.values)/2)); return {k:J.array(v) for k,v in dict(mid=mid,sd=sd,w=w,u=u,lost=lost,L=L*1.-.5,P=P,air=air,fair=d.fair.values.astype(float),W=d.w.values).items()}
def unpack(v,n): return v[0]+J.concatenate([J.zeros(1),J.cumsum(J.exp(v[1:n+1])*STEP)]),v[n+1],v[n+2:n+2+len(KN)],v[-1]
def back(gr,left,d,p,fld,ai):   # from the field to what the bat aimed at, and the slope there; p (n, k)
    a=d['air'][:,None]; p=p-d['L'][:,None]*((1-a)*left+a*C['left'][1]); j=J.clip(J.searchsorted(fld,p,side='right')-1,0,len(fld)-2); f=(p-fld[j])/(fld[j+1]-fld[j]); y=lambda K:K[j]+f*(K[j+1]-K[j]); r=lambda K:(K[j+1]-K[j])/(fld[j+1]-fld[j]); lo,hi=p<fld[0],p>fld[-1]
    Y=(1-a)*y(gr)+a*y(ai); S=(1-a)*r(gr)+a*r(ai); return J.where(lo,(1-a)*gr[0]+a*ai[0]+p-fld[0],J.where(hi,(1-a)*gr[-1]+a*ai[-1]+p-fld[-1],Y)),J.where(lo|hi,1.,S)
def nll(v,d,fld,ai):
    n=len(fld)-1; gr,left,k,kf=unpack(v,n); K=jax.nn.sigmoid(J.interp(d['u'],J.array(KN),k)-kf*(d['lost']-.2)*5); st=C['stray']; y,r=back(gr,left,d,d['P'],fld,ai); m,s,w=(d[x][:,None] for x in ('mid','sd','w'))
    f=((1-w)*norm.pdf(y,m,s)*r+w*norm.pdf(d['P'],st['mid'],st['sd'])).mean(1); e=J.ones_like(m); hi=back(gr,left,d,45*e,fld,ai)[0]; lo=back(gr,left,d,-45*e,fld,ai)[0]; In=((1-w)*(norm.cdf((hi-m)/s)-norm.cdf((lo-m)/s))+w*(norm.cdf((45-st['mid'])/st['sd'])-norm.cdf((-45-st['mid'])/st['sd'])))[:,0]
    return -(d['W']*J.where(d['fair']>0,J.log(K*f+1e-9),J.log(1-K*In+1e-9))).sum()/d['W'].sum()+1e-4*((v[2:n+1]-v[1:n])**2).sum()
def fit(d,fld,free=None):
    global STEP; STEP=J.array(np.diff(fld)); ai=J.array(np.interp(fld,F0,C['air'])); gr0=np.interp(fld,F0,C['ground']); v0=np.r_[gr0[0],np.log(np.diff(gr0)/np.diff(fld)),C['left'][0],np.full(len(KN),1.5),0.]; D=pack(d,fld); fl=J.array(fld); g=jax.jit(jax.value_and_grad(lambda v:nll(v,D,fl,ai))); n=len(fld)-1; mask=np.ones(len(v0)); 
    if free=='hold': mask[:n+2]=0
    r=minimize(lambda v:(lambda a:(float(a[0]),np.asarray(a[1])*mask))(g(J.array(v))),v0,jac=True,method='L-BFGS-B',options=dict(maxiter=400)); gr,left,k,kf=unpack(r.x,n); return dict(field=list(map(float,fld)),ground=np.asarray(gr).round(3).tolist(),left=float(left),k=np.asarray(k).tolist(),kf=float(kf),loss=float(r.fun),v=r.x.tolist())
def draw(X,d,seed=1,rep=3,lean=0.,wild=1.,front=True):   # the rule told ball by ball: directions to the pull side, the weight a ball has of staying in front
    r=np.random.default_rng(seed); u,lost,mid,sd,w=bell(d,lean,wild); fld=np.array(X['field']); gr=np.array(X['ground']); ai=np.interp(fld,F0,C['air']); a=(1/(1+np.exp((10-d.la.values)/2))); o=[]; n=len(d); L=~d.R.values.astype(bool)
    for _ in range(rep):
        y=mid+sd*r.normal(size=n); K=(1-a)[:,None]*gr+a[:,None]*ai; i=np.clip((K<=y[:,None]).sum(1)-1,0,len(fld)-2); j=np.arange(n); p=fld[i]+(y-K[j,i])/(K[j,i+1]-K[j,i])*(fld[i+1]-fld[i]); p=np.where(y<K[:,0],fld[0]+y-K[:,0],np.where(y>K[:,-1],fld[-1]+y-K[:,-1],p))+np.where(L,.5,-.5)*((1-a)*X['left']+a*C['left'][1]); o.append(np.where(r.random(n)<w,C['stray']['mid']+C['stray']['sd']*r.normal(size=n),p))
    wt=1/(1+np.exp(-(np.interp(u,KN,X['k'])-X['kf']*(lost-.2)*5))) if front else np.ones(n); return np.array(o),wt
_m=None
def onto(P,L,seed=2):   # told directions put on MLB's grid: at each direction (3 degrees) as many as MLB's infielders have, at their distance
    global _m
    if _m is None: _m=mlb(); _m['b']=np.clip(((_m.q+48)//3).astype(int),0,31)
    r=np.random.default_rng(seed); s=np.where(L,1,-1); raw=P*s; out=raw.copy(); b=np.clip(((raw+48)//3).astype(int),0,31)
    for side in (True,False):
        M=_m[_m.R!=side]
        for k in range(32):
            i=np.flatnonzero((L==side)&(b==k)); q=M[M.b==k]
            if len(i)==0 or len(q)==0: continue
            t=q.iloc[r.integers(0,len(q),len(i))]; h=t.cx.notna().values; d=np.hypot(t.cx.values,t.cy.values); x,y=d*np.sin(np.radians(raw[i])),d*np.cos(np.radians(raw[i])); x=GX(np.nan_to_num(x))+r.uniform(-7.5,7.5,len(i)); y=GY(np.nan_to_num(y,nan=100.))+r.uniform(-7.5,7.5,len(i)); out[i]=np.where(h,np.degrees(np.arctan2(x,y)),raw[i])
    return out*s
def tell(X,d,**k):   # (directions on the grid, weight, right-hander, ev, la) of the fair ones
    P,w=draw(X,d,**k); n=P.shape[0]; L=np.tile(~d.R.values.astype(bool),n); p=P.ravel(); W=np.tile(w,n); f=np.abs(p)<45; ev,la=np.tile(d.ev.values,n),np.tile(d.la.values,n); inn=(W[f].sum())/W.sum(); return onto(p[f],L[f]),W[f],~L[f],ev[f],la[f],inn
CELL=[('all',lambda e,l:l<99)]+[('%d to %d'%e,lambda e_,l,e=e:(e_>=e[0])&(e_<e[1])) for e in EV]+[('la %d to %d'%l,lambda e_,l_,l=l:(l_>=l[0])&(l_<l[1])) for l in LA]
def wrong(told,q):   # the wrong place by side and cell, told against seen
    p,W,R,ev,la,_=told; o=[]
    for r in (True,False):
        for n,f in CELL: i=(R==r)&f(ev,la); s=S(q,r); s=s[f(s.ev,s.la)]; o.append(tv(H(p[i],W[i]),H(s.Q)))
    return np.array(o)
def steps(told,q):
    p,W,R,_,_,_=told; return [1000*(lambda h:h/h.sum())(H(p[R==r],W[R==r])) for r in (True,False)],[1000*H(S(q,r).Q)/len(S(q,r)) for r in (True,False)]
def show(t,told,q,full=True):
    w=wrong(told,q); print('%-34s right %s | left %s | off by more than 12: '%(t,T(w[:8],'%4.1f'),T(w[8:],'%4.1f'))+'%d R %d L of 16'%tuple((np.abs(a-b)>12).sum() for a,b in zip(*steps(told,q))),flush=True)
    if full:
        a,b=steps(told,q)
        for r,x,y in zip(('right','left'),a,b): print('      %-5s seen %s\n            told %s\n            off  %s'%(r,T(y),T(x),T(x-y,'%+4.0f')))
def balls(arm,SE):   # our own low balls as the rule meets them: every one that wasn't glanced away
    r=[]
    for s in SE:
        f='/root/w/r2/%s-%s'%(arm,s); d=pd.DataFrame(np.fromfile(f+'.f32','f4').reshape(-1,34)[:,[0,2,3,5,9,8,14,15,30,7]].astype('f8'),columns='R ad ins aa release_speed bat_speed r p la ev'.split()); e=np.fromfile(f+'.dir','f4').reshape(-1,10).astype('f8'); d['lean'],d['wild'],d['meant']=e[:,0],e[:,1],e[:,6]; r.append(d)
    d=pd.concat(r,ignore_index=True); d['R']=d.R==1; return d[(d.meant>-900)&(d.la<10)].reset_index(drop=True)
if __name__=='__main__':
    A=sys.argv[1:]; kn=float(next((a[6:] for a in A if a[:6]=='KNOTS='),9)); fld=np.arange(-45,45.1,kn); how1,wr='how1' in A,'written' in A; out=next((a for a in A if a.endswith('.json')),'/root/w/fit.json'); D=table((2024,2025),how1,wr); print('low balls touched %d, fair %d'%(len(D),D.fair.sum()),flush=True)
    X0=fit(D,F0,'hold'); X=fit(D,fld); json.dump(dict(new=X,old=X0),open(out,'w')); print('loss: arm g\'s map %.5f, fitted %.5f'%(X0['loss'],X['loss'])); print('field ',T(X['field'],'%6.1f')); print('ground',T(X['ground'],'%6.2f'),'| left %.2f (g 5.31)'%X['left']); print('was   ',T(np.interp(fld,F0,C['ground']),'%6.2f')); print('front ',T(1/(1+np.exp(-np.array(X['k']))),'%.2f'))
    E=table((2026,)); m,m6=mlb(),mlb((2026,)); o=balls('g',(104,105,106,107)); n=['all']+['%d'%e[0] for e in EV]+['la%d'%l[0] for l in LA]; print('columns:',n)
    for t,x in (('arm g\'s map',X0),('fitted',X)): show('MLB\'s swings 24-25, '+t,tell(x,D),m,t=='fitted'); show('MLB\'s swings 26, '+t,tell(x,E),m6,t=='fitted')
    for t,x in (('arm g\'s map',X0),('fitted',X)): z=tell(x,o,lean=o.lean.values,wild=o.wild.values,front=False); show('our balls, '+t,z,m); print('      inside the lines, of balls not glanced: %.3f (played %.3f)'%(z[5],(o.r==2).mean()))
