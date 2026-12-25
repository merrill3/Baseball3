# MLB's balls in play from the cache in bip.pkl's shape (r24-04jb3/bip.py reads raw days, which this container doesn't have): SCR/m/bip.pkl, enough for balls.py.   SCR=.. python3 -I bip23.py
import os,glob,numpy as np,pandas as pd; from multiprocessing import Pool
W='game_pk game_date home_team batter stand outs_when_up on_1b on_2b on_3b events inplay bunt hc_x hc_y launch_speed launch_angle hit_distance_sc attack_angle release_speed plate_x plate_z'.split()
def one(f): d=pd.read_csv(f,sep='\t',usecols=W,low_memory=False); return d[pd.to_numeric(d.inplay,errors='coerce')==1]
if __name__=='__main__':
    with Pool(2) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/cache/pitches-202[456]-*'))),ignore_index=True)
    d=d.assign(**{c:pd.to_numeric(d[c],errors='coerce').astype(float) for c in W if c not in('game_date','home_team','stand','events')}); d['y']=d.game_date.str[:4].astype(int); g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['spray']=g; d['pull']=np.where(d.stand=='L',g,-g); d['bunt']=pd.to_numeric(d.bunt,errors='coerce').fillna(0)==1; d.to_pickle(os.environ['SCR']+'/m/bip.pkl'); print(len(d),d.events.value_counts().head(8).to_dict())
