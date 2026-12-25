# Savant's every chance of every outfielder (player-services/range, saved as SCR/range/YEAR-ID.json): SCR/m/range.pkl.   SCR=.. python3 -I range.py
import sys,os,glob,json,pandas as pd; S=os.environ['SCR']; o=[]
for f in sorted(glob.glob(S+'/range/*.json')):
    try: r=json.load(open(f))
    except Exception: print('bad',f); continue
    y=int(os.path.basename(f)[:4])
    for x in r: o.append((y,x['game_pk'],x['player_id'],x['pos'],x['stars'],x['distance'],x['opportunity_time'],x['out'],x['wall'],x['back'],x['landing_pos_x_10'],x['landing_pos_y_10'],x['player_avg_norm_start_pos_x_10'],x['player_avg_norm_start_pos_y_10'],x['catch_rate'],x['sprint_speed'],x['play_id']))
d=pd.DataFrame(o,columns='y pk id pos stars d t out wall back lx ly sx sy cp spd play'.split())
for c in d.columns[:-1]: d[c]=pd.to_numeric(d[c],errors='coerce')
d=d.drop_duplicates('play'); d.to_pickle(S+'/m/range.pkl'); print(len(d),d.groupby(['y','pos']).size().unstack().to_dict()); print(d.isna().mean().round(3).to_dict())
