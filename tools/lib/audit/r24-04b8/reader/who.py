# Which hitters and pitchers the swinging strikeouts over MLB's come from.   python3 who.py MINE.npz PIT_DIR SEEDS ARMS
# Rates a batter (no bunts, no intentional walks), MLB 2024-25: by role and by thirds (players of 200 batters or more, sorted by their own rate in even games, read in odd games, so luck doesn't sort them).
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib8 import rec
z = np.load(sys.argv[1]); m = np.isin(z['y'], (2024, 2025)) & ~z['bunt'] & ~z['ibb']; M = {k: z[k][m] for k in ('y', 'gm', 'ab', 'pn', 'bid', 'pid', 'c', 'wh', 'cs', 'pa', 'sw', 'k', 'sl', 'tl', 'ok')}; M['pid'] = M['pid'] * 10 + M['y'] % 10; M['bid'] = M['bid'] * 10 + M['y'] % 10
import pandas as pd
f = pd.DataFrame(dict(g=M['gm'], p=M['pid'], a=M['ab'], h=0)); i = z['tl']; half = pd.Series(M['pid']).groupby([M['gm']]).transform('size'); first = f.sort_values('a').groupby('g')['p']; s = set(zip(f.g[first.cumcount() == 0], f.p[first.cumcount() == 0])); second = f.sort_values('a').drop_duplicates(['g', 'p']); second = second[second.groupby('g').cumcount() < 2]; st = set(zip(second.g, second.p)); M['sp'] = np.fromiter(((a, b) in st for a, b in zip(M['gm'], M['pid'])), bool, len(M['pid'])); M['ks'] = M['wh'] & (M['c'] % 3 == 2) & M['ok']; M['kl'] = M['cs'] & (M['c'] % 3 == 2) & M['ok']; M['same'] = M['sl'] == M['tl']; M['gg'] = M['gm']
def table(d):
    o = {}; pa = d['pa'] * 1.
    for n, q in (('all', pa > -1), ('starters', d['sp'] == 1), ('relievers', d['sp'] == 0), ('same side', d['same']), ('other side', ~d['same'])): o[n] = 100 * d['ks'][q].sum() / pa[q].sum(), 100 * d['kl'][q].sum() / pa[q].sum(), pa[q].sum() / pa.sum()
    for w in ('bid', 'pid'):
        u, i = np.unique(d[w], return_inverse=True); e = d['gg'] % 2 == 0; n = np.bincount(i, pa); N0, N1 = np.bincount(i, pa * e), np.bincount(i, pa * ~e); K0, K1 = np.bincount(i, d['ks'] * e), np.bincount(i, d['ks'] * 1. * ~e); L1 = np.bincount(i, d['kl'] * 1. * ~e); ok = (n >= 200) & (N0 > 0); r = np.where(ok, K0 / np.maximum(N0, 1), np.nan); j = np.flatnonzero(ok); j = j[np.argsort(r[j])]; cw = np.cumsum(N1[j]) / N1[j].sum()
        for t in range(4): q = j[(cw > t / 4) & (cw <= (t + 1) / 4)]; o[('hitters' if w == 'bid' else 'pitchers') + f', quarter {t + 1}'] = 100 * K1[q].sum() / N1[q].sum(), 100 * L1[q].sum() / N1[q].sum(), N1[q].sum() / pa.sum()
        q = ~ok; o[('hitters' if w == 'bid' else 'pitchers') + ' under 200'] = 100 * np.bincount(i, d['ks'] * 1.)[q].sum() / n[q].sum(), 100 * np.bincount(i, d['kl'] * 1.)[q].sum() / n[q].sum(), n[q].sum() / pa.sum()
    return o
R = {'MLB 24-25': table(M)}
for a in sys.argv[4].split(','):
    X = []
    for s in sys.argv[3].split(','):
        d = rec(sys.argv[2], a, [int(s)]); d['ks'] = d['wh'] & (d['s'] == 2); d['kl'] = d['cs'] & (d['s'] == 2); d['same'] = d['sl'] == d['tl']; d['gg'] = d['gm'].astype(int); d['bid'] = d['bid'].astype('i8') * 1000 + int(s); d['pid'] = d['pid'].astype('i8') * 1000 + int(s); X.append({k: d[k] for k in ('pa', 'sp', 'ks', 'kl', 'same', 'gg', 'bid', 'pid')})
    R[a] = table({k: np.concatenate([x[k] for x in X]) for k in X[0]})
print('swinging | looking, % of batters (share of batters)'); print(' ' * 22 + ''.join(f'{a:>26s}' for a in R))
for n in R['MLB 24-25']: print(f'{n:22s}' + ''.join('%26s' % ('%.2f | %.2f (%.0f %%)' % (r[n][0], r[n][1], 100 * r[n][2])) for r in R.values()))
