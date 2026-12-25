# Does the barrel face further round than it travels by asin(tan(tilt) tan(rise)), as one tilted plane says? If so a ball is pulled 1.7 more for each degree of it (state.md 509g).   python3 -I lead.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool; from scipy.optimize import minimize; from scipy.stats import norm
W='stand inplay bunt launch_angle hc_x hc_y bat_speed attack_angle attack_direction swing_path_tilt plate_x plate_z'.split()
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); return d[(d.inplay==1)&(d.bunt!=1)]
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))))
for c in W[1:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d.dropna(); d=d[d.bat_speed>50]; g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); p=np.where(d.stand=='L',g,-g); a=-d.attack_direction.values; u=(d.launch_angle-d.attack_angle).values; tn=np.tan(np.radians(d.swing_path_tilt.values)); r=d.attack_angle.values; L=np.degrees(np.arcsin(np.clip(tn*np.tan(np.radians(r)),-.99,.99))); ins=np.where(d.stand=='L',1,-1)*d.plate_x.values
k=(abs(p)<45)&(abs(a)<30)&(abs(u)<25); p,a,u,tn,r,L,ins=(x[k] for x in(p,a,u,tn,r,L,ins)); h=np.random.default_rng(1).random(len(p))<.5
def nll(m,s,p): return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
print(sys.argv[1],len(p),'fair balls; the lead by the formula: 10 50 90',np.percentile(L,[10,50,90]).round(1))
for n,F,v in(('centre, travel, tilt x miss',lambda v:v[0]+v[1]*a-1.15*tn*u,[15,1.6,2.6]),('+ lead, its 1.7 held',lambda v:v[0]+1.7*(a+L)-1.15*tn*u,[8,2.6]),('+ lead, fitted',lambda v:v[0]+v[1]*a+v[2]*L-1.15*tn*u,[10,1.6,1.,2.6]),('+ feet inside',lambda v:v[0]+v[1]*a+v[2]*ins-1.15*tn*u,[15,1.6,5,2.6]),('+ lead and feet inside',lambda v:v[0]+v[1]*a+v[2]*L+v[3]*ins-1.15*tn*u,[10,1.6,1.,5,2.6])):
    o=minimize(lambda v:nll(F(v)[h],np.exp(v[-1]),p[h]),v,method='Nelder-Mead',options=dict(maxiter=3000,maxfev=3000)).x; print('  %-28s'%n,o[:-1].round(2),'spread %.2f'%np.exp(o[-1]),'surprise on the other half %.4f'%(nll(F(o)[~h],np.exp(o[-1]),p[~h])/(~h).sum()))
