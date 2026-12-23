# One season of the audit cache into a small table. python3 -I prep.py YEAR CACHE_DIR WORK_DIR  (WORK_DIR stays out of git)
import sys, glob, numpy as np, pandas as pd
T = ['FF','SI','FC','SL','ST','CU','CH','FS']
year, cache, work = sys.argv[1:4]
cols = ['game_pk','game_date','at_bat_number','pitch_number','inning','inning_topbot','batter','pitcher','stand','p_throws','balls','strikes',
        'on_1b','on_2b','on_3b','pitch_type','release_speed','release_spin_rate','arm_angle','ivb','plate_x','plate_z','sz_top','sz_bot','zone',
        'n_thruorder_pitcher','events']
months = [pd.read_csv(f, sep='\t', usecols=cols) for f in sorted(glob.glob(f'{cache}/pitches-{year}-*.tsv.gz'))]
d = pd.concat([m for m in months if len(m)], ignore_index=True)      # a month with no games would leave the columns untyped
d = d.sort_values(['game_pk','at_bat_number','pitch_number'], kind='stable').reset_index(drop=True)
# role: each team's first pitcher of the game, from the data (taken before any pitch type is left out)
first = d.groupby(['game_pk','inning_topbot'], sort=False).pitcher.transform('first')
d['start'] = (d.pitcher == first).astype(np.int8)
t = d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'})
d['t'] = t.map({k: i for i, k in enumerate(T)}).fillna(-1).astype(np.int8)
pa = d.game_pk.astype(np.int64) * 1000 + d.at_bat_number
prev_ok = (pa == pa.shift()) & (d.pitch_number == d.pitch_number.shift() + 1)
d['prev'] = np.where(prev_ok, d.t.shift().fillna(-1), -1).astype(np.int8)
d = d[d.t >= 0].copy()
d['y'] = np.int16(int(year))
d['side'] = (d.stand != d.p_throws).astype(np.int8)          # 0 same, 1 opposite
d['risp'] = (d.on_2b.notna() | d.on_3b.notna()).astype(np.int8)
d['on'] = (d.on_1b.notna() | d.on_2b.notna() | d.on_3b.notna()).astype(np.int8)
d['tto'] = np.clip(d.n_thruorder_pitcher.fillna(1), 1, 3).astype(np.int8)
d['hand'] = (d.p_throws == 'L').astype(np.int8)
d['x'] = d.plate_x * 12 * np.where(d.p_throws == 'L', 1, -1)   # inches, + is the pitcher's arm side
d['zc'] = d.zone.map({'heart':0,'shadowIn':1,'shadowOut':1,'chase':2,'waste':3}).fillna(-1).astype(np.int8)
d['pa'] = (d.events.notna() & ~d.events.fillna('').str.contains('caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa')).astype(np.int8)
keep = ['pa','game_pk','y','pitcher','batter','t','prev','start','side','hand','balls','strikes','risp','on','tto','x','plate_x','plate_z','sz_top','sz_bot','zc',
        'release_speed','release_spin_rate','arm_angle','ivb','inning']
d[keep].reset_index(drop=True).to_pickle(f'{work}/p{year}.pkl')
print(year, len(d))
