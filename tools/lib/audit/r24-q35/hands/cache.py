import glob,numpy as np,pandas as pd
from multiprocessing import Pool
C='game_pk game_date at_bat_number pitch_number batter stand p_throws home_team des events pitch_type release_speed plate_x plate_z balls strikes launch_speed launch_angle hc_x hc_y bat_speed swing_length attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches'.split()
def one(f):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=C)
    d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
if __name__=='__main__':
    with Pool(2) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True)
    n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number']); s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=pd.to_datetime(d.game_date).dt.year,who=d.batter,R=d.stand=='R',pR=d.p_throws=='R',pt=d.pitch_type,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,balls=d.balls,strikes=d.strikes,
      ev=d.launch_speed,la=d.launch_angle,hc=d.hc_x.notna()&d.hc_y.notna(),bs=d.bat_speed,sl=d.swing_length,aa=d.attack_angle,ad=-d.attack_direction,tl=d.swing_path_tilt,
      ix=d.intercept_ball_minus_batter_pos_x_inches,dep=d.intercept_ball_minus_batter_pos_y_inches,high=d.home_team=='COL',bunt=d.bunt)).reset_index(drop=True)
    m.to_pickle('slim.pkl'); print('rows read',n0,'after dedupe',len(m),'by year',m.y.value_counts().sort_index().to_dict(),'bunts',int(m.bunt.sum()),'COL home',int(m.high.sum()))
