# MLB's pitchers and hitters by season, sums for price.py.   python3 -I needs SITE on the path; SCR=.. python3 tab.py     (cache v2, 2024 to 2026, regular season) -> SCR/tab.pkl
import os, glob, gzip, numpy as np, pandas as pd; S = os.environ['SCR']
U = 'game_pk at_bat_number batter pitcher stand p_throws balls strikes pitch_type release_speed release_extension arm_angle ivb hb plate_x plate_z sz_top sz_bot description events launch_speed launch_angle bat_speed delta_run_exp estimated_woba_using_speedangle woba_value woba_denom n_thruorder_pitcher inning swing whiff zone bunt pc'.split()
D = []
for f in sorted(glob.glob(S + '/cache/pitches-*.gz')):
    d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols=U); d['y'] = int(f.split('pitches-')[1][:4]); D.append(d)
d = pd.concat(D, ignore_index=True); d['rv'] = pd.to_numeric(d.delta_run_exp, errors='coerce').fillna(0); d['hv'] = d.pitch_type.isin(['FF', 'SI']); d['la'] = pd.to_numeric(d.launch_angle, errors='coerce'); d.to_pickle(S + '/tab.pkl'); print(len(d), d.groupby('y').game_pk.nunique().to_dict(), 'pitches a team-game %.1f' % (len(d) / 2 / d.game_pk.nunique())); print(d.arm_angle.notna().mean(), d.woba_denom.describe())
