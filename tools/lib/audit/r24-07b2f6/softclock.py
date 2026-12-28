# 7b2f6 (567), B: is it the ball? How many seconds sooner (minus) or later (plus) than g4's clock the real ball comes, by exit speed and launch, read from who lets it through: one curve for third, short and second of the share that gets by, on the ball's seconds to his line and the feet to his side, set on balls at 85 mph up (all launches above -30), then each softer or steeper cell's shift along the seconds. Our own field read the same way is the control (true answer 0): the last column is MLB's shift less ours.   python3 -W ignore softclock.py ARM-3 [YEARS=2026] [BOOT=20]
from lib66 import *; from scipy.optimize import minimize
NB=int(next((a[5:] for a in sys.argv if a[:5]=='BOOT='),0))
C=((50,65,-91,-30),(65,75,-91,-30),(75,85,-91,-30),(85,130,-91,-30),(50,65,-30,-10),(65,75,-30,-10),(75,85,-30,-10),(50,65,-10,10),(65,75,-10,10),(75,85,-10,10),(85,95,-30,-15),(95,130,-30,-15),(85,95,-15,-5),(95,130,-15,-5),(85,95,-5,10),(95,130,-5,10))
def prep(d): d=d[(d.pos>=4)&(d.ev>=50)&(d.tline<3.2)&(d.w>0)]; return dict(t=d.tline.values,f=d.feet.values,p=d.pos.values.astype(int),y=d.thru.values*1.,w=d.w.values,ev=d.ev.values,la=d.la.values)
# feet he covers in t seconds: his own a + b t each way and position; the share by is a bell's edge there, and a small loss close by falling with time
def pr(x,z,s=0.):
    t=z['t']+s; i=z['p']-4; r=(z['f']>0).astype(int); reachf=x[i*2+r]+x[6]*(t-1.3)+x[7]*(t-1.3)**2; e=np.exp(x[8]); q=np.clip(np.exp(x[9]+x[10]*(t-1.3)),0,.6); u=1/(1+np.exp(-(np.abs(z['f'])-reachf)/e)); return np.clip(q+(1-q)*u,1e-5,1-1e-5)
def L(x,z,s=0.): p=pr(x,z,s); return -(z['w']*(z['y']*np.log(p)+(1-z['y'])*np.log(1-p))).sum()/z['w'].sum()
sub=lambda z,k:{a:v[k] for a,v in z.items()}
def run(z):
    x=minimize(L,[25]*6+[30,0,1.6,-2.5,-3],args=(sub(z,(z['ev']>=85)&(z['la']>=-30)),),method='L-BFGS-B',options=dict(maxiter=500)).x; r=[]
    for a,b,c,e in C:
        q=sub(z,(z['ev']>=a)&(z['ev']<b)&(z['la']>=c)&(z['la']<e)); g=np.arange(-1.2,1.21,.02); v=[L(x,q,s) for s in g]; r.append(-g[int(np.argmin(v))] if q['y'].sum()>=15 else np.nan)   # the curve must be read at t+s: the ball comes -s ... seconds later than the clock says when s<0
    return np.array(r),x
if __name__=='__main__':
    zm,zo=prep(mlbplays()),prep(ourplays(ARM[0])); a,xa=run(zm); o,xo=run(zo); e=0*a
    if NB:
        r=np.random.default_rng(1); N=len(zm['y']); B=[run(sub(zm,r.integers(0,N,N)))[0] for _ in range(NB)]; e=np.nanstd(B,0)
    print(YR,'the feet covered at 1.3 s, 2B 3B SS toward third, first: MLB',f5(xa[:6]),'ours',f5(xo[:6]),'| feet a second more: MLB %.0f ours %.0f'%(xa[6],xo[6]))
    for c,u,v,s in zip(C,a,o,e):
        k=lambda z:(z['ev']>=c[0])&(z['ev']<c[1])&(z['la']>=c[2])&(z['la']<c[3]); n=int(zm['y'][k(zm)].sum()); print('%3d to %3d mph, %3d to %3d: through of 100 MLB %5.1f ours %5.1f (MLB plays %d) | more time than the clock says, s (plus = the ball comes later): MLB %+.2f ours %+.2f | MLB less ours %+.2f (+- %.2f)'%(*c,100*np.average(zm['y'][k(zm)],weights=zm['w'][k(zm)]),100*zo['y'][k(zo)].mean(),n,-u,-v,v-u,s))
