# MLB's raw pitches 2021 to 2026, every hash checked, one row a pitch; nothing dropped but spring, so each number picks its own pitches.   python3 -I mlb.py CACHES_DIR OUT.npz
import sys, glob, json, hashlib, gzip, io, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C = sys.argv[1]; TY = {t: i for i, t in enumerate(['FF','SI','FC','SL','ST','CU','CH','FS'])} | {'KC': 5, 'CS': 5, 'SV': 5, 'FO': 7}
U = 'game_pk at_bat_number pitch_number batter pitcher stand p_throws balls strikes pitch_type plate_x plate_z sz_top sz_bot description events launch_speed launch_angle inning bunt des game_type'.split()
D = dict(ball=0, blocked_ball=1, called_strike=2, swinging_strike=3, swinging_strike_blocked=3, foul_tip=3, foul=4, hit_into_play=5, hit_by_pitch=6)   # 9: anything else (automatic, pitchout, bunts)
E = {x: i + 1 for i, x in enumerate(['walk','hit_by_pitch','strikeout','single','double','triple','home_run','sac_fly','field_error'])} | {'strikeout_double_play': 3}
def one(j):
    f, h, y = j; raw = open(f, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != h: raise SystemExit('hash differs ' + f)
    d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep='\t', low_memory=False, usecols=lambda c: c in U)
    if not len(d): return None
    if 'game_type' in d: d = d[d.game_type.astype(str).isin(['R', 'nan'])]
    d = d[(d.balls < 4) & (d.strikes < 3)].sort_values(['game_pk','at_bat_number','pitch_number'], kind='stable'); n = lambda c: pd.to_numeric(d[c], errors='coerce').values.astype('f4'); e = d.events.astype(object).where(d.events.notna(), '').astype(str).values
    b = d.bunt.fillna(0).values.astype(float) if 'bunt' in d else np.zeros(len(d))
    return dict(y=np.full(len(d), y, 'i2'), px=n('plate_x'), z=n('plate_z'), top=n('sz_top'), bot=n('sz_bot'), ev=n('launch_speed'), la=n('launch_angle'), gm=d.game_pk.values.astype('i4'), ab=d.at_bat_number.values.astype('i4'), bid=d.batter.values.astype('i4'), pid=d.pitcher.values.astype('i4'), t=d.pitch_type.map(TY).fillna(9).values.astype('u1'), b=d.balls.values.astype('u1'), s=d.strikes.values.astype('u1'), sl=(d.stand == 'L').values, tl=(d.p_throws == 'L').values, inn=d.inning.values.astype('u1'), o=np.array([D.get(x, 9) for x in d.description.astype(str)], 'u1'), bunt=b != 0, evt=np.array([E.get(x, 0 if x in ('nan', '') else 10) for x in e], 'u1'), ibb=e == 'intent_walk', trunc=e == 'truncated_pa')
if __name__ == '__main__':
    J = [(f'{c}/{m["file"]}', m['sha256'], int(k[:4])) for c in sorted(glob.glob(C + '/audit-cache-v*')) for f in sorted(glob.glob(c + '/manifest-sc*.json')) for k, m in json.load(open(f))['months'].items()]
    with ProcessPoolExecutor(3) as p: P = [x for x in p.map(one, J) if x]
    A = {k: np.concatenate([x[k] for x in P]) for k in P[0]}; np.savez(sys.argv[2], **A); print(len(J), 'files, hashes right;', len(A['y']), 'pitches', np.bincount(A['y'] - 2021))
