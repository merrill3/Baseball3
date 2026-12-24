# Beside mine.npz, row for row: the event, whether the pitcher started the game, exit speed. Same files, filter and order as ../reader/mine.py.   python3 -I mlbx.py CACHES_DIR MINE.npz OUT.npz
import sys, glob, os, numpy as np, pandas as pd; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../reader'); import mine
EV = dict(walk=1, hit_by_pitch=2, strikeout=3, strikeout_double_play=3, single=4, double=5, triple=6, home_run=7, sac_fly=8, field_error=9)
mine.U = mine.U + ['inning_topbot', 'launch_speed', 'launch_angle']; d = pd.concat([x for x in map(mine.one, sorted(glob.glob(sys.argv[1] + '/*/pitches-*.gz'))) if x is not None], ignore_index=True); z = np.load(sys.argv[2])
assert len(d) == len(z['y']) and (d.game_pk.values == z['gm']).all() and (d.pitch_number.values == z['pn']).all() and (d.at_bat_number.values == z['ab']).all()
e = d.events.fillna('').astype(str); ev = np.where(e.isin(['', 'nan', 'truncated_pa']), 0, e.map(EV).fillna(10)).astype('u1'); f = d.sort_values(['game_pk', 'at_bat_number', 'pitch_number']).groupby(['game_pk', 'inning_topbot']).pitcher.first(); st = pd.MultiIndex.from_arrays([d.game_pk, d.inning_topbot]).map(f).values == d.pitcher.values
np.savez(sys.argv[3], evt=ev, sp=st, ev=d.launch_speed.values.astype('f4'), hbp=(d.description == 'hit_by_pitch').values); print(len(d), 'starters throw %.3f of pitches' % st.mean(), np.bincount(ev))
