# Gemini's table: fair balls at 20 to 35 degrees by thirds of the field, MLB (state.md 509f).   python3 -I hrbuckets.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='stand events contact inplay foul bunt launch_speed launch_angle hc_x hc_y bat_speed attack_angle attack_direction'.split()
def load(p): return pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))))
for c in W[2:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d=d[(d.contact==1)&(d.bunt!=1)&d.launch_angle.between(20,35)&d.launch_speed.notna()]; h=d[d.launch_speed>=98]; print(sys.argv[1],'98+ mph at 20 to 35: gone foul %.1f %% of %d'%(100*(h.inplay!=1).mean(),len(h)))
f=d[(d.inplay==1)&d.hc_x.notna()].copy(); a=np.degrees(np.arctan2(f.hc_x-126,205-f.hc_y)); f['p']=np.where(f.stand=='R',-a,a); f=f[f.p.abs()<=46]; f['hr']=f.events=='home_run'; f['b']=pd.cut(f.p,[-46,-15,15,46],labels=['other side','center','pull'])
g=f.groupby('b',observed=True); print(pd.DataFrame({'share %':100*g.size()/len(f),'mph':g.launch_speed.mean(),'mph 90th':g.launch_speed.quantile(.9),'homers %':100*g.hr.mean(),'share of homers %':100*g.hr.sum()/f.hr.sum(),'bat rise':g.attack_angle.mean(),'bat direction to pull':-g.attack_direction.mean(),'bat speed':g.bat_speed.mean()}).round(1).to_string()); print('  bat rise with direction to pull, every ball hit at this launch: %.2f'%np.corrcoef(*d[['attack_angle','attack_direction']].dropna().values.T)[0,1])
