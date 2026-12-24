# Part 4, more: whiffs toward the batter and away; and whether a round distance alone would give MLB's whiffs at the corners (arithmetic, no season).   python3 inside.py PACK.npz PIT_DIR ARM ...
from lib3 import *
pk, pit, arms = sys.argv[1], sys.argv[2], sys.argv[3:]; D = {'MLB 24-25': mlb(pk, (2024, 2025)), 'MLB 21-23': mlb(pk, (2021, 2022, 2023))} | {a: engine([f'{pit}/{a}-{s}.pit' for s in range(104, 110)]) for a in arms}
E = [-9, -.83, -.53, -.28, 0, .28, .53, .83, 1.0, 1.13, 1.43, 9]; LB = ['away >7in', 'away 4-7', 'away 0-4', 'in zone, away', '', '', '', 'in zone, in', 'in 0-2', 'in 2-4', 'in 4-7', 'in >7']
print('at the heights of the zone, by feet from the middle of the plate toward the batter (edge at 0.83): whiffs a swing %; fouls a contact %; wOBA in play; share of all swings %')
E = np.array([-1.43, -1.13, -.83, -.53, -.18, .18, .53, .83, 1.13, 1.43]); H = ['<-1.43'] + [f'{a:.2f}' for a in E]
print(' ' * 12 + ''.join(f'{h:>8s}' for h in H) + '   (each column starts there)')
for n, d in D.items():
    k = np.searchsorted(E, d['u']); m = (d['bb_'] <= 0); sw = m & d['sw']; ct = m & np.isin(d['o'], (3, 4)); ip = m & (d['o'] == 4); N = len(E) + 1; f = lambda v, q: np.bincount(k[q], v[q] * 1., N) / np.maximum(1, np.bincount(k[q], minlength=N))
    print(f'{n:12s}' + ''.join(f'{100 * x:8.1f}' for x in f(d['o'] == 2, sw)) + '\n      fouls ' + ''.join(f'{100 * x:8.1f}' for x in f(d['o'] == 3, ct)) + '\n      wOBA  ' + ''.join(f'{1000 * x:8.0f}' for x in f(d['w'], ip)) + '\n      share ' + ''.join(f'{100 * x:8.1f}' for x in np.bincount(k[sw], minlength=N) / d['sw'].sum()))
print('\nby type, off the plate by up to 0.3 ft at the zone\'s heights: toward the batter | away'); print(' ' * 12 + ''.join(f'{t:>7s}' for t in T) + '  |' + ''.join(f'{t:>7s}' for t in T))
for n, d in D.items(): m = (d['bb_'] <= 0) & d['sw'] & (d['a'] > 0) & (d['a'] <= .3); print(f'{n:12s}' + '  |'.join(''.join(f"{100 * (d['o'] == 2)[m & (d['t'] == t) & ((d['u'] > 0) == s)].mean():7.1f}" for t in range(8)) for s in (True, False)))
M = D['MLB 24-25']; tm = tables(M, 'W')
print("\nMLB's whiffs only on one side of the plate, the rest ours: walks, strikeouts, wOBA x1000")
for a in arms:
    d = D[a]; te = tables(d); K = keys(d)[0]; c = d['c']; n = np.bincount(c, minlength=12); r = {p: at(te, K, p) for p in 'USWFCH'}; wm = at(tm, K, 'W')
    def go(W_): m = lambda v: np.bincount(c, v, 12) / n; tk, ct = 1 - r['S'], r['S'] * (1 - W_); h = m(tk * r['H']); x = m(ct * (1 - r['F'])); return chain(m(tk * (1 - r['H']) * (1 - r['U'])), m(tk * (1 - r['H']) * r['U']) + m(r['S'] * W_), m(ct * r['F']), x, h, m(ct * (1 - r['F']) * r['C']) / x)
    b = go(r['W']); two = (d['a'] > 0) & (d['bb_'] > 0)
    for nm, q in (('inner third and inside, one edge', (d['u'] > .28) & ~two), ('middle, one edge', (abs(d['u']) <= .28) & ~two), ('outer third and away, one edge', (d['u'] < -.28) & ~two), ('off two edges, in', two & (d['u'] > 0)), ('off two edges, away', two & (d['u'] < 0))): print(f'{a:>8s} {nm:34s}' + ''.join(f'{x:+8.2f}' for x in (go(np.where(q, wm, r['W'])) - b)[[0, 1, 3]]))
print("\nour whiffs off two edges if whiffs hung on a round distance instead of the box's (our own whiffs by distance off one edge, by type), %: just off two | inside a corner")
for a in arms:
    d = D[a]; lo = np.minimum(d['a'], d['bb_']); one = d['sw'] & (lo < -.5); b = np.arange(-.8, 1.3, .05); G = regions(d); o = []
    cur = []
    for t in range(8):
        m = one & (d['t'] == t); i = np.searchsorted(b, d['e'][m]); n = np.bincount(i, minlength=len(b) + 1); cur.append((np.bincount(i, (d['o'] == 2)[m], len(b) + 1) + 1e-9) / np.maximum(n, 1e-9))
    cur = np.array(cur)
    for R_ in (0, .4, .8, 1.2):
        x = rnd(d, R_); v = cur[d['t'], np.searchsorted(b, x)]; print(f'{a:>8s} radius {R_:3.1f}  ' + ' | '.join(f"{100 * v[G[g] & d['sw']].mean():5.1f}" for g in ('off2', 'inc')) + f"   (MLB 55.6 | 31.0; ours really {100 * (d['o'] == 2)[G['off2'] & d['sw']].mean():.1f} | {100 * (d['o'] == 2)[G['inc'] & d['sw']].mean():.1f})")
