# Meets the engine's release: python engine_fit.py            (writes the dials of the shown kinds into deliveries.py)
# The engine holds arm angle, Extension, height and side (B3.tune.releaseOf); a kind holds leg lift, tempo, arm path, posture and finish. fit() turns the engine's four numbers into four dials: slot, reach, high (how high the body rides) and rub (where on the rubber the pitcher stands).
import re,sys,numpy as np,motion as M,pitching as Q
from engine_check import ours,engine
# Angle, reach and side are met. Height only as far as a real front leg and trunk allow (HIGH): the engine gives every pitcher one shoulder height and this body is 6 ft 2, so high-armed ones come out some inches low. The gap is printed; closing it needs taller pitchers, which is the owner's to decide (player-model.md, open question 3).
D=('slot','reach','high'); LO,HI=np.array([-90,-6,-4.]),np.array([45,9,4.]); HIGH=dict(highkick=1.3,quick=1.6,lowarm=2,overtop=.6,longlow=3)      # most push for each kind: as far as its front knee keeps a bend
def fit(kind,rel,start=(0,0,0)):                # rel: angle, out, up, side (degrees, feet), as the engine gives them
    base=dict(Q.KINDS[kind].get('dials',{})); keep=Q.KINDS[kind].get('dials'); f=lambda x:(Q.KINDS[kind].__setitem__('dials',{**base,**dict(zip(D,x)),'rub':0.}),np.array(ours(kind)))[1]; w=np.array([1,12,12.]); g=np.array(rel[:3])*w; x=np.array(start,float); top=HIGH.get(kind,2); fix=False
    for _ in range(14):
        y=f(x)[:3]*w
        if np.abs((y-g)[:2 if fix else 3]).max()<.1: break
        A=np.column_stack([(f(x+e)[:3]*w-y)/s for s,e in((2.,(2,0,0)),(1.,(0,1,0)),(1.,(0,0,1)))]); st=np.array([*np.linalg.solve(A[:2,:2],(g-y)[:2]),0.]) if fix else np.linalg.solve(A,g-y); x=np.clip(x+np.clip(st,-10,10),LO,HI)
        if x[2]>top: x[2]=top; fix=True
    x=x.round(2); y=f(x); rub=float(round((rel[3]-y[3])*12,1)); d={**base,**dict(zip(D,map(float,x))),'rub':rub}; Q.KINDS[kind]['dials']=keep if keep is not None else {}; return d,[*(y[:3]-np.array(rel[:3])),y[3]+rub/12-rel[3]]
SHOW=dict(plain=(37,6.45),highkick=(46,6.6),quick=(38,6.2),lowarm=(12,6.4),overtop=(56,6.3),longlow=(42,7.0))      # the example pitchers on the page: arm angle and Extension, spread over MLB's (Claude's default); height and side are the engine's for them, in the middle of the rubber's spread
if __name__=='__main__':
    E=dict(zip(SHOW,engine(list(SHOW.values())))); s=open('deliveries.py').read()
    for k in(sys.argv[1:] or [k for k in SHOW if k!='plain']):
        e=E[k]; rel=(e['armAngle'],e['ext'],e['relZ'],e['relX']); o=Q.KINDS[k]['dials']; d,m=fit(k,rel,[o.get(n,0) for n in D]); print(f"{k:9} engine {rel[0]:.0f} deg, {rel[1]:.2f} out, {rel[2]:.2f} up, {rel[3]:.2f} side   dials",{n:round(v,1) for n,v in d.items()},' misses by',f'{m[0]:.1f} deg;',np.round(np.array(m[1:])*12,2),'in')
        s,n=re.subn(r'( '+k+r'=dict\(dials=dict\()[^)]*\)',lambda q:q[1]+','.join(f'{a}={b:g}' for a,b in d.items() if b)+')',s); assert n==1
    open('deliveries.py','w').write(s)
