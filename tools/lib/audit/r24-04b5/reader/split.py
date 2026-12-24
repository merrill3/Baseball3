# What moves for whom: league, by pitch type, batter's side, platoon, starters and relievers, sharp and wild pitchers, two strikes. Ours on every season recorded, MLB 2024 to 2026.   python3 -I split.py LIBDIR MLB.npz SEASONS_DIR SEEDS
import sys; sys.path.insert(0, sys.argv[1]); from lib import *
seeds = [int(x) for x in sys.argv[4].split(',')]; E = {a: eng(sys.argv[3], a, seeds) for a in ('today', 'point')}; M = mlb(sys.argv[2], [2024, 2025, 2026]); S = {'today': E['today'], 'point': E['point'], 'MLB': M}
WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, .9, 0], 'f4'); M['jl'] = None
M['ibb'] = M['ibb'] | M['trunc']; g = M['gm'].astype('i8') * 1000 + M['ab']                                     # starters: the first pitcher of each half of each game
k = M['gm'].astype('i8') * 100 + M['inn']; first = {}
key = np.round(M['gm']).astype('i8'); o = np.lexsort((M['ab'], key)); 
side = {}
import collections; sp = set(); seen = collections.defaultdict(set); i1 = np.nonzero(M['inn'] == 1)[0]; _, ix = np.unique(M['gm'][i1].astype('i8') * 10 ** 7 + M['pid'][i1], return_index=True); c = collections.defaultdict(list)
for i in i1[ix]: c[int(M['gm'][i])].append((int(M['ab'][i]), int(M['pid'][i])))
# in the 1st inning: the first pitcher seen, and the next one who isn't on the same side is taken as the pitcher of the bottom half (a reliever in the 1st is rare)
for q, v in c.items(): sp.update((q, p) for _, p in sorted(v)[:2])
u, inv = np.unique(M['gm'].astype('i8') * 10 ** 7 + M['pid'], return_inverse=True); M['sp'] = np.array([(int(x // 10 ** 7), int(x % 10 ** 7)) in sp for x in u])[inv]
def third(d):                                                         # pitchers in thirds: ours by Command's scatter; MLB's by walks (each pitcher-season's own, 200 batters or more), so read MLB only as a check of size
    if d is M: return None
    q = np.quantile(d['sd'], [1 / 3, 2 / 3]); return np.searchsorted(q, d['sd'])
def row(d, m):
    p = m & d['pa'] & (~d['ibb'] if d is M else True); n = p.sum(); e = d['evt']; ks = m & (e == 3); r = lambda a, b: 100 * a.sum() / max(1, b.sum()); ff = m & (d['c'] == 0)
    return [r(p & (e == 1), p), r(p & (e == 3), p), r(p & (e == 2), p), 1000 * WV[e[p]].mean(), r(ks & d['cs'], ks), r(m & d['off'] & d['sw'], m & d['off']), r(m & d['zone'] & d['sw'], m & d['zone']), r(m & d['zone'], m), r(m & d['wh'], m & d['sw']), r(m & d['cs'], m & d['tk']), r(ff & d['sw'], ff)]
H = ['BB%', 'K%', 'HBP%', 'wOBA', 'looking', 'chase', 'zswing', 'zone%', 'whiff', 'called', '1st sw']; print(' ' * 26 + ''.join(f'{h:>9s}' for h in H))
one = lambda d: np.ones(len(d['c']), bool); th = {a: third(d) for a, d in S.items()}
C = [('all', one)] + [(T[t], lambda d, t=t: d['t'] == t) for t in range(8)] + [('left-handed batters', lambda d: d['sl']), ('right-handed batters', lambda d: ~d['sl']), ('same side', lambda d: d['sl'] == d['tl']), ('other side', lambda d: d['sl'] != d['tl']), ('LHB against LHP', lambda d: d['sl'] & d['tl']), ('LHB against RHP', lambda d: d['sl'] & ~d['tl']), ('RHB against LHP', lambda d: ~d['sl'] & d['tl']), ('RHB against RHP', lambda d: ~d['sl'] & ~d['tl']), ('starters', lambda d: d['sp'] > 0), ('relievers', lambda d: d['sp'] == 0)]
R = {}
for n, f in C:
    for a, d in S.items(): R[n, a] = row(d, f(d)); print(f'{n if a == "today" else "":20s}{a:6s}' + ''.join(f'{v:9.2f}' for v in R[n, a]))
print('\npitchers by Command, sharpest third to wildest (pitches in thirds)')
for q, n in enumerate(['sharp', 'middle', 'wild']):
    for a in ('today', 'point'): print(f'{n if a == "today" else "":20s}{a:6s}' + ''.join(f'{v:9.2f}' for v in row(S[a], th[a] == q)))
print('\nhow the same seasons differ, point less today, seed by seed (mean, standard error): BB K HBP wOBA looking chase')
X = np.array([[np.subtract(row(E['point'], E['point']['seed'] == s), row(E['today'], E['today']['seed'] == s))[[0, 1, 2, 3, 4, 5]]] for s in seeds])[:, 0]; print(X.mean(0).round(2), (X.std(0, ddof=1) / len(seeds) ** .5).round(2))
