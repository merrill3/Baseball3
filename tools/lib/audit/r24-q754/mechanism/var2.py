import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
from scipy.optimize import brentq
import sim
print('MLB target                                     slope/mph same pitch: miss +1.27 foul -2.30 fair +1.03 | heart -6,0,+6: miss  9.2   ..  17.0  foul 61.9   ..  32.4  fair 28.9   ..  50.7')
pm0,pfo0,pf0,x0,pk0=outcome(); report('ours, port',pm0,pfo0,pf0)
# H2 without a floor: push on the swing's own effort, overall fastball misses held (sensitivity to the reach's best value R0)
O_at=O['at']; near0=np.abs(d['tm']-O_at)<1.0
def mkR0(pct):
    R0=np.zeros(N)
    for ty in range(3): j=(t_==ty); R0[j]=np.percentile(d['reach'][j&near0],pct)
    return np.maximum(R0,d['reach'])
def reach_push(pnew,R0,scale=1.0):
    with np.errstate(all='ignore'): return np.where(fb,R0*(np.minimum(1,d['reach']/R0))**(np.exp(scale*U['late'][0]*pnew-U['late'][0]*d['push'])),d['reach'])
def h2(pct,fl=-99,sc=1.0):
    R0=mkR0(pct); fn=lambda c: np.clip(E*SW['batSd']*z+c,fl,U['top'])
    c=brentq(lambda c: outcome(reach=reach_push(fn(c),R0,sc))[0][fb].mean()-pm0[fb].mean(),-12,14,xtol=.01); return reach_push(fn(c),R0,sc),c
for pct in (50,90,99):
    for fl in (-99,-6,-4,-2):
        rr,c=h2(pct,fl); report('H2 own effort, floor %d, R0 at p%d (c %+.1f)'%(fl,pct,c),*outcome(reach=rr)[:3])
RH,_=h2(99)
# the bell's middle tied to the swing's own speed: inches toward center a unit of z
def mid(c,reach=None,gsh=None,K=None):
    sim.more=more+c*z-0.0; o=outcome(reach=reach,gshift=gsh,K=K); sim.more=more; return o
import lib
def outcome2(c,reach=None,gsh=None,K=None,smul=1.0):
    reach_=d['reach'] if reach is None else reach
    miss=(np.abs(d['tm'])>SW['missMs'])|(np.abs(d['woff'])>reach_)
    x,q=place(d['woff'],d['mean'],d['wide'],reach_,more+c*z,wider,d['usual'],aim,d['lk'],d['csd'],smul)
    pk=keep(x,K)
    if gsh is not None: pk=1/(1+np.exp(-(np.log(pk/(1-pk))+gsh)))
    pf=np.where(miss,0,pk*pfair(d['dep'],x)); pm=miss*1.
    return pm,1-pm-pf,pf,x,pk
for c in (.3,.6,.9,1.2): report('middle tied: %.1f in toward center a unit z'%c,*outcome2(c)[:3])
for c in (.6,.9,1.2): report('H2 no floor + middle %.1f in a unit z'%c,*outcome2(c,reach=RH)[:3])
for g_ in (.3,.45,.6): report('H2 no floor + glance reads speed %.2f z'%g_,*outcome2(0,reach=RH,gsh=g_*z)[:3])
report('H2 no floor + middle .6 + glance .3 z',*outcome2(.6,reach=RH,gsh=.3*z)[:3])
for a in (.3,.5): report('H2 no floor + H1 bell %.1f'%a,*outcome2(0,reach=RH,smul=np.exp(-a*z-a*a))[:3])
np.save(S+'/RH.npy',RH)
