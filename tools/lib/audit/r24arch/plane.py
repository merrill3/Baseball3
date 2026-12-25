# Do the bat's rise, direction and tilt lie on one tilted plane? tan(rise) = tan(tilt) sin(pull + a0), one number (state.md 509g).   python3 -I plane.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool; from scipy.optimize import minimize_scalar
W='batter plate_z swing bunt bat_speed attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches'.split(); D,R=np.degrees,np.radians
def load(p): return pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))))
for c in W: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d[(d.swing==1)&(d.bunt!=1)&(d.bat_speed>55)].dropna().reset_index(drop=True); d['p']=-d.attack_direction; r=d.attack_angle.values; t,p=np.tan(R(d.swing_path_tilt.values)),d.p.values; f=lambda a:D(np.arctan(t*np.sin(R(p+a)))); m=lambda e:(lambda e:'middle miss %.2f, spread %.2f, bias %+.2f'%(np.median(abs(e)),e.std(),e.mean()))(e[np.isfinite(e)])
a=minimize_scalar(lambda a:np.median(abs(r-f(a))),bounds=(0,40),method='bounded').x; print(sys.argv[1],len(d),'swings; the rise itself: spread %.2f'%r.std()); print('  one plane, a0 = %.1f:'%a,m(r-f(a)))
o=(lambda s:np.where(abs(s)<1,D(np.arcsin(np.clip(s,-1,1)))-p,np.nan))(np.tan(R(r))/t); d['a0']=o; b=d.groupby('batter').a0.agg(['median','size']); k=b[b['size']>300]['median']; print('  a0 by hitter: middle %.1f, 10th to 90th %.1f to %.1f (%d hitters)'%(k.median(),*k.quantile([.1,.9]),len(k))); q=d.batter.map(b['median']).values; print('  a0 by hitter used:',m(r-f(q)))
X=np.column_stack([np.ones(len(d)),p,d.swing_path_tilt,p*d.swing_path_tilt]); print('  a straight fit on direction and tilt, 4 numbers:',m(r-X@np.linalg.lstsq(X,r,rcond=None)[0])); y=d[W[-1]].values
print('  a0 by depth <20 -26 -32 -38 >38:',d.groupby(np.digitize(y,[20,26,32,38])).a0.median().round(1).tolist(),'| by height <1.8 -2.4 -3 >3:',d.groupby(np.digitize(d.plate_z,[1.8,2.4,3])).a0.median().round(1).tolist())
