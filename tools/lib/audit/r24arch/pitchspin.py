# Does the pitch's own spin change how far a ball carries? MLB 2024-26: feet against the average ball of the same exit speed (2 mph), launch (2 degrees) and pull direction (15 degrees), by pitch type and by the pitch's spin (state.md 506f).   python3 -I pitchspin.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
W='pitch_type stand events launch_speed launch_angle hc_x hc_y hit_distance_sc inplay bunt home_team release_spin_rate ivb release_speed'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('pitch_type','stand','events','home_team'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); d=d[(d.inplay==1)&(d.bunt!=1)&(d.home_team!='COL')].dropna(subset=['hc_x','launch_speed','launch_angle','hit_distance_sc']); d['pull']=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*np.where(d.stand=='R',-1,1); return d
with Pool(3) as p: d=pd.concat(p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]))
d['c']=np.floor(d.launch_speed/2)*1e6+np.floor(d.launch_angle/2)*1e3+np.floor(d.pull/15); T=['FF','SI','FC','SL','ST','CU','CH','FS']
for n,a,b,v in(('liners 10 to 20 deg, 85+',10,20,85),('liners and flies 20 to 35 deg, 90+',20,35,90),('homers and near, 24 to 34 deg, 100+',24,34,100),('low liners 3 to 10 deg, 85+',3,10,85)):
    x=d[d.launch_angle.between(a,b)&(d.launch_speed>=v)].copy(); g=x.groupby('c').hit_distance_sc; x=x[g.transform('size')>=8]; r=x.hit_distance_sc-x.groupby('c').hit_distance_sc.transform('mean'); print(n,len(x),'one ball\'s spread %.1f ft |'%r.std(),' '.join('%s %+.1f (%.1f)'%(t,r[x.pitch_type==t].mean(),r[x.pitch_type==t].std()/max((x.pitch_type==t).sum(),1)**.5) for t in T))
    # within a type: the pitch's vertical break (backspin up, topspin down) and spin rate, one SD
    o=[]
    for t in('FF','CU','SL'):
        k=(x.pitch_type==t)&x.ivb.notna()&x.release_spin_rate.notna(); z=lambda s:(s-s.mean())/s.std(); A=np.c_[np.ones(k.sum()),z(x.ivb[k]),z(x.release_spin_rate[k]),z(x.release_speed[k])]; b_=np.linalg.lstsq(A,r[k],rcond=None)[0]; o.append('%s rise %+.1f spin %+.1f (error %.1f)'%(t,b_[1],b_[2],r[k].std()/k.sum()**.5))
    print('     feet for one SD more:',' | '.join(o)); X=pd.get_dummies(x.pitch_type)[T].astype(float); print('     share of the spread the pitch type explains: %.2f %%'%(100*(1-np.var(r-X@np.linalg.lstsq(X,r,rcond=None)[0])/np.var(r))))
