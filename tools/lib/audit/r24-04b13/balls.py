# MLB's balls in play, 2024 to 2026, bunts and Denver out, for toss.js and tab13.py.   SCR=.. PYTHONPATH=site python3 balls.py     -> SCR/mlb.f32 (speed, launch, direction, left-handed batter) and SCR/mlb.pkl (the same rows with the result)
# Direction from where the ball was picked up, as tools/replay.js: ground balls' angle x 0.95, held inside the lines.
import os, glob, gzip, numpy as np, pandas as pd; S = os.environ['SCR']; D = []
for f in sorted(glob.glob(S + '/cache/pitches-*.gz')):
    d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols='batter pitcher game_date home_team description bunt events stand launch_speed launch_angle hc_x hc_y hit_distance_sc pitch_type on_1b on_2b on_3b outs_when_up game_pk'.split()); D.append(d[(d.description == 'hit_into_play') & (d.bunt != 1) & ~d.events.astype(str).str.contains('bunt')])
d = pd.concat(D, ignore_index=True)
for c in ('launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'): d[c] = pd.to_numeric(d[c], errors='coerce').astype(float)
d['y'] = d.game_date.astype(str).str[:4].astype(int); print(len(d), 'balls,', d.game_pk.nunique(), 'games'); d['ev'], d['la'], d['L'] = d.launch_speed, d.launch_angle, d.stand.eq('L').astype(float); d['sp'] = np.degrees(np.arctan2(d.hc_x - 125.42, 198.27 - d.hc_y)) * np.where(d.la < 10, .95, 1); d['sp'] = d.sp.clip(-44.9, 44.9)
d.to_pickle(S + '/mlball.pkl'); q = d[d.ev.notna() & d.la.notna() & d.hc_x.notna() & (d.home_team != 'COL')].sample(frac=1, random_state=1).reset_index(drop=True); q.to_pickle(S + '/mlb.pkl'); q[['ev', 'la', 'sp', 'L']].values.astype('<f4').tofile(S + '/mlb.f32'); print(len(q), 'for the toss', q.events.value_counts().head(14).to_dict()); q['hit_distance_sc'].fillna(-1).values.astype('<f4').tofile(S + '/mlbd.f32')
