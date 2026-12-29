# 7b2o part 1: the words' own list. Every play's text (des) with names, clubs and numbers taken out, cut into phrases, counted by year. Writes /root/w/pa.pkl (one row a plate appearance).   python3 -I -W ignore words.py
import pandas as pd,glob,re,unicodedata,collections,sys
from concurrent.futures import ProcessPoolExecutor as P
C='game_pk game_date at_bat_number pitch_number batter pitcher player_name events description des stand home_team away_team launch_speed launch_angle bb_type hc_x hc_y hit_location on_1b on_2b on_3b outs_when_up inning inning_topbot bat_score post_bat_score fielder_2'.split()
def one(f): return pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig')
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
if __name__=='__main__':
    with P(4) as p: d=pd.concat(p.map(one,sorted(glob.glob('/root/w/all/p-*.csv'))),ignore_index=True)
    d=d.drop_duplicates(['game_pk','at_bat_number','pitch_number']).sort_values(['game_pk','at_bat_number','pitch_number']).reset_index(drop=True)
    d['y']=d.game_date.str[:4].astype(int); d.to_pickle('/root/w/pitches.pkl')
    a=d.drop_duplicates(['game_pk','at_bat_number'],keep='last').reset_index(drop=True)
    a['des']=a.des.fillna('').map(bare).str.replace(r'\s+',' ',regex=True).str.strip(); a.to_pickle('/root/w/pa.pkl')
    print(len(d),'pitches',len(a),'plate appearances',a.groupby('y').agg(pa=('des','size'),g=('game_pk','nunique')).to_dict('index'))
