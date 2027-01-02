import glob,numpy as np,pandas as pd
from multiprocessing import Pool
C='game_pk game_date at_bat_number pitch_number batter stand home_team des description events pitch_type release_speed plate_x plate_z balls strikes launch_speed launch_angle hc_x bat_speed attack_angle attack_direction intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches'.split()
def one(f):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=lambda c:c in C)
    d['bunt']=d.des.fillna('').str.lower().str.contains('bunt')|d.description.fillna('').str.contains('bunt')|(d.events.fillna('')=='sac_bunt')
    d['foul']='/foul/' in f; d['tip']=d.description.fillna('').str.contains('tip'); return d.drop(columns=['des','description','events'])
if __name__=='__main__':
    fs=sorted(glob.glob('/root/w/bip/bip-*.csv'))+sorted(glob.glob('/root/w/foul/foul-*.csv'))
    with Pool(2) as P: d=pd.concat(P.map(one,fs),ignore_index=True)
    n0=len(d); d=d.drop_duplicates(['game_pk','at_bat_number','pitch_number','foul']); s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=pd.to_datetime(d.game_date).dt.year.values,who=pd.factorize(d.batter)[0],R=(d.stand=='R').values,pt=d.pitch_type.fillna('').values,mph=d.release_speed.values,ins=d.plate_x.values*s,px=d.plate_x.values,z=d.plate_z.values,balls=d.balls.values,st=d.strikes.values,
      ev=d.launch_speed.values,la=d.launch_angle.values,hc=d.hc_x.notna().values,bs=d.bat_speed.values,aa=d.attack_angle.values,ad=-d.attack_direction.values,ix=d.intercept_ball_minus_batter_pos_x_inches.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,
      col=(d.home_team=='COL').values,bunt=d.bunt.values,foul=d.foul.values,tip=d.tip.values))
    m.to_pickle('slim.pkl'); print('rows',n0,'dedup',len(m),'foul',int(m.foul.sum()),'bip',int((~m.foul).sum()),'bunt',int(m.bunt.sum()))
    f=m[m.foul&~m.bunt&~m.col]; print('fouls: bs present %.3f ev present %.3f la present %.3f both+dep %.3f tips %.3f'%(f.bs.notna().mean(),f.ev.notna().mean(),f.la.notna().mean(),f[['bs','ev','la','dep','aa']].notna().all(axis=1).mean(),f.tip.mean()))
