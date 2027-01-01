# 7b2q11 part 3: the race on the force, x = 90 ft at the runner's sprint speed less the ball's time to the hands less the throw's flight; the reader of J (hand to release less the runner's head start).   python3 -I -W ignore race738.py ctl|mlb
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib738 import *
from scipy.optimize import minimize; from scipy.special import ndtr; from multiprocessing import Pool
ARM=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2pt1/arms/joined.json'
def btime(ev,la,dr,r,tag):
    f='/root/w/bt-%s'%tag; np.column_stack([ev,la,dr,r]).astype('f4').tofile(f+'.in'); subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/ball738.js','/root/w/c738',ARM,f+'.in',f+'.out'],check=True); return np.fromfile(f+'.out','f4').astype(float)
def blur():
    l=pd.read_pickle('/root/w/lowc640.pkl'); l=l[(l.how==1)&(l.hit==0)]; return [max(0,((np.percentile(z,84)-np.percentile(z,16))/2)**2-4.33**2)**.5 for a,b in (('wx','cx'),('wy','cy')) for z in [l[a]-l[b]]]
def flight(J): d=J[J.car==0]; r=np.hypot(d.px,d.py); return ((d.fl-.05)/r).groupby(d.pos).median()
def xo(d,K,bl,seed=3):
    """our plays seen as Savant shows MLB's: true race m, the reader's x, true J"""
    d=d[(np.hypot(d.px,d.py)>=25)].copy(); n=len(d); g=np.random.default_rng(seed); inf=d.pos.between(3,6).values; j=lambda:g.uniform(-7.5,7.5,n)
    x=np.where(inf,np.round(d.px/15)*15+j(),d.px+g.normal(0,bl[0],n)); y=np.where(inf,np.round((d.py-.5)/15)*15+.5+j(),d.py+g.normal(0,bl[1],n)); r=np.hypot(x,y); v=d.v3+g.normal(0,.3,n)
    d['bt']=btime(d.ev,d.la.round(),np.degrees(np.arctan2(x,y)),r,'o'); d['x_']=90/v-d.bt-(.05+r*d.pos.map(K)); d['m']=d.rt-d.tB; d['J']=(d.tB-d['T0']-d.fl)-(90/d.v3-d.rt); d['r']=r; return d[d.bt>0]
def xm(d,K):
    l=pd.read_pickle('/root/w/lowc640.pkl').drop_duplicates('ab').set_index('ab'); d=d.copy(); ab=d.game_pk*1000+d.at_bat_number; g=np.random.default_rng(4); n=len(d); k=ab.map(l.how).fillna(0).values>0
    x=np.where(k,ab.map(l.cx)+g.uniform(-7.5,7.5,n),(d.hc_x-126)*2.375); y=np.where(k,ab.map(l.cy)+g.uniform(-7.5,7.5,n),(205-d.hc_y)*2.375); r=np.hypot(x,y); d['r']=r; ok=(r>=25)&(d.v3.notna()&d.ev.notna()).values&np.isfinite(r); d=d[ok].copy(); d['bt']=btime(d.ev,d.la,np.degrees(np.arctan2(x,y))[ok],d.r,'m'); d['x_']=90/d.v3-d.bt-(.05+d.r*d.pos.map(K)); return d[d.bt>0]
Z,W=np.polynomial.hermite_e.hermegauss(15); W=W/W.sum()
def probs(p,x,F,s):
    J,a,lw,lf,c0,co,cc,cb,cx=p; w=np.exp(lw); f=1/(1+np.exp(-lf)); cap=1/(1+np.exp(-(c0+co*F[:,0]+cc*F[:,1]+cb*F[:,2]+cx*(x-1)))); M=(x-J)[:,None]+s*Z; th=ndtr((M-a)/w); t=cap*(th@W); return t,cap*((th*ndtr(M/.12)*(1-f))@W)
def fit(a):
    x,F,k,s=a   # k 0 not thrown, 1 thrown and safe, 2 out
    def L(p): t,o=probs(p,x,F,s); q=np.where(k==2,o,np.where(k==1,t-o,1-t)); return -np.log(np.clip(q,1e-9,1)).sum()+(((p[4:]-0)/3)**2).sum()/2+((p[2]+1.5)/1)**2/2+((p[3]+3)/1.5)**2/2+(p[1]/2)**2/2
    b=None
    for j0,a0 in ((.2,.1),(.0,.5)):
        r=minimize(L,[j0,a0,-1.5,-3,0,0,0,0,0],method='BFGS',options=dict(maxiter=150,gtol=.02))
        if b is None or r.fun<b.fun: b=r
    H=b.hess_inv; e=lambda v:float(np.sqrt(max(0,v@H@v))); u=np.eye(9); return b.x[0],e(u[0]),b.x[1],e(u[1]),b.x[0]+b.x[1],e(u[0]+u[1]),np.exp(b.x[2]),1/(1+np.exp(-b.x[3]))
feat=lambda d:np.column_stack([d.outs,d.pos.isin((3,5)),d.pos<3]).astype(float)
def plant(x,F,s,J,a,w,f,seed):
    g=np.random.default_rng(seed); M=x-J+g.normal(0,s,len(x)); cap=1/(1+np.exp(-(1.2-.9*F[:,1]*0-1.2*F[:,0]+.8*F[:,1]+.8*F[:,2]-.5*(x-1)))); t=(g.random(len(x))<cap)&(M+g.normal(0,w,len(x))>a); o=t&(g.random(len(x))<ndtr(M/.12)*(1-f)); return np.where(o,2,np.where(t,1,0))
def show(n,v): print('  %-46s J %+.2f (%.2f)  ask %+.2f (%.2f)  J + ask %+.2f (%.2f)  misjudging %.2f  flat fail %.2f'%((n,)+tuple(v)),flush=True)
if __name__=='__main__':
    J0=ours('joined'); K=flight(J0); bl=blur(); L=J0[(J0.occ==7)&(J0.lost==0)]; A=xo(L,K,bl); O=ours('off'); B=xo(O[(O.occ==7)&(O.lost==0)],K,bl); dv=(A.x_-A.J-A.m); s=float((np.percentile(dv,84)-np.percentile(dv,16))/2); s=(s*s+((np.percentile(A.J,84)-np.percentile(A.J,16))/2)**2)**.5
    M=xm(mlb().query('occ==7'),K); print('our plays %d; the ball\'s time by this roll less the true time, 10 50 90: %s s; blur of x with J\'s own spread %.2f; written place off by %s ft'%(len(A),np.round(np.percentile(A.bt-A['T0'],[10,50,90]),2),s,np.round(bl,1))); print('true J, 10 50 90: joined %s, off %s'%tuple(np.round(np.percentile(d.J,[10,50,90]),2) for d in (A,B)),'| MLB plays with a race',len(M),'of 1527; x 10 50 90: MLB %s ours %s'%tuple(np.round(np.percentile(d.x_,[10,50,90]),2) for d in (M,A)))
    if sys.argv[1]=='ctl':
        x,F=M.x_.values,feat(M); P=[(J,a,w) for J in (0,.3) for a in (0,.3,.6) for w in (.1,.3)]; N=4; T=[(x,F,plant(x,F,s,J,a,w,.03,100*i+r),s) for i,(J,a,w) in enumerate(P) for r in range(N)]
        kk=lambda d:np.where(d.hout,2,np.where(d.ch==4,1,0)); T+=[(d.x_.values,feat(d),kk(d),s) for d in (A,B)]
        with Pool(4) as p: R=p.map(fit,T,chunksize=1)
        print('MLB\'s own races, planted outcomes (4 each): planted J, ask, misjudging | read back, mean (spread of one)'); okJ=okS=True
        for i,(J,a,w) in enumerate(P):
            z=np.array(R[N*i:N*i+N]); mj,ms=z[:,0].mean(),z[:,4].mean(); sj,ss=z[:,0].std(ddof=1),z[:,4].std(ddof=1); g1=abs(mj-J)<=.1 and sj<.15; g2=abs(ms-J-a)<=.1 and ss<.15; okJ&=g1; okS&=g2; print('  J %.1f ask %.1f w %.1f | J %+.2f (%.2f) %s | J + ask %+.2f for %.1f (%.2f) %s'%(J,a,w,mj,sj,'ok' if g1 else 'MISS',ms,J+a,ss,'ok' if g2 else 'MISS'))
        show('our plays, joined (true J above, ask .6 give .6)',R[-2]); show('our plays, off (true J above, ask .12)',R[-1]); print('passes on the plants: J alone',okJ,'| J + ask',okS)
