# The flight refitted on MLB's distances, ball by ball (medians, so the fence can't bias it), holding today's time in the air and the bend.   python3 fit.py NAME=free,free[;key=val..] ..   -> out/fit.json
from lib7d import *; from scipy.optimize import least_squares
SC=dict(drag=.0001,lift=.0002,W=6,u0=3,at=3,k=.1,a=.2,sat=.2,m=.4,bdrag=.15,sl=.2,hk=.2,df=.1,pw=.05,ap=.2,cv=2,ls=.05)
def load(Y,n=30000,seed=1):
    d,N=mlb(Y,la=(10,60),ev=75); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>120)&(d.p.abs()<=46)]; w=np.where(d.la.between(18,42)&(d.ev>=94),3.,1.); d=d[np.random.default_rng(seed).random(len(d))<w/3*min(1,n/(w.sum()/3))].reset_index(drop=True); return aim(d)
def med(d,q,Z,s=None): x=d.copy(); x['s0']=d.s0 if s is None else s; o=fly(x,q,far=True,Z=Z); s2=x.s0+.8*np.nan_to_num(d.p.values-o.dir5.fillna(o.dir).values); return np.where(d.out>0,o.r5,o.r),np.where(d.out>0,o.t5,o.t),s2
BD=pd.DataFrame(dict(ev=[105.],la=[20.],p=[0.],s0=[0.],aa=[9.],L=[1.]))
def bend(q): return -fly(BD,q,far=True).dir[0]
def fit(name,free,fix,d,TW=1.,verbose=1):
    n=len(d); Z=draws(n,11); q0=dict(Q0,**fix); r0,t0,_=med(d,Q0,Z); cell=pd.factorize(np.floor(d.la/5))[0]; nc=np.bincount(cell); st={'s':d.s0.values.copy()}; B0=bend(Q0); y=d.dist.values
    def f(x):
        q=dict(q0,**{k:q0[k]+v*SC[k] for k,v in zip(free,x-5)}); r,t,s2=med(d,q,Z,st['s']); st['n']=s2; e=np.clip(np.nan_to_num(r-y),-60,60); u=np.sign(e)*np.sqrt(2*(np.sqrt(1+(e/3)**2)-1))  # soft absolute error
        return np.r_[u,TW*np.sqrt(n)*np.bincount(cell,np.nan_to_num(t-t0))/nc/.03*np.sqrt(nc/n)*1.,np.sqrt(n)*(bend(q)-B0)/.5*.3]
    x=5+np.zeros(len(free))
    for it in range(3): s=least_squares(f,x,diff_step=.03,max_nfev=int(os.environ.get("NF",10)),method='trf',x_scale=1.); x=s.x; f(x); st['s']=st['n']
    q=dict(q0,**{k:q0[k]+v*SC[k] for k,v in zip(free,x-5)}); v_=f(x); print('   dist part %.0f, time part %.0f, bend part %.0f'%tuple(.5*(p**2).sum() for p in (v_[:n],v_[n:-1],v_[-1:]))); print('%-14s cost %.1f (today %.1f) |'%(name,s.cost,.5*(f(np.array([5+(Q0[k]-q0[k])/SC[k] for k in free]))**2).sum() if not fix else np.nan),' '.join('%s %.5g'%(k,q[k]) for k in dict.fromkeys(list(free)+list(fix))),'| bend %.2f'%bend(q),flush=True); return q
if __name__=='__main__':
    d=load((2024,2025)); f_=os.environ.get('FJ','out/fit.json'); J=json.load(open(f_)) if os.path.exists(f_) else {}
    for a in sys.argv[1:]:
        n,r=a.split('='  ,1); p=r.split(';'); fix={k:float(v) for k,v in (z.split(':') for z in p[1:])}; J[n]=fit(n,p[0].split(','),fix,d); json.dump(J,open(f_,'w'),indent=1)
