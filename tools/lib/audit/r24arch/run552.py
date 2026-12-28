# The outside answer on runners (gemini/runners.md), tested on Savant's 90-ft running splits (batters, home to first; 2024, 2025).
# Usage: python3 -I run552.py SPLITS_DIR SPRINT_DIR     (Savant's files stay outside the repository)
import sys, glob, numpy as np, pandas as pd
sd, pd_ = sys.argv[1], sys.argv[2]
r = pd.concat([pd.read_csv(f, encoding='utf-8-sig').assign(y=f[-8:-4]) for f in sorted(glob.glob(sd + '/rs-*.csv'))])
s = pd.concat([pd.read_csv(f, encoding='utf-8-sig').assign(y=f[-8:-4]) for f in sorted(glob.glob(pd_ + '/sprint-202[45].csv'))])
r = r.merge(s[['player_id', 'y', 'sprint_speed', 'competitive_runs']], on=['player_id', 'y'])
r = r[r.competitive_runs.astype(float) >= 30]
c = ['seconds_since_hit_%03d' % d for d in range(0, 95, 5)]
r[c] = r[c].apply(pd.to_numeric, errors='coerce'); r = r.dropna(subset=c); r['v'] = r.sprint_speed.astype(float)
print('player-seasons', len(r), '| sprint speed 10th 50th 90th', np.percentile(r.v, [10, 50, 90]).round(1))
def ours(d, v, v0=0, a=20):
    dA = (v * v - v0 * v0) / (2 * a)
    return (np.sqrt(v0 * v0 + 2 * a * d) - v0) / a if d <= dA else (v - v0) / a + (d - dA) / v
def expo(d, v, v0, tau):  # v(t) = v - (v - v0) e^(-t/tau): seconds to cover d
    t = np.linspace(0, 8, 8001); x = v * t - (v - v0) * tau * (1 - np.exp(-t / tau)); return float(np.interp(d, x, t))
print('\nMLB batters: speed in each stretch as a share of the same runner\'s sprint speed (10th 50th 90th percentile of player-seasons)')
for d0, d1 in ((5, 10), (10, 15), (15, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 70), (70, 80), (80, 90)):
    sh = (d1 - d0) / (r['seconds_since_hit_%03d' % d1] - r['seconds_since_hit_%03d' % d0]) / r.v
    print('  %2d to %2d ft: %s' % (d0, d1, ' '.join('%.3f' % x for x in np.percentile(sh, [10, 50, 90]))))
print('\nSeconds lost to getting up to speed (time over a stretch, less the stretch at sprint speed): MLB batters 10th 50th 90th; ours (20 ft/s a second, from rest); an exponential start with tau .95 and .60')
for d0, d1 in ((0, 90), (10, 90), (15, 90), (20, 90), (30, 90)):
    lost = r['seconds_since_hit_%03d' % d1] - r['seconds_since_hit_%03d' % d0] - (d1 - d0) / r.v
    v = 27.5; o = ours(d1, v) - ours(d0, v) - (d1 - d0) / v
    e = [expo(d1, v, 0, t) - expo(d0, v, 0, t) - (d1 - d0) / v for t in (.95, .60)]
    print('  %2d to %2d ft: MLB %s | ours %.2f | tau .95: %.2f  tau .60: %.2f' % (d0, d1, ' '.join('%.2f' % x for x in np.percentile(lost, [10, 50, 90])), o, e[0], e[1]))
print('\nBy sprint speed (thirds): seconds lost 10 to 90 ft, and 20 to 90 ft (50th)')
r['g'] = pd.qcut(r.v, 3, labels=['slow', 'mid', 'fast'])
for g, x in r.groupby('g', observed=True):
    print('  %s (%.1f ft/s): %.2f  %.2f' % (g, x.v.median(), (x.seconds_since_hit_090 - x.seconds_since_hit_010 - 80 / x.v).median(), (x.seconds_since_hit_090 - x.seconds_since_hit_020 - 70 / x.v).median()))
print('\nA runner on first, 27.5 ft/s, 16 ft off at contact, 0.22 s to start: seconds to second base (74 ft), started at v0 ft/s')
for v0 in (0, 3, 5, 8):
    print('  v0 %d: ours %.2f | tau .60: %.2f | tau .95: %.2f | at sprint speed all the way %.2f' % (v0, .22 + ours(74, 27.5, v0), .22 + expo(74, 27.5, v0, .6), .22 + expo(74, 27.5, v0, .95), .22 + 74 / 27.5))
