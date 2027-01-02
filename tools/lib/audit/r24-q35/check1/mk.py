import sys,glob,numpy as np,pandas as pd
from multiprocessing import Pool
C=['game_pk','game_year','game_type','at_bat_number','pitch_number','batter','stand','home_team','description','launch_speed','launch_angle','hc_x','hc_y','attack_angle','attack_direction','intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','release_speed','bat_speed','des']
def one(a):
    kind,f=a
    h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=[c for c in C if c in h])
    d['bunt']=d.des.fillna('').str.lower().str.contains('bunt') if 'des' in d else False
    d=d.drop(columns=[c for c in ['des'] if c in d]); d['kind']=kind
    return d
if __name__=='__main__':
    fs=[('bip',f) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]+[('foul',f) for f in sorted(glob.glob('/root/w/foul/foul-*.csv'))]
    with Pool(2) as P: d=pd.concat(P.map(one,fs),ignore_index=True)
    print('rows',d.groupby('kind').size().to_dict())
    print('desc',d.groupby(['kind','description']).size().to_dict())
    print('gtype',d.groupby(['kind','game_type']).size().to_dict())
    d=d.drop_duplicates(['kind','game_pk','at_bat_number','pitch_number'])
    print('after dups',d.groupby('kind').size().to_dict())
    d=d[(d.game_type=='R')&(d.home_team!='COL')]
    d=d[((d.kind=='bip')&(d.description=='hit_into_play')&~d.bunt)|((d.kind=='foul')&(d.description=='foul'))]
    print('kept',d.groupby('kind').size().to_dict())
    m=pd.DataFrame(dict(y=d.game_year.values,who=d.batter.values.astype(int),R=(d.stand=='R').values,mph=d.release_speed.values,px=d.plate_x.values,pz=d.plate_z.values,bs=d.bat_speed.values,aa=d.attack_angle.values,ad=d.attack_direction.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,la=d.launch_angle.values,ev=d.launch_speed.values,hx=d.hc_x.values,hy=d.hc_y.values,foul=(d.kind=='foul').values))
    m.to_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/check1/all.pkl')
