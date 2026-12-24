# MLB's pitches at the plate, 2024 to 2026: every swing with what 4b12 needs.   python3 -I read12.py CACHE_DIR OUT.npz     (regular season, no bunts; each batter-season's own zone; my own reader, not 4b9b's)
import sys, glob, gzip, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
TY = dict(FF=0, SI=1, FC=2, SL=3, ST=4, CU=5, KC=5, CS=5, SV=5, CH=6, FS=7, FO=7)
K = dict(gm='game_pk', bid='batter', pid='pitcher', b='balls', s='strikes', px='plate_x', z='plate_z', top='sz_top', bot='sz_bot', spd='release_speed', ext='release_extension', ivb='ivb', hb='hb', vaa='vaa', haa='haa', ev='launch_speed', la='launch_angle', bs='bat_speed', sl='swing_length', md='miss_distance', aa='attack_angle', ad='attack_direction', tilt='swing_path_tilt', dep='intercept_ball_minus_batter_pos_y_inches', side='intercept_ball_minus_batter_pos_x_inches', hcx='hc_x', hcy='hc_y', dre='delta_run_exp', xw='estimated_woba_using_speedangle')
def one(f):
    d = pd.read_csv(gzip.open(f), sep='\t', low_memory=False, usecols=[*K.values(), 'stand', 'p_throws', 'pitch_type', 'description', 'events', 'bunt']); y = int(f.split('pitches-')[1][:4]); o = d.description.fillna('').astype(str)
    A = {k: pd.to_numeric(d[v], errors='coerce').to_numpy('f8') for k, v in K.items()}; A = {k: v.astype('f4') if k not in ('gm', 'bid', 'pid') else np.nan_to_num(v).astype('i4') for k, v in A.items()}; n = len(d)
    A.update(y=np.full(n, y, 'i2'), t=d.pitch_type.map(TY).fillna(-1).to_numpy('i1'), wh=o.isin(['swinging_strike', 'swinging_strike_blocked', 'foul_tip']).values, foul=(o == 'foul').values, ip=(o == 'hit_into_play').values, L=(d.stand == 'L').values, tl=(d.p_throws == 'L').values, hr=(d.events == 'home_run').values, hit=d.events.isin(['single', 'double', 'triple', 'home_run']).values)
    ok = (pd.to_numeric(d.bunt, errors='coerce').fillna(0) == 0).values & (A['t'] >= 0) & np.isfinite(A['px'] + A['z'] + A['spd']); g = pd.DataFrame(dict(b=A['bid'], t=A['top'], o=A['bot']))
    return {k: v[ok] for k, v in A.items()}
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as P: R = list(P.map(one, sorted(glob.glob(sys.argv[1] + '/pitches-*.gz'))))
    A = {k: np.concatenate([r[k] for r in R]) for k in R[0]}; g = pd.DataFrame(dict(y=A['y'], b=A['bid'], t=A['top'], o=A['bot'])).groupby(['y', 'b']); A['top'], A['bot'] = g.t.transform('median').to_numpy('f4'), g.o.transform('median').to_numpy('f4')
    A['h'] = ((A['z'] - (A['top'] + A['bot']) / 2)).astype('f4'); sw = A['wh'] | A['foul'] | A['ip']; print(len(sw), 'pitches,', sw.sum(), 'swings;', 'run value by type a 100 pitches:', ' '.join('%.2f' % (100 * np.nanmean(A['dre'][A['t'] == t])) for t in range(8)))
    s = {k: v[sw] for k, v in A.items()}; np.savez(sys.argv[2], **s)
    for k in ('bs', 'ev', 'aa', 'dep', 'md'): print(k, 'known: misses %.3f fouls %.3f in play %.3f' % tuple(np.isfinite(s[k][s[q]]).mean() for q in ('wh', 'foul', 'ip')))
