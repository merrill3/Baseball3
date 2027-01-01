# 4d1 (739): one fetched file cut to the columns we count: no names, no play text.   python3 -I slim.py IN.csv OUT.pkl
import sys,csv,pandas as pd
C='game_pk game_date at_bat_number pitch_number inning inning_topbot batter pitcher stand p_throws balls strikes pitch_type release_speed pfx_x pfx_z plate_x plate_z sz_top sz_bot description bb_type events launch_speed launch_angle bat_speed home_team away_team outs_when_up on_1b on_2b on_3b bat_score fld_score post_bat_score post_home_score post_away_score release_extension estimated_woba_using_speedangle vx0 vy0'.split()
h=next(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))
if 'game_pk' not in h or 'pitch_type' not in h: sys.exit(1)
d=pd.read_csv(sys.argv[1],usecols=lambda c:c.strip('\ufeff"') in C,low_memory=False,encoding='utf-8-sig')
if len(d)>=25000: print(sys.argv[2],'AT THE LIMIT',len(d))
for c in ('on_1b','on_2b','on_3b'): d[c]=d[c].notna()
d.to_pickle(sys.argv[2])
