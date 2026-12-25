# MLB's balls in the air with bat tracking, for the flight's fit: SCR/m/air.pkl.   SCR=.. python3 -I flies.py
import pandas as pd,numpy as np,glob,os; from multiprocessing import Pool
W='game_pk game_date stand inplay events home_team launch_speed launch_angle hc_x hc_y hit_distance_sc attack_angle attack_direction bunt batter'.split(); X=['stand','game_date','events','home_team']
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
    for c in W:
        if c not in X: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.between(60,125)&d.launch_angle.between(5,60)&(d.home_team!='COL')].dropna(subset=['launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc'])
if __name__=='__main__':
    with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))),ignore_index=True)
    g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d=pd.DataFrame(dict(y=d.game_date.str[:4].astype(int),date=d.game_date.astype(str),pk=d.game_pk,home=d.home_team.astype(str),L=(d.stand=='L').values,ev=d.launch_speed,la=d.launch_angle,pull=np.where(d.stand=='L',g,-g),dist=d.hit_distance_sc,aa=d.attack_angle,ad=d.attack_direction,k=d.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int))); d.to_pickle(os.environ['SCR']+'/m/air.pkl'); print(len(d))
