# MLB's swings 2024 to 2026 with everything Savant measures of the bat, one table: SCR/m/sw23.pkl (state.md 516).   SCR=.. python3 -I prep23.py
import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
X='intercept_ball_minus_batter_pos_x_inches'; Y='intercept_ball_minus_batter_pos_y_inches'
W=['game_date','batter','stand','pitch_type','release_speed','launch_speed','launch_angle','inplay','foul','whiff','bunt','swing','plate_x','plate_z','strikes','bat_speed','swing_length','attack_angle','attack_direction','swing_path_tilt','miss_distance',X,Y,'vaa','hc_x','hc_y']; TX={'stand','pitch_type','game_date'}
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d=d[(d.swing==1)&(d.bunt!=1)]
    for c in W:
        if c not in TX: d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d['pitch_type']=d.pitch_type.replace({'KC':'CU'}); d['y']=int(p.split('pitches-')[1][:4]); return d[d.pitch_type.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]
if __name__=='__main__':
    with Pool(2) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))),ignore_index=True)
    r=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['pull']=np.where(d.stand=='L',r,-r); d=d.rename(columns={Y:'front',X:'side','pitch_type':'t'}); d['ins']=np.where(d.stand=='R',-d.plate_x,d.plate_x)
    d['k']=d.t.map({'FF':'fast','SI':'fast','FC':'fast','SL':'breaking','ST':'breaking','CU':'breaking','CH':'slow','FS':'slow'}); d.to_pickle(os.environ['SCR']+'/m/sw23.pkl'); q=d[d.inplay==1]; print(len(d),len(q)); print(q.groupby('y')[['launch_speed','bat_speed','front','side','attack_angle','attack_direction','swing_path_tilt','miss_distance','swing_length']].agg(lambda v:round(v.notna().mean(),2))); print(q[['side','front','attack_direction','swing_path_tilt','miss_distance','swing_length']].describe().round(1))
