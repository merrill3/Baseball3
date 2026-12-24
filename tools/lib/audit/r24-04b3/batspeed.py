# Part 1, why: MLB's bat speed, swing length and exit speed by count, each against the same batter's own average on the same type group and place (thirds of the zone or off it).   python3 -I batspeed.py CACHE_DIR
import sys, glob, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C = sys.argv[1]; U = ['batter', 'balls', 'strikes', 'pitch_type', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'bat_speed', 'swing_length', 'attack_angle', 'launch_speed', 'launch_angle', 'description', 'bunt', 'stand']
def rd(f): d = pd.read_csv(f, sep='\t', usecols=U, low_memory=False); return d[(d.bat_speed > 50) & (d.bunt != 1) & (d.balls < 4) & (d.strikes < 3)]
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as p: d = pd.concat([x for x in p.map(rd, sorted(glob.glob(C + '/pitches-2024-*') + glob.glob(C + '/pitches-2025-*'))) if len(x)])
    d['c'] = d.balls.astype(int) * 3 + d.strikes.astype(int); g = d.pitch_type.map(lambda t: 0 if t in ('FF', 'SI', 'FC') else 2 if t in ('CH', 'FS', 'FO') else 1); h = (d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot); x = np.where(d.stand == 'L', d.plate_x, -d.plate_x)
    d['cell'] = g * 25 + np.digitize(h, [0, 1 / 3, 2 / 3, 1]) * 5 + np.digitize(x, [-.83, -.28, .28, .83]); ip = d.description == 'hit_into_play'; print(len(d), 'swings, MLB 2024-25\n' + ' ' * 44 + ''.join(f'{b}-{s}'.rjust(7) for b in range(4) for s in range(3)))
    def rel(v, q, n):
        z = d[q & v.notna()]; w = v[q & v.notna()].astype('f8'); r = w - w.groupby(z.batter).transform('mean'); r = r - r.groupby(z.cell).transform('mean'); a = r.groupby(z.c).agg(['mean', 'std', 'size']); print(f'{n:44s}' + ''.join(f'{m:+7.2f}' for m in a['mean']) + '\n' + 'error'.rjust(44) + ''.join(f'{s / k ** .5:7.2f}' for s, k in zip(a['std'], a['size'])))
    al = pd.Series(True, d.index); rel(d.bat_speed, al, 'bat speed, mph, same batter and place'); rel(d.swing_length, al, 'swing length, ft'); rel(d.launch_speed, ip, 'exit speed in play, mph'); rel(d.launch_angle, ip, 'launch angle in play, degrees'); rel(((d.launch_speed >= 95) * 100.), ip, 'hit 95+ mph, points')
