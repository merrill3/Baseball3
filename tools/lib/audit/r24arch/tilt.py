# Does the bat's tilt alone say how far a ball turns off it? (state.md 509c)   python3 -I tilt.py YEAR     the turn a degree of launch less bat angle, fitted before the foul lines cut it, beside tan(tilt); and tilt by height
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool; from scipy.optimize import minimize; from scipy.stats import norm
W='pitch_type stand plate_x plate_z launch_speed launch_angle hc_x hc_y bat_speed attack_angle attack_direction swing_path_tilt inplay bunt'.split(); Y=sys.argv[1]
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); return d[(d.inplay==1)&(d.bunt!=1)]
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob(f'/root/b3-audit/ruled/pitches-{Y}-*'))))
for c in W[2:12]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d.dropna(subset=W[2:12]); d=d[d.bat_speed>50]; g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['pull']=np.where(d.stand=='L',g,-g); d['a']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle; d['tan']=np.tan(np.radians(d.swing_path_tilt))
f=d[(d.pull.abs()<45)&(d.a.abs()<30)&d.u.abs().lt(25)]; print(Y,len(f),'balls')
def nll(m,s,p): return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
for lo,hi in((0,24),(24,28),(28,32),(32,36),(36,40),(40,60)):
    x=f[(f.swing_path_tilt>=lo)&(f.swing_path_tilt<hi)]; p,a,u=x.pull.values,x.a.values,x.u.values; r=minimize(lambda v:nll(v[0]+v[1]*a-v[2]*u,np.exp(v[3]),p),[15,1.6,.6,2.6],method='Nelder-Mead',options=dict(maxiter=3000)).x
    print('  tilt %2d-%2d: centre %.1f, a degree of bat direction %.2f, turn %.2f, spread %.1f | tan(tilt) %.2f'%(lo,hi,r[0],r[1],r[2],np.exp(r[3]),x.tan.mean()),len(x))
x=f; p,a,u,t=x.pull.values,x.a.values,x.u.values,x.tan.values; n=len(x); h=np.random.default_rng(1).random(n)<.5
for nm,M,v0 in(('one slope',lambda v,k:v[0]+v[1]*a[k]-v[2]*u[k],[15,1.6,.6,2.6]),('tan(tilt), no slope fitted',lambda v,k:v[0]+v[1]*a[k]-t[k]*u[k],[15,1.6,2.6]),('tan(tilt) x k',lambda v,k:v[0]+v[1]*a[k]-v[2]*t[k]*u[k],[15,1.6,1,2.6])):
    r=minimize(lambda v:nll(M(v,h),np.exp(v[-1]),p[h]),v0,method='Nelder-Mead',options=dict(maxiter=3000)).x; print('  %-28s'%nm,np.round(r[:-1],2),'spread %.2f'%np.exp(r[-1]),'| surprise a ball on the other half %.4f'%(nll(M(r,~h),np.exp(r[-1]),p[~h])/(~h).sum()))
b=d[d.plate_x.abs()<.9]; b=b.assign(h=pd.cut(b.plate_z,[1,1.5,2,2.5,2.9,3.2,3.6,4.2])); print('  tilt by height, average (spread):',{str(k):'%.1f (%.1f)'%(v['mean'],v['std']) for k,v in b.groupby('h',observed=True).swing_path_tilt.agg(['mean','std']).iterrows()})
