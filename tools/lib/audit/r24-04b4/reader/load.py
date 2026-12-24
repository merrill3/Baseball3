# The reader's own loader: MLB's raw pitches 2021 to 2026, every hash checked, to one table. Also where each pitch crosses the plate's front and its middle, worked out here from its own speed and acceleration.
#   python3 -I load.py CACHE_DIR OUT.npz
import sys, glob, json, hashlib, gzip, io, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C, out = sys.argv[1:3]
USE = ['game_pk','game_date','at_bat_number','pitch_number','inning','inning_topbot','batter','pitcher','stand','p_throws','balls','strikes','pitch_type','plate_x','plate_z','sz_top','sz_bot','vx0','vy0','vz0','ax','ay','az','release_pos_x','release_pos_z','release_extension','description','events','home_team']
TY = {t: i for i, t in enumerate(['FF','SI','FC','SL','ST','CU','CH','FS'])} | {'KC': 5, 'CS': 5, 'SV': 5, 'FO': 7}
SW = {'hit_into_play','swinging_strike','swinging_strike_blocked','foul','foul_tip'}; TK = {'ball','blocked_ball','called_strike','hit_by_pitch'}
def one(j):
    f, h, y = j; raw = open(f, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != h: raise SystemExit('hash differs ' + f)
    d = pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep='\t', usecols=USE, low_memory=False)
    if not len(d): return None
    ds, ev = d.description.astype(str), d.events.astype(str).where(d.events.notna(), '')
    o = dict(y=np.full(len(d), y, 'i2'), day=pd.to_datetime(d.game_date).values.astype('datetime64[D]').astype('i4'), gm=d.game_pk.values.astype('i4'), ab=d.at_bat_number.values.astype('i2'), pn=d.pitch_number.values.astype('i2'), bid=d.batter.values.astype('i4'), pid=d.pitcher.values.astype('i4'),
      L=(d.stand == 'L').values, TL=(d.p_throws == 'L').values, b=d.balls.values.astype('i1'), s=d.strikes.values.astype('i1'), t=d.pitch_type.map(TY).fillna(9).values.astype('i1'))
    for a, k in (('px','plate_x'),('pz','plate_z'),('top','sz_top'),('bot','sz_bot'),('rx','release_pos_x'),('rz','release_pos_z')): o[a] = pd.to_numeric(d[k], errors='coerce').values.astype('f4')
    v = {k: pd.to_numeric(d[k], errors='coerce').values.astype('f8') for k in ('vx0','vy0','vz0','ax','ay','az')}
    # The fit's x0, z0 (at 50 ft) aren't in the file, but the release point is on the same path at 60.5 ft less the extension: from there to the plate's front (17 in) and its middle (8.5 in).
    def tm(Y): return (-v['vy0'] - np.sqrt(np.maximum(v['vy0'] ** 2 - 2 * v['ay'] * (50 - Y), 0))) / v['ay']
    ex = pd.to_numeric(d.release_extension, errors='coerce').values; tr, tf, tc = tm(60.5 - ex), tm(17 / 12), tm(8.5 / 12); z = lambda t: v['vz0'] * t + v['az'] * t * t / 2; x = lambda t: v['vx0'] * t + v['ax'] * t * t / 2
    for n, t in (('f', tf), ('m', tc)): o['z' + n] = (o['rz'] + z(t) - z(tr)).astype('f4'); o['x' + n] = (o['rx'] + x(t) - x(tr)).astype('f4')
    o['sw'] = ds.isin(SW).values; o['cs'] = (ds == 'called_strike').values; o['hb'] = (ds == 'hit_by_pitch').values; o['wh'] = ds.isin({'swinging_strike','swinging_strike_blocked','foul_tip'}).values; o['ip'] = (ds == 'hit_into_play').values; o['ok'] = (ds.isin(SW | TK)).values
    o['auto'] = ds.isin({'automatic_ball'}).values; o['ev'] = ev.map({'walk': 1, 'intent_walk': 2, 'strikeout': 3, 'strikeout_double_play': 3, 'hit_by_pitch': 4, 'home_run': 5}).fillna(ev.ne('').astype(int) * 6).values.astype('i1'); o['trunc'] = (ev == 'truncated_pa').values
    o['park'] = np.array(d.home_team.astype(str).tolist(), 'U3'); return {k: (np.asarray(v_).astype(bool) if np.asarray(v_).dtype == object and k != 'park' else np.asarray(v_)) for k, v_ in o.items()}
if __name__ == '__main__':
    J = [(f'{C}/{m["file"]}', m['sha256'], int(k[:4])) for f in sorted(glob.glob(C + '/manifest-sc*.json')) for k, m in json.load(open(f))['months'].items()]
    with ProcessPoolExecutor(2) as p: P = [x for x in p.map(one, J) if x]
    D = {k: np.concatenate([x[k] for x in P]) for k in P[0]}; np.savez(out, **D); print(len(J), 'files, hashes right;', len(D['y']), 'pitches;', {int(y): int((D['y'] == y).sum()) for y in np.unique(D['y'])})
