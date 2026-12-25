# MLB 2025 fair balls: which way the ball goes by which way the bat points and by launch less the bat's angle (state.md 509a).   python3 -I batdir.py DIR   after bytype.py
#   Savant's attack_direction is below 0 toward the pull side for BOTH sides of the plate (it goes with depth at -.8 for each).
import pandas as pd,numpy as np,sys
d=pd.read_pickle(sys.argv[1]+'/ctx.pkl').dropna(subset=['bat_speed','cy','attack_direction']); d=d[(d.bat_speed>50)&(d.pull.abs()<=50)]; d['a']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle
D=[-60,-15,-8,-3,2,7,12,60]; print('bat toward the pull side, 10/25/50/75/90:',np.percentile(d.a,[10,25,50,75,90]).round(1)); f=np.polyfit(d.cy,d.a,1); print('by depth: %.2f a degree an inch, spread left %.1f'%(f[0],(d.a-np.polyval(f,d.cy)).std())); print('mean ball direction; launch less bat angle down, bat direction across',D)
for a,b in((-90,-40),(-40,-25),(-25,-15),(-15,-5),(-5,5),(5,15),(15,25),(25,40),(40,60)):
    x=d[(d.u>=a)&(d.u<b)]; f=np.polyfit(x.a,x.pull,1); print('%4d %4d %6d'%(a,b,len(x)),' '.join('%6.1f'%x.pull[(x.a>=p)&(x.a<q)].mean() for p,q in zip(D,D[1:])),'| slope %.2f, at bat 0 %.1f, spread left %.1f'%(*f,(x.pull-np.polyval(f,x.a)).std()))
# The rule before the foul lines cut it: a bell with its centre at A + B x bat direction, fitted on fair balls only (inside 45 degrees), by launch less bat angle.
from scipy.optimize import minimize; from scipy.stats import norm
print('\nbefore the lines cut it: centre at bat 0, a degree of bat direction, spread, share the lines keep (sum), fair balls 10/25/50/75/90 told and seen')
for a,b in((-60,-40),(-40,-25),(-25,-15),(-15,-5),(-5,5),(5,15),(15,25),(25,40),(40,60)):
    x=d[(d.u>=a)&(d.u<b)&(d.pull.abs()<45)&(d.a.abs()<30)]; h=x.iloc[1::2]; x=x.iloc[::2]; p,q=x.pull.values,x.a.values
    def cost(v): m=v[0]+v[1]*q; s=np.exp(v[2]); return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
    r=min((minimize(cost,[c,1.5,2.6],method='Nelder-Mead',options=dict(maxiter=2000)) for c in(0,20)),key=lambda r:r.fun).x; s=np.exp(r[2]); m=r[0]+r[1]*h.a.values; lo,hi=norm.cdf((-45-m)/s),norm.cdf((45-m)/s); t=m+s*norm.ppf(np.clip(lo+np.random.default_rng(1).random(len(m))*(hi-lo),1e-9,1-1e-9)); z=lambda v:'/'.join('%.0f'%w for w in np.percentile(v,[10,25,50,75,90]))
    print('%4d %4d | %6.1f %5.2f %5.1f | %.2f | %s   %s'%(a,b,r[0],r[1],s,(hi-lo).mean(),z(t),z(h.pull)))
