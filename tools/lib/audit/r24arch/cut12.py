# Outside answer 12's first check, on MLB alone (Savant's pitch files with bat tracking; the architect's copies, outside the repository).
# Three cells (the hitter named first): RvL sliders, LvR curves, RvR curves, and four-seamers beside. Direction: plus is the pull side.
# python3 -I cut12.py DIR 2024,2025
import sys, glob
import numpy as np, pandas as pd
d, yrs = sys.argv[1], sys.argv[2].split(',')
use = ['stand', 'p_throws', 'strikes', 'pitch_type', 'release_speed', 'plate_x', 'plate_z', 'description', 'bat_speed', 'attack_direction',
       'intercept_ball_minus_batter_pos_y_inches']
D = pd.concat([pd.read_csv(f, sep='\t', usecols=use, low_memory=False) for y in yrs for f in sorted(glob.glob('%s/pitches-%s-*.tsv.gz' % (d, y)))])
D = D.rename(columns={'intercept_ball_minus_batter_pos_y_inches': 'place', 'attack_direction': 'dir'})
for _c in ('strikes', 'release_speed', 'plate_x', 'plate_z', 'bat_speed', 'dir', 'place'): D[_c] = pd.to_numeric(D[_c], errors='coerce')
D = D[D.description.isin(['foul', 'hit_into_play']) & D.dir.notna() & D.place.notna() & D.bat_speed.notna()]
D['fair'] = D.description == 'hit_into_play'
kind = {'SL': 'slider', 'ST': 'slider', 'SV': 'slider', 'CU': 'curve', 'KC': 'curve', 'FF': 'four'}
D['kind'] = D.pitch_type.map(kind); D = D[D.kind.notna()]
D['pair'] = D.stand + 'v' + D.p_throws
print(yrs, len(D), 'touched balls with bat tracking; the sign of direction against place, by hand:',
      {h: round(float(np.corrcoef(D[D.stand == h].place, D[D.stand == h].dir)[0, 1]), 2) for h in 'RL'})
q = lambda s, p: np.percentile(s, p) if len(s) else float('nan')
cells = [('RvL', 'slider'), ('LvR', 'curve'), ('RvR', 'curve'), ('RvR', 'four'), ('LvR', 'four')]
def slope(s):
    if len(s) < 200: return float('nan')
    return float(np.polyfit(s.place, s.dir, 1)[0])
for pair, k in cells:
    c = D[(D.pair == pair) & (D.kind == k)]
    print('\n%s %s: %d touched; swings under 60 mph %.1f of 100 (fouls %.1f, fair %.1f); fouls %.0f of 100' % (pair, k, len(c), 100 * (c.bat_speed < 60).mean(),
          100 * (c[~c.fair].bat_speed < 60).mean(), 100 * (c[c.fair].bat_speed < 60).mean(), 100 * (~c.fair).mean()))
    print('  direction 10 50 90, and place 10 50 90, and degrees an inch (a straight line):')
    for nm, s in (('all touched', c), ('60 mph up', c[c.bat_speed >= 60]), ('under 60', c[c.bat_speed < 60]), ('fair', c[c.fair]), ('fair, 60 up', c[c.fair & (c.bat_speed >= 60)]),
                  ('foul', c[~c.fair]), ('foul, 60 up', c[~c.fair & (c.bat_speed >= 60)])):
        print('    %-12s %6d | %+6.1f %+6.1f %+6.1f | %5.1f %5.1f %5.1f | %.3f' % (nm, len(s), q(s.dir, 10), q(s.dir, 50), q(s.dir, 90), q(s.place, 10), q(s.place, 50), q(s.place, 90), slope(s)))
    print('  by strikes: direction 10 50 90 | place 10 50 90 | the same on swings 60 mph up | share under 60')
    for st in (0, 1, 2):
        s = c[c.strikes == st]; f = s[s.bat_speed >= 60]
        print('    %d strikes %6d | %+6.1f %+6.1f %+6.1f | %5.1f %5.1f %5.1f | %+6.1f %+6.1f %+6.1f | %5.1f %5.1f %5.1f | %4.1f' % (st, len(s), q(s.dir, 10), q(s.dir, 50), q(s.dir, 90),
              q(s.place, 10), q(s.place, 50), q(s.place, 90), q(f.dir, 10), q(f.dir, 50), q(f.dir, 90), q(f.place, 10), q(f.place, 50), q(f.place, 90), 100 * (s.bat_speed < 60).mean()))
    print('  degrees an inch by where met (swings 60 mph up; middle of the direction in each band, then the step between bands over the inches between their middles):')
    f = c[c.bat_speed >= 60]; prev = None; out = []
    for lo, hi in ((0, 20), (20, 25), (25, 30), (30, 36), (36, 42), (42, 99)):
        s = f[(f.place >= lo) & (f.place < hi)]
        if len(s) < 100: continue
        cur = (float(s.place.median()), float(s.dir.median()))
        out.append('%d-%d: %+.1f' % (lo, hi, cur[1]) + ('' if prev is None else ' (%.2f)' % ((cur[1] - prev[1]) / (cur[0] - prev[0]))))
        prev = cur
    print('    ' + '  '.join(out))
print('\nDegrees an inch by the pitch\'s speed (swings 60 mph up, met 22 to 40 in; every pair and kind of pitch together, then fair balls only):')
A = pd.concat([pd.read_csv(f, sep='\t', usecols=use, low_memory=False) for y in yrs for f in sorted(glob.glob('%s/pitches-%s-*.tsv.gz' % (d, y)))])
A = A.rename(columns={'intercept_ball_minus_batter_pos_y_inches': 'place', 'attack_direction': 'dir'})
for _c in ('strikes', 'release_speed', 'plate_x', 'plate_z', 'bat_speed', 'dir', 'place'): A[_c] = pd.to_numeric(A[_c], errors='coerce')
A = A[A.description.isin(['foul', 'hit_into_play']) & A.dir.notna() & A.place.notna() & (A.bat_speed >= 60) & (A.place >= 22) & (A.place < 40)]
for lo, hi in ((70, 76), (76, 80), (80, 84), (84, 88), (88, 92), (92, 96), (96, 105)):
    s = A[(A.release_speed >= lo) & (A.release_speed < hi)]; f = s[s.description == 'hit_into_play']
    print('  %3d to %3d mph %7d | %.3f | fair %.3f | m8\'s rule would give %.3f' % (lo, hi, len(s), slope(s), slope(f), 1.513 * ((lo + hi) / 2 / 88) ** .55))
