# Architect's check on 617: does MLB's own pitch tracking show drag growing as the ball slows, and by what power?
# Reads the ruled pitch files (outside the repository). Run: python3 -I dragspeed617.py /root/b3-audit/ruled
# For each pitch: the drag's pull along the path, a_d = -(a - g).v / |v| at mid-flight, and k = a_d / v^2 (drag coefficient times air's density, up to a constant).
# Then log k against log v, with the game taken out (the day's air), all pitches and inside each kind, with spin and movement held.
import sys, glob, gzip, numpy as np, pandas as pd
d = sys.argv[1]
use = ['game_pk', 'pitch_type', 'release_speed', 'release_spin_rate', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'pfx_x', 'pfx_z']
out = []
for yr in (2024, 2025, 2026):
    fr = pd.concat([pd.read_csv(f, sep='\t', usecols=use, low_memory=False) for f in sorted(glob.glob(d + '/pitches-%d-*.tsv.gz' % yr))])
    for c in use[2:]: fr[c] = pd.to_numeric(fr[c], errors='coerce')
    fr = fr.dropna(subset=use[2:] + ['pitch_type'])
    # time from y = 50 ft to the plate's front (17/12 ft), constant acceleration
    a, b, c = 0.5 * fr.ay, fr.vy0, 50 - 17 / 12
    t = (-b - np.sqrt(b * b - 4 * a * c)) / (2 * a)
    vx, vy, vz = fr.vx0 + fr.ax * t / 2, fr.vy0 + fr.ay * t / 2, fr.vz0 + fr.az * t / 2
    v = np.sqrt(vx * vx + vy * vy + vz * vz)
    ad = -(fr.ax * vx + fr.ay * vy + (fr.az + 32.174) * vz) / v
    fr['v'] = v / 1.46667; fr['k'] = ad / (v * v)
    fr['mov'] = np.sqrt(fr.pfx_x ** 2 + fr.pfx_z ** 2)
    fr = fr[(fr.k > 0.0005) & (fr.k < 0.004) & (fr.v > 60) & (fr.v < 104)]
    fr['lk'] = np.log(fr.k); fr['lv'] = np.log(fr.v)
    print('\n== %d: %d pitches; k mean %.6f, sd %.6f' % (yr, len(fr), fr.k.mean(), fr.k.std()))
    def slope(g, xs):
        # the game's mean taken out of every column
        cols = ['lk'] + xs
        z = g[cols] - g.groupby('game_pk')[cols].transform('mean')
        X = z[xs].values; y = z['lk'].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta; n = len(y)
        cov = np.linalg.inv(X.T @ X) * (res @ res) / (n - len(xs) - g.game_pk.nunique())
        return beta, np.sqrt(np.diag(cov))
    fr['spin'] = fr.release_spin_rate / 1000
    b1, e1 = slope(fr, ['lv']); print('all kinds, log k on log v: power %.3f (%.3f)   [drag ~ v^(2%+.3f)]' % (b1[0], e1[0], b1[0]))
    b2, e2 = slope(fr, ['lv', 'spin', 'mov']); print('  with spin (1000 rpm) and movement (ft) held: power %.3f (%.3f); spin %+.3f, movement %+.3f' % (b2[0], e2[0], b2[1], b2[2]))
    for pt, g in fr.groupby('pitch_type'):
        if len(g) < 20000: continue
        b3, e3 = slope(g, ['lv', 'spin', 'mov'])
        print('  %-3s n %7d  v %5.1f (sd %.1f)  k %.6f  power inside the kind %.3f (%.3f)' % (pt, len(g), g.v.mean(), g.v.std(), g.k.mean(), b3[0], e3[0]))
    # the whole shape: k by mid-flight speed, the game's mean taken out, relative to 90-92 mph
    z = fr.lk - fr.groupby('game_pk').lk.transform('mean')
    bins = [60, 70, 74, 78, 82, 86, 90, 94, 98, 104]
    m = z.groupby(pd.cut(fr.v, bins)).agg(['mean', 'count'])
    ref = m['mean'].iloc[5]
    print('  k by speed (mph), of 100 at 86-90:', ' '.join('%s %.1f' % (str(i.left) + '-' + str(i.right), 100 * np.exp(r['mean'] - ref)) for i, r in m.iterrows()))
    # fastballs only (four-seamers): one kind, a wide span of speed between pitchers
    g = fr[fr.pitch_type == 'FF']; z = g.lk - g.groupby('game_pk').lk.transform('mean')
    m = z.groupby(pd.cut(g.v, [80, 84, 86, 88, 90, 92, 94, 98])).mean()
    print('  four-seamers, k by speed of 100 at 88-90:', ' '.join('%.1f' % (100 * np.exp(x - m.iloc[3])) for x in m))
