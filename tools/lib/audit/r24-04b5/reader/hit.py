# Hit batters: by side, by how far inside, by the pitcher's walks. MLB 2021 to 2026.   python3 -I hit.py LIBDIR MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[4].split(',')]; E = {a: eng(sys.argv[3], a, seeds) for a in ('today', 'point')}; Y = {y: mlb(sys.argv[2], [y]) for y in range(2021, 2027)}; cat = lambda ds: {k: np.concatenate([d[k] for d in ds]) for k in ds[0]}
M = cat(list(Y.values())); 
for d in E.values(): d['ibb'] = np.zeros(len(d['c']), bool); d['trunc'] = d['ibb']; d['y'] = d['seed']
hb = lambda d, m: 100 * (m & d['pa'] & (d['evt'] == 2)).sum() / (m & d['pa'] & ~d['ibb'] & ~d['trunc']).sum(); same = lambda d: d['sl'] == d['tl']
print('hit batters, % of batters faced: same side, other side, ratio'); 
for n, d in [*Y.items(), *E.items()]: a, b = hb(d, same(d)), hb(d, ~same(d)); print(f'  {n}  {a:.2f}  {b:.2f}  {a / b:.2f}')
S = {'today': E['today'], 'point': E['point'], 'MLB': M}; lad = [0, .3, .6, .9, 1.2, 1.5, 9]; print('\nshare of pitches this far past the inside edge, per 1,000 (hit batters among them, %), feet', lad)
for w, f in (('same', same), ('other', lambda d: ~same(d))):
    for n, d in S.items(): m = f(d); u = d['u'][m] - HW; k = np.histogram(u, lad)[0]; h = np.histogram(u[d['hb'][m]], lad)[0]; print(f'  {w:6s}{n:6s}' + '  '.join('%6.1f (%4.1f)' % (1000 * a / m.sum(), 100 * b / max(a, 1)) for a, b in zip(k, h)), ' hits a 1,000 pitches %.2f' % (1000 * d['hb'][m].mean()))
print('\nby type: hit batters a 1,000 pitches, same side / other side')
for t in range(8): print('  ', T[t], '   '.join('%s %.1f / %.1f' % (n, *[1000 * d['hb'][(d['t'] == t) & f].mean() for f in (same(d), ~same(d))]) for n, d in S.items()))
print('\nhit batters by the pitcher\'s walks (pitcher-seasons of 200 batters or more, thirds by walks in his odd games, hit batters in his even games), and the slope: % of HBP a point of BB%')
for n, d in S.items():
    p = d['pa'] & ~d['ibb'] & ~d['trunc']; k = d['y'].astype('i8') * 10 ** 7 + d['pid']; u, i = np.unique(k, return_inverse=True); odd = d['gm'] % 2; f = lambda m: np.bincount(i, m & p, len(u)); N, B = [f(odd == o) for o in (1, 0)], [f((odd == o) & (d['evt'] == 1)) for o in (1, 0)]; Hh = [f((odd == o) & (d['evt'] == 2)) for o in (1, 0)]
    ok = (N[0] + N[1] >= 200) & (N[0] > 60) & (N[1] > 60); r = lambda a, b: a[ok] / b[ok]; x, y = r(B[0], N[0]), r(Hh[1], N[1]); q = np.searchsorted(np.quantile(x, [1 / 3, 2 / 3]), x); tb, th = (B[0] + B[1])[ok] / (N[0] + N[1])[ok], (Hh[0] + Hh[1])[ok] / (N[0] + N[1])[ok]
    cv = lambda a, b: np.cov(a, b)[0, 1]; b1, b2 = B[0][ok] / N[0][ok], B[1][ok] / N[1][ok]; h1, h2 = Hh[0][ok] / N[0][ok], Hh[1][ok] / N[1][ok]; c = (cv(b1, h2) + cv(b2, h1)) / 2; vb, vh = cv(b1, b2), cv(h1, h2)
    print(f'  {n:6s} n {ok.sum():5d}   thirds ' + ' / '.join('%.2f' % (100 * Hh[1][ok][q == j].sum() / N[1][ok][q == j].sum()) for j in range(3)) + '   plain r %.2f, true r %.2f, slope (noise removed) %.3f, true spread of HBP%% %.2f, of BB%% %.2f' % (np.corrcoef(tb, th)[0, 1], c / (vb * vh) ** .5, c / vb, 100 * vh ** .5, 100 * vb ** .5))
