# One arc for all eight types: how much more a ball is topped the farther out front it is met (state.md 509e).   python3 -I onearc.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool; from scipy.optimize import minimize
W='pitch_type contact bunt launch_angle bat_speed attack_angle intercept_ball_minus_batter_pos_y_inches'.split(); T='FF SI FC SL ST CU CH FS'.split()
def load(p): return pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))))
for c in W[1:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['t']=d.pitch_type.replace({'KC':'CU'}); d['y']=d[W[-1]]; d=d[d.t.isin(T)&(d.bunt!=1)&(d.contact==1)&(d.bat_speed>50)].dropna(subset=['launch_angle','attack_angle','y']); d=d[d.y.between(8,54)]; d['u']=d.launch_angle-d.attack_angle
E=[8,14,18,22,26,30,34,38,42,46,54]; d['q']=pd.cut(d.y,E,labels=False); ti=d.t.map({t:i for i,t in enumerate(T)}).values; y,u=d.y.values,d.u.values
def fit(f,x0):
    def r(x): g=f(y,x); a=np.bincount(ti,u-g,8)/np.bincount(ti,minlength=8); return a,g
    o=minimize(lambda x:((u-r(x)[1]-r(x)[0][ti])**2).mean(),x0,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-6)); a,g=r(o.x); return o.x,a,a[ti]+g
F={'one side: -c x (inches past d0)^2':(lambda y,x:-x[0]*np.maximum(0,y-x[1])**2,[.035,15]),'both sides: -c x (inches from d0)^2':(lambda y,x:-x[0]*(y-x[1])**2,[.03,15]),'straight line':(lambda y,x:-x[0]*y,[.8])}
c=d.groupby(['t','q']).u.agg(['mean','size']).loc[T]
print(sys.argv[1],len(d),'balls hit; launch less the bat\'s angle by inches out front',E); M=c['mean'].unstack().loc[T]
for n,(f,x0) in F.items():
    x,a,g=fit(f,x0); d['g']=g; m=d.groupby(['t','q']).g.mean().unstack().loc[T]; e=(m-M).values; w=c['size'].unstack().loc[T].values; print('%-38s'%n,x.round(4),'average miss a cell %.2f, weighted %.2f, worst %.1f'%(np.nanmean(abs(e)),np.nansum(abs(e)*w)/np.nansum(w),e.flat[np.nanargmax(abs(e))]))
    if n[:3]=='one': b=(m,a)
for t,k in zip(T,b[1]): print('  %s  MLB'%t,' '.join('%4.0f'%v for v in M.loc[t]),'| told',' '.join('%4.0f'%v for v in b[0].loc[t]),'| before the arc %.1f'%k)
g=d.groupby('q').u; d['z']=d.u-d.groupby('t').u.transform('mean'); print('spread by depth (type taken out): 10 25 50 75 90'); print(d.groupby('q').z.quantile([.1,.25,.5,.75,.9]).unstack().round(0).astype(int).to_string())
