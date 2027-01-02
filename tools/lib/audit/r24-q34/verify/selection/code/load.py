import glob, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','p_throws','hit_distance_sc','attack_angle','swing_path_tilt','attack_direction','home_team','events','bb_type','hit_location','game_pk','batter','pitcher','game_date','bat_speed','swing_length','plate_x','plate_z','release_speed','pitch_type','intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches','type','game_type','pfx_x','pfx_z','inning_topbot']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True)
d.to_pickle('all.pkl')
print('rows',len(d))
print('type',d.type.value_counts().to_dict())
print('game_type',d.game_type.value_counts().to_dict())
print('bb_type',d.bb_type.value_counts(dropna=False).to_dict())
print('events',d.events.value_counts(dropna=False).to_dict())
print('dist missing',int(d.hit_distance_sc.isna().sum()),'ls missing',int(d.launch_speed.isna().sum()),'hc missing',int(d.hc_x.isna().sum()))
print('tilt missing by year',d.groupby('y').swing_path_tilt.apply(lambda s:int(s.isna().sum())).to_dict(), 'of', d.groupby('y').size().to_dict())
print('home teams',sorted(d.home_team.dropna().unique()))
