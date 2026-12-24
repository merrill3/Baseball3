# Why strikeouts move: how many batters reach two strikes, and how many of those strike out; ours, today and the point, beside MLB 2024-25.   SCR=.. python3 kwhy9.py PIT_DIR SEEDS HEAD BUILD
from lib9 import *
dr, sd, *arms = sys.argv[1:]; lo, hi = map(int, sd.split('-')); K = ['strikeouts %', 'swinging', 'looking', 'reach two strikes %', 'strike out from there %', 'in play before two strikes %', '2-strike pitches a batter there', '2-strike: swing %', 'miss a swing %', 'foul a swing %', 'in play a swing %', 'looking a take %']
def one(x, k, sw, wh, fo, ip, pa, cs):
    n = pa.sum(); s2 = x == 2; g = np.r_[True, pa[:-1]]; ab = np.cumsum(g) - 1; two = np.bincount(ab, s2) > 0; t = s2 & sw; tk = s2 & ~sw; return [100 * k.sum() / n, 100 * (k & sw).sum() / n, 100 * (k & ~sw).sum() / n, 100 * two.sum() / n, 100 * k.sum() / two.sum(), 100 * (ip & ~s2).sum() / n, s2.sum() / two.sum(), 100 * t.sum() / s2.sum(), 100 * wh[t].mean(), 100 * fo[t].mean(), 100 * ip[t].mean(), 100 * cs[tk].mean()]
z = np.load(S + '/mine.npz'); m = np.isin(z['y'], (2024, 2025)); a = {k: z[k][m] for k in ('c', 'k', 'sw', 'wh', 'foul', 'ip', 'pa', 'cs')}; print('%-34s' % 'MLB 2024-25', ' '.join('%s' % '' for _ in ())); M = one(a['c'] % 3, a['k'], a['sw'], a['wh'], a['foul'], a['ip'], a['pa'], a['cs']); R = {}
for n in arms:
    r = []
    for s in range(lo, hi + 1): x = eng(dr, n, [s], swings=False); r.append(one(x['s'], x['evt'] == 3, x['sw'], x['wh'], x['foul'], x['ip'], x['pa'], x['cs_']))
    R[n] = np.array(r)
print('%-34s %8s' % ('', 'MLB'), ' '.join('%8s' % n for n in arms), '   change (se)')
for i, k in enumerate(K): d = R[arms[-1]][:, i] - R[arms[0]][:, i]; print('%-34s %8.2f' % (k, M[i]), ' '.join('%8.2f' % R[n][:, i].mean() for n in arms), '   %+.2f (%.2f)' % (d.mean(), d.std(ddof=1) / len(d) ** .5))
