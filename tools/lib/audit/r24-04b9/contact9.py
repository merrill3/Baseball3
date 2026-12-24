# Balls in play off the zone and in it (the architect's third condition for the fifth foul number): how many, how hard, how high, pop-ups, grounders, hits, home runs, wOBA. Printed, not judged.   SCR=.. python3 contact9.py PIT_DIR SEEDS ARM [ARM ..]
#   Hits a ball in play count every ball in play, home runs too; se is over seasons. MLB's row: 2024 and 2025, if the file of pitches holds exit speeds.
from lib9 import *
dr, sd = sys.argv[1:3]; lo, hi = map(int, sd.split('-')); K = ['per 100 swings', 'exit speed', 'hard, 95+ %', 'launch angle', 'pop-ups %', 'grounders %', 'hits %', 'home runs %', 'wOBA']
def one(a, s):
    x = eng(dr, a, [s], swings=False); off = x['e'] > 0; r = []; w = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0])
    for z in (off, ~off): b = z & x['ip'] & np.isfinite(x['ev']); v, l, e = x['ev'][b], x['la'][b], x['evt'][b]; r.append([100 * (z & x['ip']).sum() / (z & x['sw']).sum(), v.mean(), 100 * (v >= 95).mean(), l.mean(), 100 * (l > 50).mean(), 100 * (l < 10).mean(), 100 * np.isin(e, (4, 5, 6, 7)).mean(), 100 * (e == 7).mean(), w[np.minimum(e, 10)].mean()])
    return r
def mlbrow():                                                          # the file holds MLB's exit speeds and results, not launch angles
    z, q = np.load(S + '/mine.npz'), np.load(S + '/mlbx.npz'); m = np.isin(z['y'], (2024, 2025)) & z['ok'] & (z['t'] < 8) & np.isfinite(z['px'] + z['z'] + z['top'] + z['bot']); e = np.maximum(abs(z['px']) - HW, np.maximum(z['bot'] - RB - z['z'], z['z'] - z['top'] - RB)) > 0; o = []; w = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0])
    for k in (e, ~e): b = m & k & z['ip']; v, t = q['ev'][b], q['evt'][b]; g = np.isfinite(v) & (v > 0); o.append([100 * b.sum() / (m & k & z['sw']).sum(), v[g].mean(), 100 * (v[g] >= 95).mean(), np.nan, np.nan, np.nan, 100 * np.isin(t, (4, 5, 6, 7)).mean(), 100 * (t == 7).mean(), w[np.minimum(t, 10)].mean()])
    return o
ML = mlbrow()
R = {a: np.array([one(a, s) for s in range(lo, hi + 1)]) for a in sys.argv[3:]}
for i, n in enumerate(('off the zone', 'in the zone')):
    print('\n%-14s' % n, ' '.join('%-17s' % k for k in K))
    print('%-14s' % 'MLB', ' '.join('%-17s' % ('' if v != v else ('%.3f' if k == 'wOBA' else '%.2f') % v) for k, v in zip(K, ML[i])))
    for a, r in R.items(): m, e = r[:, i].mean(0), r[:, i].std(0, ddof=1) / len(r) ** .5; print('%-14s' % a, ' '.join('%-17s' % (('%.3f (%.3f)' if k == 'wOBA' else '%.2f (%.2f)') % (x, y)) for k, x, y in zip(K, m, e)))
