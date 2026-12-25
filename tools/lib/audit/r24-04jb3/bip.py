# Every MLB ball in play from the raw Savant days (tools/audit.js urls): SCR/m/bip.pkl, for this step's scripts.   SCR=.. python3 -I bip.py RAW_DIR
import sys,os,glob,numpy as np,pandas as pd; from multiprocessing import Pool
W='game_pk game_date at_bat_number inning inning_topbot home_team batter pitcher stand p_throws outs_when_up on_1b on_2b on_3b events description des bb_type hit_location hc_x hc_y launch_speed launch_angle hit_distance_sc attack_angle if_fielding_alignment of_fielding_alignment fielder_2 fielder_3 fielder_4 fielder_5 fielder_6 fielder_7 fielder_8 fielder_9 bat_score post_bat_score release_speed plate_x plate_z'.split()
def one(f):
    try: d=pd.read_csv(f,usecols=W,low_memory=False)
    except Exception: return None
    return d[d.description.eq('hit_into_play')] if len(d) else None
if __name__=='__main__':
    with Pool(3) as P: d=pd.concat([x for x in P.map(one,sorted(glob.glob(sys.argv[1]+'/sc_*.csv')),chunksize=4) if x is not None and len(x)],ignore_index=True)
    d=d.drop_duplicates(['game_pk','at_bat_number']); d['y']=d.game_date.str[:4].astype(int); g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['spray']=g; d['pull']=np.where(d.stand=='L',g,-g); d['bunt']=d.des.fillna('').str.contains('bunt')
    d.to_pickle(os.environ['SCR']+'/m/bip.pkl'); print(len(d),d.groupby('y').agg(n=('y','size'),games=('game_pk','nunique')).to_dict())
