import sys,glob,numpy as np,pandas as pd
from multiprocessing import Pool
kind=sys.argv[1]
C='game_pk game_year game_type at_bat_number pitch_number batter stand home_team description launch_speed launch_angle hc_x hc_y attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed pitch_type balls strikes'.split()
def one(f):
    h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns
    use=[c for c in C if c in h]+(['des'] if kind=='bip' else [])
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=use)
    if kind=='bip': d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); d=d.drop(columns='des')
    d['file']=f.split('-',1)[1][:10]
    return d
if __name__=='__main__':
    fs=sorted(glob.glob('/root/w/%s/%s-*.csv'%(kind,kind)))
    with Pool(2) as P: d=pd.concat(P.map(one,fs),ignore_index=True)
    n0=len(d); key=['game_pk','at_bat_number']+(['pitch_number'] if kind=='foul' else [])
    d=d.drop_duplicates(key); print(kind,'files',len(fs),'rows',n0,'after dups',len(d))
    if 'game_type' in d: print('game types',d.game_type.value_counts().to_dict())
    print('labels',d.description.value_counts().to_dict())
    if kind=='bip': print('bunts',int(d.bunt.sum())); d=d[~d.bunt]
    else: d=d[d.description=='foul']
    s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,who=d.batter.astype(int),R=(d.stand=='R').values,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,adraw=d.attack_direction,dep=d.intercept_ball_minus_batter_pos_y_inches,la=d.launch_angle,ev=d.launch_speed,high=(d.home_team=='COL').values,file=d.file,pt=d.pitch_type))
    if kind=='bip': m['spray']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))  # + = right field side
    m['fair']=(kind=='bip'); m=m.reset_index(drop=True); m.to_pickle('%s.pkl'%kind)
    print('kept',len(m),'Colorado',int(m.high.sum()),'by year',m.y.value_counts().sort_index().to_dict())
    print('file range',m.file.min(),m.file.max(),'n files',m.file.nunique())
