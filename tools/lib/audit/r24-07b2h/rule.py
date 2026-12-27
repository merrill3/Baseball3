# 7b2h: is the rule's air map itself off, or our bats? The rule told on MLB's own swings (balls above 10 degrees that stayed fair), by six steps, side and speed; then the map fitted again on them.   python3 rule.py [fit]
from told import *; from scipy.optimize import minimize; from scipy.stats import norm
C=ARM['SWING.steer']; F0=np.array(C['field']); soft=lambda x:3*np.logaddexp(0,x/3)
def swings(y):
    b=pd.read_pickle('/root/w/h.pkl'); b=b[b.y.isin(y)&(b.la>=10)&b.p.notna()].dropna(subset=['ad','aa','ins','la','ev','bat_speed','release_speed']); return b[b.p.abs()<=45].reset_index(drop=True)
def bell(d):
    u=np.clip((d.la-d.aa).values,-70,70); lost=np.clip(1-d.ev.values/(1.23*d.bat_speed.values+.2116*d.release_speed.values),0,.7); q=u*u/1600; st=C['stray']
    return C['A']+C['bat']*d.ad.values+C['inside']*d.ins.values-C['topped']*u-(C['under']-C['topped'])*soft(u),np.exp(C['sd']+C['lost']*lost+C['turned']*q/(1+q)),1/(1+np.exp(-(st['at']+st['turned']*np.clip(-u,0,40)/20+st['lost']*lost)))
def K_(d,air): a=1/(1+np.exp((10-d.la.values)/2)); return (1-a)[:,None]*np.array(C['ground'])+a[:,None]*air,np.where(d.R,-.5,.5)*((1-a)*C['left'][0]+a*C['left'][1])
def back(K,x):   # field to what the bat aimed at, and the slope
    j=np.clip(np.searchsorted(F0,x,side='right')-1,0,9); i=np.arange(len(x)); s=(K[i,j+1]-K[i,j])/9.; y=K[i,j]+(x-F0[j])*s; lo,hi=x<F0[0],x>F0[-1]; return np.where(lo,K[:,0]+x-F0[0],np.where(hi,K[:,-1]+x-F0[-1],y)),np.where(lo|hi,1.,s)
def nll(air,d,B_,ends=True):
    m,s,w=B_; K,l=K_(d,air); st=C['stray']; p=d.p.values; y,r=back(K,p-l); f=(1-w)*norm.pdf(y,m,s)*r+w*norm.pdf(p,st['mid'],st['sd']); hi,lo=back(K,45-l)[0],back(K,-45-l)[0]; In=(1-w)*(norm.cdf((hi-m)/s)-norm.cdf((lo-m)/s))+w*(norm.cdf((45-st['mid'])/st['sd'])-norm.cdf((-45-st['mid'])/st['sd'])); return -np.log(np.maximum(f,1e-12)/np.maximum(In,1e-6)).mean()
def tell(d,air,rep=4,seed=1):   # the share of each step, fair balls only, each swing counting once
    g=np.random.default_rng(seed); m,s,w=bell(d); K,l=K_(d,air); H=np.zeros((len(d),6)); n=len(d); i=np.arange(n)
    for _ in range(rep*4):
        y=m+s*g.normal(size=n); j=np.clip((K<=y[:,None]).sum(1)-1,0,9); p=F0[j]+(y-K[i,j])/(K[i,j+1]-K[i,j])*9; p=np.where(y<K[:,0],F0[0]+y-K[:,0],np.where(y>K[:,-1],F0[-1]+y-K[:,-1],p))+l; p=np.where(g.random(n)<w,C['stray']['mid']+C['stray']['sd']*g.normal(size=n),p); k=np.abs(p)<=45; H[i[k],np.digitize(p[k],np.arange(-45,46,15.)[1:-1])]+=1
    return H/np.maximum(H.sum(1,keepdims=True),1)
def show(n,d,air):
    H=tell(d,air)
    for t,k in (('all',d.ev>0),('right',d.R),('left',~d.R),('under 80',d.ev<80),('80 to 95',d.ev.between(80,94.99)),('95 up',d.ev>=95)): a,b=H[k.values].sum(0),hist(d.p[k]); print('%-16s %-9s told'%(n,t),T3(100*a/a.sum(),1),'| MLB',T3(100*b/b.sum(),1),'| wrong %.1f'%tv(a,b))
if __name__=='__main__':
    A,E=swings((2024,2025)),swings((2026,)); a0=np.array(C['air'],float); show('24-25 as is',A,a0); show('26 as is',E,a0)
    if 'fit' in sys.argv:
        q=A.sample(40000,random_state=1).reset_index(drop=True); B_=bell(q); z0=np.r_[a0[0],np.log(np.diff(a0))]; un=lambda z:z[0]+np.r_[0,np.cumsum(np.exp(z[1:]))]; r=minimize(lambda z:nll(un(z),q,B_)+2e-3*((z-z0)[1:]**2).sum(),z0,method='L-BFGS-B',options=dict(maxiter=40)); a=un(r.x); print('air was',T3(a0,2),'\nair now',T3(a,2),'| loss %.4f to %.4f'%(nll(a0,q,B_),nll(a,q,B_))); json.dump(a.round(2).tolist(),open('/root/w/air.json','w')); show('24-25 fitted',A,a); show('26 fitted',E,a)
