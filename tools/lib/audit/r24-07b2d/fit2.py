# The flight refitted on marks the fence can't bias: how many balls land past a line beyond the fences (cells of direction, launch, speed) and the low quantiles of the rest; today's time in the air by launch and the bend held.   FJ=out.json python3 fit2.py NAME=free,..[;key:val] ..
from lib7d import *; from scipy.optimize import least_squares; from fit import SC,bend
SC.update(dragSd=.008,sd=1.,dl=.3); DD=[-45,-30,-15,0,15,30,45.01]; X0=np.array([365,395,418,418,395,370.]); LL=[14,18,22,26,31,36,42,50]; VV=[88,95,100,104,108,125]
def cells(d,D): return D*100+np.digitize(d.la,LL)*10+np.digitize(d.ev,VV)
def load(Y): d,N=mlb(Y,la=(14.5,49.5),ev=88); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>120)&(d.p.abs()<45)].reset_index(drop=True); return aim(d)
class Mk:
    def __init__(s,d,R=2):
        s.d=d; s.R=R; s.D=pd.cut(d.p,DD,labels=False,right=False).values; c=cells(d,s.D); s.code,s.u=pd.factorize(c); s.n=np.bincount(s.code); s.Z=[draws(len(d),50+i) for i in range(R)]; y=d.dist.values; s.x0=X0[s.D]; s.out=d.out.values>0; s.y=y
        s.sh=s.agg(1/(1+np.exp(-(y-s.x0)/4))); s.use=(s.sh>.02)&(s.sh<.98)&(s.n>=40); s.lb=pd.factorize(np.digitize(d.la,LL))[0]
        s.sl=pd.Series(s.code); s.lo=s.x0-22; s.k=np.clip((s.lo-y)/40,0,1); s.my=s.agg(np.minimum(y,s.lo)); s.s=d.s0.values.copy(); s.t0=None; s.t0=s.sim(Q0)[2]; s.s=d.s0.values.copy()
        s.sdl=np.sqrt(np.maximum(1,s.agg((np.minimum(y,s.lo)-s.my[s.code])**2))); s.ul=(s.n>=40)&(s.sdl>4)
    def agg(s,v): return np.bincount(s.code,np.nan_to_num(v))/s.n
    def sim(s,q):
        x=s.d.copy(); x['s0']=s.s; a=b=t=0; 
        for Z in s.Z: o=fly(x,q,far=True,Z=Z); r=np.where(s.out,o.r5,o.r); r=np.nan_to_num(r,nan=100.); a=a+s.agg(1/(1+np.exp(-(r-s.x0)/4)))/s.R; b=b+s.agg(np.minimum(r,s.lo))/s.R; t=t+np.bincount(s.lb,np.nan_to_num(o.t5.values))/np.bincount(s.lb)/s.R
        s.nx=s.s+.8*np.nan_to_num(s.d.p.values-o.dir5.values); return a,b,t
    def res(s,q,TW=float(os.environ.get("TW",.012))):   # shares past the line, in standard errors (with a floor); the mean of what falls short of it (each ball counted no farther than 22 ft before the line), ft
        a,b,t=s.sim(q); f=np.maximum(.012,np.sqrt(s.sh*(1-s.sh)/s.n)); return np.r_[((a-s.sh)/f)[s.use],((b-s.my)/np.sqrt(1.2**2+s.sdl**2/s.n))[s.ul],(t-s.t0)/TW,(bend(q)-6.82)/.15]
def fit(n,free,fix,M,nf=5):
    q0=dict(Q0,**fix); mk=lambda x:dict(q0,**{k:q0[k]+(v-5)*SC[k] for k,v in zip(free,x)}); x=np.full(len(free),5.); M.s=M.d.s0.values.copy()
    for it in range(2): s_=least_squares(lambda x:M.res(mk(x)),x,diff_step=.04,max_nfev=nf); x=s_.x; M.res(mk(x)); M.s=M.nx
    return mk(x),(M.res(mk(x))**2).sum()
if __name__=='__main__':
    M=Mk(load((2024,2025))); V=Mk(load((2026,))); f_=os.environ['FJ']; J=json.load(open(f_)) if os.path.exists(f_) else {}; print('today: misfit %.0f on %d marks; 2026 %.0f on %d'%((M.res(Q0)**2).sum(),len(M.res(Q0)),(V.res(Q0)**2).sum(),len(V.res(Q0))),flush=True)
    for a in sys.argv[1:]:
        n,r=a.split('=',1); p=r.split(';'); fix={k:float(v) for k,v in (z.split(':') for z in p[1:])}; free=p[0].split(','); q,c=fit(n,free,fix,M); V.s=V.d.s0.values.copy(); V.res(q); V.s=V.nx; J[n]=q; json.dump(J,open(f_,'w')); print('%-10s misfit %.0f | 2026 unseen %.0f |'%(n,c,(V.res(q)**2).sum()),' '.join('%s %.4g'%(k,q[k]) for k in dict.fromkeys(free+list(fix))),'| time by launch',(M.sim(q)[2]-M.t0).round(3).tolist(),flush=True)
