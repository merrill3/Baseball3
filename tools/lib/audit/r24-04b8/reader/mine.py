# The reader's own reading of MLB's raw pitches (no step script): one row a pitch, with speed, movement and each batter-season's own zone (the median of sz_top and sz_bot, so the printed zone's measuring on the pitch can't leak).
#   python3 -I mine.py CACHES_DIR OUT.npz
import sys, glob, gzip, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
TY = dict(FF=0, SI=1, FC=2, SL=3, ST=4, CU=5, KC=5, CS=5, SV=5, CH=6, FS=7, FO=7)
U = 'game_type game_pk at_bat_number pitch_number batter pitcher stand p_throws balls strikes pitch_type plate_x plate_z sz_top sz_bot description events release_speed pfx_x pfx_z bunt inning'.split()
def one(f):
    d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols=lambda c: c in U)
    if not len(d): return None
    if 'game_type' in d: d = d[d.game_type.fillna('R') == 'R']
    d = d[(d.balls < 4) & (d.strikes < 3)].sort_values(['game_pk', 'at_bat_number', 'pitch_number']); d['y'] = int(f.split('pitches-')[1][:4]); return d
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as p: d = pd.concat([x for x in p.map(one, sorted(glob.glob(sys.argv[1] + '/*/pitches-*.gz'))) if x is not None], ignore_index=True)
    g = d.groupby(['y', 'batter']); top, bot = g.sz_top.transform('median'), g.sz_bot.transform('median'); o = d.description.fillna('').astype(str); e = d.events.fillna('').astype(str)
    b = d.bunt.fillna(0).astype(float).values != 0 if 'bunt' in d else np.zeros(len(d), bool)
    A = dict(y=d.y.values.astype('i2'), gm=d.game_pk.values.astype('i4'), ab=d.at_bat_number.values.astype('i2'), pn=d.pitch_number.values.astype('i2'), bid=d.batter.values.astype('i4'), pid=d.pitcher.values.astype('i4'), t=d.pitch_type.map(TY).fillna(9).values.astype('u1'), c=(3 * d.balls + d.strikes).values.astype('u1'),
        px=d.plate_x.values.astype('f4'), z=d.plate_z.values.astype('f4'), top=top.values.astype('f4'), bot=bot.values.astype('f4'), v=d.release_speed.values.astype('f4'), hx=d.pfx_x.values.astype('f4'), iz=d.pfx_z.values.astype('f4'), sl=(d.stand == 'L').values, tl=(d.p_throws == 'L').values,
        sw=o.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'foul', 'hit_into_play']).values, wh=o.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip']).values, foul=(o == 'foul').values, cs=(o == 'called_strike').values, ip=(o == 'hit_into_play').values,
        ok=o.isin(['ball', 'blocked_ball', 'called_strike', 'swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'foul', 'hit_into_play', 'hit_by_pitch']).values & ~b, k=e.isin(['strikeout', 'strikeout_double_play']).values, bb=(e == 'walk').values, ibb=(e == 'intent_walk').values, pa=~e.isin(['nan', '', 'truncated_pa']).values, bunt=b)
    np.savez(sys.argv[2], **A); print(len(d), 'pitches'); print({y: round(100 * (A['k'] & A['wh'])[(m := A['y'] == y)].sum() / (A['pa'] & ~A['ibb'])[m].sum(), 2) for y in range(2021, 2027)})
