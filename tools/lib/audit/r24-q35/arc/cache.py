import pandas as pd, numpy as np, glob
U='game_pk at_bat_number batter stand home_team game_date events pitch_type release_speed plate_x plate_z balls strikes launch_speed launch_angle bat_speed swing_length attack_angle attack_direction intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches'.split()
d=pd.concat([pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=U) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))],ignore_index=True)
n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number']); print('rows',n0,'after dedupe',len(d))
d['y']=d.game_date.str[:4].astype(int); print('by year',d.y.value_counts().sort_index().to_dict())
d=d[d.home_team!='COL']; print('Colorado out',len(d))
b=(d.events=='sac_bunt'); print('sac_bunt',int(b.sum())); d=d[~b]
tr=d[['bat_speed','intercept_ball_minus_batter_pos_y_inches','attack_angle']].notna().all(axis=1); print('no bat tracking, of 100:',round(100*(1-tr.mean()),2), 'by year',(100*(1-tr.groupby(d.y).mean())).round(2).to_dict())
ok=tr&d[['launch_speed','launch_angle','release_speed','plate_x','plate_z']].notna().all(axis=1); d=d[ok]
print('tracked full',len(d),'bat under 50:',int((d.bat_speed<50).sum())); d=d[d.bat_speed>=50]
s=np.where(d.stand=='R',-1.,1.)
m=pd.DataFrame(dict(y=d.y.values,who=d.batter.values,R=(d.stand=='R').values,pt=d.pitch_type.fillna('').values,mph=d.release_speed.values,px=d.plate_x.values,ins=d.plate_x.values*s,z=d.plate_z.values,balls=d.balls.values,st=d.strikes.values,ev=d.launch_speed.values,la=d.launch_angle.values,bs=d.bat_speed.values,sl=d.swing_length.values,aa=d.attack_angle.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,ix=d.intercept_ball_minus_batter_pos_x_inches.values))
m['unit']=pd.factorize(m.who.astype(str)+np.where(m.R,'R','L'))[0]; m['cl']=pd.factorize(m.who)[0]; m=m.drop(columns='who')
m['turn']=m.aa-m.la; m['lost_raw']=1-m.ev/(1.23*m.bs+.2116*m.mph); m['lost']=m.lost_raw.clip(0,.7); m['band']=np.digitize(m.dep,[17.8,24.0,28.4,32.9,39.6])+1
m.to_pickle('slim.pkl'); print('kept',len(m),'units',m.unit.nunique(),'batters',m.cl.nunique(),'bands',m.band.value_counts().sort_index().to_dict())
