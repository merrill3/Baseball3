# MLB's swings 2024 to 2026 in one table for 4b15c: SCR/m/sw.pkl (state.md 509).   SCR=.. python3 -I prep15c.py
import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
W='game_date batter stand pitch_type release_speed launch_speed launch_angle inplay foul whiff bunt swing plate_x plate_z sz_top sz_bot balls strikes bat_speed attack_angle attack_direction swing_path_tilt miss_distance intercept_ball_minus_batter_pos_y_inches release_spin_rate spin_axis vaa hc_x hc_y events description'.split(); S={'stand','pitch_type','game_date','events','description'}
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d=d[(d.swing==1)&(d.bunt!=1)]
    for c in W:
        if c not in S: d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); d['y']=int(p.split('pitches-')[1][:4]); return d[d.pitch_type.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]
if __name__=='__main__':
    with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))),ignore_index=True)
    d=d.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'front','pitch_type':'t'}); d.to_pickle(os.environ['SCR']+'/m/sw.pkl')
    print(len(d)); g=d.groupby('y'); print(g.size().to_dict())
    for n,q in(('whiff',d[d.whiff==1]),('foul',d[d.foul==1]),('in play',d[d.inplay==1])): print(n,len(q),{c:'%.2f'%q[c].notna().mean() for c in('launch_speed','launch_angle','miss_distance','bat_speed','attack_angle','front')},'by year launch',q.groupby('y').launch_angle.apply(lambda v:round(v.notna().mean(),2)).to_dict())
    q=d[d.whiff==1]; print('miss distance on whiffs',q.miss_distance.describe(percentiles=[.01,.05,.1,.25,.5,.75,.9]).round(2).to_dict())
    print(d[d.foul==1].description.value_counts().to_dict()); f=d[(d.foul==1)&d.launch_angle.notna()]; print('fouls with a launch',len(f)); print(f.launch_angle.describe(percentiles=[.05,.25,.5,.75,.95]).round(1).to_dict(),f.launch_speed.describe().round(1).to_dict())
