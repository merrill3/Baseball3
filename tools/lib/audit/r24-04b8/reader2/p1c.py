# Point 1, third part: the gate's number (two strikes less fewer, a miss less MLB's chance at that place, type and count) split in three: the same hitter in the same zone and class (what the ladder reads), where swings go with two strikes, who swings. Two orders, since the split depends on it.
#   SCR=SCRATCH python3 p1c.py SEEDS(305-316)
from com import *; import joblib; a, z = map(int, sys.argv[1].split('-')); SD = list(range(a, z + 1)); m = joblib.load(S + '/m-wh-0-0-all.joblib'); W = {}
for k in ('MLB', 'head', 'point'): d = mlb([2024, 2025]) if k == 'MLB' else eng(k, SD); d = sub(d, d['sw']); d['r'] = d['wh'] - m.predict_proba(X(d))[:, 1]; d['cell'] = d['az'] * 3 + d['cl']; W[k] = d
def win(k, r, t):                                                            # pooled two-less-fewer inside groups k
    i = np.unique(k, return_inverse=True)[1]; n1, n0 = np.bincount(i, t), np.bincount(i, ~t); g = (n1 > 0) & (n0 > 0); h = n1[g] * n0[g] / (n1 + n0)[g]; return 100 * (h * (np.bincount(i, r * t)[g] / n1[g] - np.bincount(i, r * ~t)[g] / n0[g])).sum() / h.sum()
def parts(d): t = d['s'] == 2; al = win(d['t'] * 0, d['r'], t); hi = win(d['bid'], d['r'], t); ce = win(d['cell'], d['r'], t); bo = win(d['bid'] * 100 + d['cell'], d['r'], t); return np.array([al, bo, hi - bo, al - hi, ce - bo, al - ce])
print('                 the gate\'s number | same hitter, same zone and class | who first: where, who | the other order: who, where'); o = {}
for k, d in W.items(): o[k] = parts(d); print(f'{k:6s}', ' '.join('%+.2f' % x for x in o[k]))
for k in ('head', 'point'): v = np.array([parts(sub(W[k], W[k]['seed'] == s)) for s in SD]); print(f'{k} less MLB', ' '.join('%+.2f' % x for x in o[k] - o['MLB']), ' se', ' '.join('%.2f' % x for x in v.std(0, ddof=1) / len(SD) ** .5))
print('MLB by year', ' | '.join('%d ' % y + ' '.join('%+.2f' % x for x in parts(d)) for y in (2024, 2025) for d in [sub(W['MLB'], W['MLB']['y'] == y)]))
print('the residual by zone (heart, shadow in, shadow out, chase, waste), fewer / two strikes, and the share of swings there with fewer / two')
for k, d in W.items(): t = d['s'] == 2; print(f'{k:6s}', '  '.join('%+.1f/%+.1f (%.0f/%.0f %%)' % (100 * d['r'][q & ~t].mean(), 100 * d['r'][q & t].mean(), 100 * q[~t].mean(), 100 * q[t].mean()) for z_ in range(5) for q in [d['az'] == z_]))
