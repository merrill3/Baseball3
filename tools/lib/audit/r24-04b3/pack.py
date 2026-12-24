# MLB's raw pitches, every hash checked, one row a pitch with its plate appearance's own event.   python3 -I pack.py CACHE_DIR OUT.npz
# Kept: pitches of plate appearances that end in an event wOBA counts (no intentional walks, sacrifice bunts, interference or innings ended on the bases).
# plain: a pitch the engine could throw (its type and place known; no bunt, pitchout or automatic call). The rest stay in, marked, so the sums can be tested whole.
import sys, glob, json, hashlib, gzip, io, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C = sys.argv[1]; R = 1.45 / 12
TY = {t: i for i, t in enumerate(['FF','SI','FC','SL','ST','CU','CH','FS'])} | {'KC': 5, 'CS': 5, 'SV': 5, 'FO': 7}
U = 'game_pk at_bat_number pitch_number batter pitcher stand p_throws balls strikes pitch_type plate_x plate_z sz_top sz_bot description events woba_value'.split()
O = dict(ball=0, blocked_ball=0, automatic_ball=0, pitchout=0, intent_ball=0, called_strike=1, automatic_strike=1, swinging_strike=2, swinging_strike_blocked=2, foul_tip=2, missed_bunt=2, bunt_foul_tip=2, swinging_pitchout=2, foul=3, foul_bunt=3, foul_pitchout=3, hit_into_play=4, hit_by_pitch=5)
ODD = {'automatic_ball','automatic_strike','pitchout','intent_ball','missed_bunt','bunt_foul_tip','swinging_pitchout','foul_bunt','foul_pitchout'}
W = {'walk': .7, 'hit_by_pitch': .7, 'single': .9, 'double': 1.25, 'triple': 1.6, 'home_run': 2.}
def one(j):
    f, h, y = j; raw = open(f, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != h: raise SystemExit('hash differs ' + f)
    d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep='\t', usecols=U + ['bunt'], low_memory=False)
    if not len(d): return None
    d = d[(d.balls < 4) & (d.strikes < 3)].sort_values(['game_pk','at_bat_number','pitch_number'], kind='stable'); n = len(d); k = d.game_pk.values * 1000 + d.at_bat_number.values; last = np.r_[k[1:] != k[:-1], True]; pa = np.cumsum(np.r_[True, k[1:] != k[:-1]]) - 1
    ev = d.events.astype(str).where(d.events.notna(), '').values.astype('U32'); e = ev[last]; ok = ~np.isin(e, ['', 'nan', 'intent_walk', 'truncated_pa', 'sac_bunt', 'sac_bunt_double_play', 'catcher_interf']); wv = np.array([W.get(x, 0.) for x in e]); ds = d.description.astype(str).values.astype('U32'); t = d.pitch_type.map(TY).fillna(9).values.astype('u1')
    px, z, top, bot = (pd.to_numeric(d[c], errors='coerce').values.astype('f4') for c in ('plate_x','plate_z','sz_top','sz_bot')); m = ok[pa]; o = np.array([O.get(x, 9) for x in ds], 'u1')
    r = dict(px=px, z=z, top=top + R, bot=bot - R, t=t, b=d.balls.values.astype('u1'), s=d.strikes.values.astype('u1'), sl=(d.stand == 'L').values, tl=(d.p_throws == 'L').values, o=o, plain=(t < 9) & np.isfinite(px + z + top + bot) & ~np.isin(ds, list(ODD)) & (d.bunt.fillna(0).values != 1), pa=k.astype('i8'), w=wv[pa].astype('f4'), end=last, res=np.where(e == 'walk', 1, np.where(np.char.startswith(e.astype(str), 'strikeout'), 2, np.where(e == 'hit_by_pitch', 3, 0)))[pa].astype('u1'), gm=d.game_pk.values.astype('i4'), bid=d.batter.values.astype('i4'), pid=d.pitcher.values.astype('i4'), y=np.full(n, y, 'i2'))
    return {a: v[m] for a, v in r.items()}
if __name__ == '__main__':
    J = [(f'{C}/{m["file"]}', m['sha256'], int(k[:4])) for f in sorted(glob.glob(C + '/manifest-sc*.json')) for k, m in json.load(open(f))['months'].items()]
    with ProcessPoolExecutor(3) as p: P = [x for x in p.map(one, J) if x]
    A = {k: np.concatenate([x[k] for x in P]) for k in P[0]}; np.savez(sys.argv[2], **A); print(len(J), 'files, hashes right;', len(A['y']), 'pitches kept,', int(A['end'].sum()), 'plate appearances; not plain', f"{100 * (~A['plain']).mean():.2f} %; unknown results", int((A['o'] == 9).sum()))
    for y in range(2021, 2027): m = (A['y'] == y) & A['end']; print(y, f"batters {m.sum()}  walks {100 * (A['res'][m] == 1).mean():.2f}  strikeouts {100 * (A['res'][m] == 2).mean():.2f}  hit {100 * (A['res'][m] == 3).mean():.2f}  wOBA (fixed weights) {A['w'][m].mean():.4f}")
