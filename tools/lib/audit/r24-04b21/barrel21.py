# What squaring the ball up pays: hitters with a point more of squared-up balls (80 % of the most the swing could give), bat speed held, against the whole exit speed curve and the results; split halves, so luck in one half can't pay in the other.   SCR=.. python3 barrel21.py
from lib21 import *
def read(d, lab, lo=150):
    ok = d['ip'] & np.isfinite(d['ev'] + d['bs'] + d['la']); b = {k: d[k][ok] for k in ('ev', 'bs', 'la', 'hs', 'gm', 'hr', 'hit', 'ef', 't')}; half = (b['gm'].astype(np.int64) * 2654435761 >> 7) & 1; hu, h = np.unique(b['hs'], return_inverse=True); n = np.array([np.bincount(h[half == i], minlength=len(hu)) for i in (0, 1)]); keep = n.min(0) >= lo / 2; H_ = len(hu)
    M = lambda v, i: np.bincount(h[half == i], v[half == i].astype(float), minlength=H_) / np.maximum(1, n[i]); P = {}
    names = {'exit speed, mean': b['ev'], 'homers a 100 balls': 100. * b['hr'], 'hits a 100 balls': 100. * b['hit'], 'runs a 100 balls (.45 a hit, 1.1 more a homer)': 100 * (.7 * b['hit'] + .85 * b['hr']), 'launch, mean': b['la'], 'balls past 45 degrees or under -20, %': 100. * ((b['la'] > 45) | (b['la'] < -20)), '8 to 32 degrees, %': 100. * ((b['la'] > 8) & (b['la'] < 32)), 'squared up at 8 to 32 degrees, % of balls': 100. * ((b['ef'] >= .8) & (b['la'] > 8) & (b['la'] < 32)), 'squared up elsewhere, % of balls': 100. * ((b['ef'] >= .8) & ~((b['la'] > 8) & (b['la'] < 32))), 'exit speed of those not squared up': None}
    sq = 100. * (b['ef'] >= .8); S2 = [M(sq, i)[keep] for i in (0, 1)]; B2 = [M(b['bs'], i)[keep] for i in (0, 1)]; w = 1 / (1 / n[0][keep] + 1 / n[1][keep]); Y = {k: [M(v, i)[keep] for i in (0, 1)] for k, v in names.items() if v is not None}
    Y['exit speed of those not squared up'] = [(np.bincount(h[(half == i) & (sq == 0)], b['ev'][(half == i) & (sq == 0)], minlength=H_) / np.maximum(1, np.bincount(h[(half == i) & (sq == 0)], minlength=H_)))[keep] for i in (0, 1)]
    o = np.lexsort((b['ev'], h, half)); st = [np.concatenate([[0], np.cumsum(n[i])])[:-1] + (0 if i == 0 else n[0].sum()) for i in (0, 1)]; se = b['ev'][o]
    for p in (10, 25, 50, 75, 90): Y[f'exit speed, {p}th'] = [np.interp(0, [0], [0]) + se[np.clip((st[i] + p / 100 * (n[i] - 1)).astype(int), 0, len(se) - 1)][keep] for i in (0, 1)]
    def iv(ix):
        out = {}
        for k, y in Y.items():
            num = den = 0; A = np.zeros((3, 3)); c = np.zeros(3)
            for i in (0, 1): Z = np.column_stack([np.ones(len(ix)), S2[1 - i][ix], B2[1 - i][ix]]) * w[ix][:, None]; X = np.column_stack([np.ones(len(ix)), S2[i][ix], B2[i][ix]]); A += Z.T @ X; c += Z.T @ y[i][ix]
            out[k] = np.linalg.solve(A, c)[1]
        return out
    allx = np.arange(keep.sum()); R = iv(allx); g = np.random.default_rng(3); bs = [iv(g.choice(allx, len(allx))) for _ in range(120)]; sd = {k: np.std([x[k] for x in bs]) for k in R}; r = np.corrcoef(S2[0], S2[1])[0, 1]; true = (np.cov(S2[0], S2[1])[0, 1]) ** .5; print(f'{lab}: {keep.sum()} hitter-seasons; squared-up share {sq.mean():.1f} %, a real SD between hitters {true:.2f} points, halves agree r {r:.2f}'); return R, sd
a, sa = read(mlb(), 'MLB'); O = ours('u1'); b, sb = read(O, 'ours', 100); print('\nfor one point more of squared-up balls, bat speed held (error)            MLB             ours   ours / MLB')
for k in ['exit speed, mean'] + [f'exit speed, {p}th' for p in (10, 25, 50, 75, 90)] + [k for k in a if not k.startswith('exit speed, ')]: print('  %-62s %+7.3f (%.3f) %+7.3f (%.3f)   %5.2f' % (k, a[k], sa[k], b[k], sb[k], b[k] / a[k]))
