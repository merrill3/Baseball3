# Every MLB swing of 2024 to 2026 on the older ruler (r24-rule2/ruler.py), with own speed and place, to /root/b3-audit/mlbsw.pkl, for the scripts here.   python3 prep19.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
N='game_pk batter pitcher plate_x plate_z sz_top sz_bot bat_speed swing_length miss_distance attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches balls strikes release_speed launch_speed launch_angle swing whiff foul inplay contact bunt'.split()
def load(f):
    d=pd.read_csv(f,sep='\t',usecols=N+['pitch_type','stand','description','events'],low_memory=False)
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[(d.swing==1)&(d.bunt!=1)]; d['y']=int(f.split('pitches-')[1][:4]); return d
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(load,sorted(sum([glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz') for y in (2024,2025,2026)],[]))),ignore_index=True)
    d=d.rename(columns={'intercept_ball_minus_batter_pos_x_inches':'ix','intercept_ball_minus_batter_pos_y_inches':'iy'})
    d['b']=d.bat_speed-d.groupby(['y','batter']).bat_speed.transform('median'); d['n']=d.groupby(['y','batter']).b.transform('count')
    h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); d['h']=h; d['off']=np.maximum(d.plate_x.abs()-.83,np.maximum(-h*2,(h-1)*2)).clip(lower=0); d['ins']=np.where(d.stand=='R',-1,1)*d.plate_x
    d.to_pickle('/root/b3-audit/mlbsw.pkl'); print(d.describe().T.to_string()); print(d.isna().mean().round(3).to_string())
