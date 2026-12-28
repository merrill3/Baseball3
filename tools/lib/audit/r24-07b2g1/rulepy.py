# 7b2g1: the direction rule in play (SWING.steer, arm r2) told in numpy, to where the ball lands: (mean over draws not taken; one draw a ball).   from rulepy import *
from lib46 import *
C=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/arms/r2.json'))['SWING.steer']; GR,AI,FL=np.array(C['ground']),np.array(C['air']),np.array(C['field'])
def land(ad,ins,la,aa,ev,bat,spd,R,lean=0.,wild=1.,seed=5,parts=False):
    r=np.random.default_rng(seed); n=len(ad); u=np.clip(la-aa,-70,70); lost=np.clip(1-ev/(1.23*bat+.2116*spd),0,.7); q=u*u/1600; soft=3*np.logaddexp(0,u/3); mid=C['A']+C['bat']*ad+C['inside']*ins-C['topped']*u-(C['under']-C['topped'])*soft+lean
    if parts: return mid
    y=mid+r.normal(0,1,n)*wild*np.exp(C['sd']+C['lost']*lost+C['turned']*q/(1+q)); Y=C['stray']; w=1/(1+np.exp(-(Y['at']+Y['turned']*np.clip(-u,0,40)/20+Y['lost']*lost))); air=1/(1+np.exp((10-la)/2)); K=(1-air)[:,None]*GR+air[:,None]*AI; i=np.clip((K<=y[:,None]).sum(1)-1,0,9); j=np.arange(n)
    p=FL[i]+9*(y-K[j,i])/(K[j,i+1]-K[j,i]); p=np.where(y<K[:,0],FL[0]+y-K[:,0],np.where(y>K[:,-1],FL[-1]+y-K[:,-1],p))+np.where(R,-.5,.5)*((1-air)*C['left'][0]+air*C['left'][1]); s=r.random(n)<w; return np.where(s,r.normal(Y['mid'],Y['sd'],n),p)
def tell(d,**k): return land(*[d[c].values for c in 'ad ins la aa ev bat_speed release_speed R'.split()],**k)
