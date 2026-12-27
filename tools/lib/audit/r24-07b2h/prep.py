# 7b2h: MLB's balls in play, 2024 to 2026 (fetch.sh bip), no bunts, with the bat's readings and Savant's distance: /root/w/h.pkl.   python3 -I prep.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
C='game_pk game_date at_bat_number batter pitcher events des stand p_throws home_team launch_speed launch_angle hc_x hc_y hit_distance_sc attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed pitch_type bat_speed bb_type'.split()
def one(f): d=pd.read_csv(f,low_memory=False); return d[C]
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
    d=d[~d.des.fillna('').str.contains(r'\bbunt')].copy(); d['y']=d.game_date.str[:4].astype(int); d['R']=d.stand=='R'; s=np.where(d.R,-1.,1.); d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*s; d['far']=2.375*np.hypot(d.hc_x-126,205-d.hc_y)
    d['ad']=-d.attack_direction; d['aa']=d.attack_angle; d['front']=d.intercept_ball_minus_batter_pos_y_inches; d['tl']=d.swing_path_tilt; d['ins']=d.plate_x*s; d['z']=d.plate_z; d['ev']=d.launch_speed; d['la']=d.launch_angle; d['dist']=d.hit_distance_sc; d['hit']=d.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int); d['out']=(d.hit==0)&~d.events.eq('field_error')
    d['id']=d.game_pk*1000+d.at_bat_number; d=d.drop(columns='des stand hc_x hc_y hit_distance_sc launch_speed launch_angle attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches plate_x plate_z game_date'.split()); d.to_pickle('/root/w/h.pkl')
    q=d[d.la.between(10,40)&(d.ev>=88)]; print(len(d),len(q)); print(q.groupby('y')[['dist','p','aa','ad','front','tl','bat_speed']].agg(lambda x:x.notna().mean()).round(3)); print(q.groupby(['R'])[['aa','ad','front','tl']].describe(percentiles=[.1,.5,.9]).T.to_string())
    print(q.groupby('events').agg(n=('ev','size'),r=('dist',lambda x:x.notna().mean()),gap=('dist',lambda x:(x-q.far[x.index]).median())))
    print('direction by where the bat points (ad), median', q.groupby(q.ad//5*5).p.agg(['median','size']).T.to_string())
