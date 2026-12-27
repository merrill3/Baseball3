import glob,numpy as np,pandas as pd
from multiprocessing import Pool
C=['events','stand','launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','home_team']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C[2:7]: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[d.launch_angle.between(24,31.5)&d.launch_speed.between(95,101)&d.hit_distance_sc.notna()&d.hc_x.notna()&(d.home_team!='COL')]
with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[45]-*.gz'))),ignore_index=True)
raw=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-raw,raw)
X=np.c_[np.ones(len(d)),d.launch_speed-98,d.launch_angle-28]; 
for lo in range(-45,45,10):
    q=d[(d.p>=lo)&(d.p<lo+10)]; print('MLB landed %4d to %4d toward pull: n %5d carry %5.1f (at 98 mph, 28 deg: %5.1f)'%(lo,lo+10,len(q),q.hit_distance_sc.mean(),q.hit_distance_sc.mean()-4.6*(q.launch_speed.mean()-98)-0.3*(q.launch_angle.mean()-28)))
