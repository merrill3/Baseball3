# Part 4: whiffs a swing around the zone's edges, by type and by count, MLB 2024-25 beside the engines; what MLB's rate would add to strikeouts, place by place.   python3 whiffs.py PACK.npz PIT_DIR ARM ...
from lib3 import *
pk, pit, arms = sys.argv[1], sys.argv[2], sys.argv[3:]; D = {'MLB': mlb(pk, (2024, 2025))} | {a: engine([f'{pit}/{a}-{s}.pit' for s in range(104, 110)]) for a in arms}
def reg(d): r = regions(d); lo = np.minimum(d['a'], d['bb_']); e = d['e']; return {'middle': (e <= -.3), 'inside, one edge near': (e > -.3) & (e <= 0) & (lo <= -.3), 'just inside a corner': r['inc'], 'just off one edge': r['off1'], 'just off two edges': r['off2'], 'off one, farther': (e > .3) & (lo <= 0), 'off two, farther': (e > .3) & (lo > 0)}
R = {n: reg(d) for n, d in D.items()}
def tab(title, cols, pick):
    print('\n' + title + '\n' + ' ' * 32 + ''.join(f'{c:>7s}' for c in cols))
    for k in R['MLB']:
        for n, d in D.items(): sw = d['sw'] & R[n][k]; v = [((d['o'] == 2)[m].mean() * 100, m.sum()) for i in range(len(cols)) for m in [sw & pick(d, i)]]; print(f'{k if n == "MLB" else "":24s}{n:>8s}' + ''.join(f'{x:7.1f}' if c >= 100 else '      -' for x, c in v))
print('share of swings, % | whiffs a swing, %')
for k in R['MLB']: print(f'{k:24s}' + ' '.join(f"{n} {100 * (d['sw'] & R[n][k]).sum() / d['sw'].sum():5.1f}" for n, d in D.items()) + ' | ' + ' '.join(f"{n} {100 * (d['o'] == 2)[d['sw'] & R[n][k]].mean():5.1f}" for n, d in D.items()))
tab('by type', T, lambda d, i: d['t'] == i); tab('by count', CNT, lambda d, i: d['c'] == i)
print('\nup, down, in, away, just off that one edge only (whiffs a swing, %)')
for n, d in D.items(): m = R[n]['just off one edge'] & d['sw']; side = d['a'] > 0; print(f'{n:>8s}', ' '.join(f"{w} {100 * (d['o'] == 2)[m & q].mean():.1f}" for w, q in (('up', ~side & d['up']), ('down', ~side & ~d['up']), ('in', side & (d['u'] > 0)), ('away', side & (d['u'] < 0)))))
print("\nMLB's whiffs in one region only, the rest ours: change in walks, strikeouts, wOBA x1000 (fouls a contact unchanged)"); M = D['MLB']; tm = tables(M, 'W')
for a in arms:
    d = D[a]; te = tables(d); K = keys(d)[0]; c = d['c']; n = np.bincount(c, minlength=12); r = {p: at(te, K, p) for p in 'USWFCH'}; wm = at(tm, K, 'W')
    def go(W_): m = lambda v: np.bincount(c, v, 12) / n; tk, ct = 1 - r['S'], r['S'] * (1 - W_); h = m(tk * r['H']); x = m(ct * (1 - r['F'])); return chain(m(tk * (1 - r['H']) * (1 - r['U'])), m(tk * (1 - r['H']) * r['U']) + m(r['S'] * W_), m(ct * r['F']), x, h, m(ct * (1 - r['F']) * r['C']) / x)
    b = go(r['W']); [print(f'{a:>8s} {k:24s}' + ''.join(f'{x:+8.2f}' for x in (go(np.where(q, wm, r['W'])) - b)[[0, 1, 3]])) for k, q in list(R[a].items()) + [('everywhere', np.ones(len(c), bool)), ('0-0 and 1-0 only', (c == 0) | (c == 3))]]
