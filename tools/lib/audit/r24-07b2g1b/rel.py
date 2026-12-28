# 7b2g1c: what each swing's pitch had at release and across the plate, which the audit's cache drops: from fetchday.sh's raw days to /root/w/rel.pkl.   python3 -I -W ignore rel.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
C='game_pk at_bat_number pitch_number release_pos_x release_pos_z release_pos_y arm_angle vx0 vy0 vz0 ax ay az sz_top sz_bot plate_x plate_z age_bat attack_angle description pitch_type home_team'.split()
def one(f):
    d=pd.read_csv(f,usecols=lambda c:c in C,low_memory=False); d=d[d.description.isin(['swinging_strike','swinging_strike_blocked','foul_tip','foul','hit_into_play'])]
    for c in C[3:18]: d[c]=pd.to_numeric(d[c],errors='coerce').astype('f4') if c in d else np.nan
    return d[C[:18]]
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/raw/sc_*.csv')),chunksize=8),ignore_index=True)
    k=C[:3]; d[k]=d[k].astype('i4'); d=d.drop_duplicates(k)
    # the path across the plate's front edge (y 17/12): angles from above (sideways) and from the side, degrees; + sideways is toward first base's side (catcher's right)
    b=-np.sqrt(np.maximum(d.vy0**2-2*d.ay*(50-17/12),0)); t=(b-d.vy0)/d.ay; vx,vz=d.vx0+d.ax*t,d.vz0+d.az*t; d['haa']=np.degrees(np.arctan2(vx,-b)); d['vaa']=np.degrees(np.arctan2(vz,-b)); d['hra']=np.degrees(np.arctan2(d.vx0,-d.vy0))
    d.to_pickle('/root/w/rel.pkl'); print(len(d)); print(d.describe().T.round(2).to_string())
