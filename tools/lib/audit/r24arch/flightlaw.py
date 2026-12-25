# MLB's flies by exit speed, launch and five sides, for flightlaw.js (state.md 510b).   python3 -I flightlaw.py OUT.json
import pandas as pd,numpy as np,glob,json,sys; from multiprocessing import Pool
W='game_date stand inplay home_team launch_speed launch_angle hc_x hc_y hit_distance_sc'.split()
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d[W[4:]]=d[W[4:]].apply(pd.to_numeric,errors='coerce').astype(float); d['inplay']=pd.to_numeric(d.inplay,errors='coerce'); return d[(d.inplay==1)&d.launch_speed.between(80,112)&d.launch_angle.between(20,45)&(d.home_team!='COL')].dropna()
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))))
g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['p']=np.where(d.stand=='L',g,-g); d['a']=(d.launch_speed//4*4); d['l']=(d.launch_angle//5*5); d['s']=pd.cut(d.p,[-46,-30,-15,15,30,46],labels=False)
o=d.dropna().groupby(['a','l','s']).agg(n=('p','size'),ev=('launch_speed','mean'),la=('launch_angle','mean'),p=('p','mean'),d=('hit_distance_sc','mean')).reset_index(); o=o[o.n>=60]; json.dump(o.values.tolist(),open(sys.argv[1],'w')); print(len(o),'cells',int(o.n.sum()),'balls')
