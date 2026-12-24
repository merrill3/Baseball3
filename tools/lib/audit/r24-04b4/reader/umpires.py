# Question 2: is the umpires' step from 2024 to 2025 real, or a change in what is recorded?      python3 -I umpires.py MLB.npz
import sys, numpy as np
z = np.load(sys.argv[1]); D = {k: z[k] for k in z.files}; W, Rb = .83, 1.45 / 12; Y = range(2021, 2027)
ok = D['ok'] & (D['t'] < 9) & np.isfinite(D['px'] + D['pz'] + D['top'] + D['bot']); D = {k: v[ok] for k, v in D.items()}
take = ~D['sw'] & ~D['hb']; b = D['bot'] - Rb; t = D['top'] + Rb; y = D['y']; mid = (b + t) / 2; half = (t - b) / 2
print('1. Where the recorded place sits against the pitch\'s own path (median, inches): recorded less the path at the plate\'s front | at its middle')
for q in Y: m = y == q; print(f"  {q}: height {12 * np.nanmedian((D['pz'] - D['zf'])[m]):+.2f} | {12 * np.nanmedian((D['pz'] - D['zm'])[m]):+.2f}   side, mean absolute gap {12 * np.nanmedian(abs(D['px'] - D['xf'])[m]):.2f} | {12 * np.nanmedian(abs(D['px'] - D['xm'])[m]):.2f}")
print('2. The recorded zone, feet: top, bottom, height; the same batters from the year before (paired); spread of one batter\'s top within a season')
def bm(q, k): m = y == q; u, i = np.unique(D['bid'][m], return_inverse=True); n = np.bincount(i); s = np.bincount(i, D[k][m]); s2 = np.bincount(i, D[k][m].astype('f8') ** 2); return u, n, s / n, np.sqrt(np.maximum(s2 / n - (s / n) ** 2, 0))
for q in Y:
    o = f'  {q}:'
    for k in ('top', 'bot'):
        u, n, a, sd = bm(q, k); g = n > 300; o += f'  {k} {np.average(a[g], weights=n[g]):.3f} (within a batter {np.median(sd[g]):.3f})'
        if q > 2021: u0, n0, a0, _ = bm(q - 1, k); c, i, j = np.intersect1d(u, u0, return_indices=True); g = (n[i] > 300) & (n0[j] > 300); d = (a[i] - a0[j])[g]; o += f' same batters {12 * d.mean():+.2f} in ± {12 * d.std() / g.sum() ** .5:.2f}'
    print(o)
def cross(x, k, lo=-.45, hi=.45):                                     # where a rate falls through half, and its blur: a logistic in feet
    m = (x > lo) & (x < hi); x, k = x[m].astype('f8'), k[m] * 1.; A = B = 0.; B = -8.
    for _ in range(30):
        p = 1 / (1 + np.exp(-np.clip(A + B * x, -30, 30))); w = p * (1 - p); g = np.array([(k - p).sum(), ((k - p) * x).sum()]); H = np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]]); st = np.linalg.solve(H, g); A += st[0]; B += st[1]
        if abs(st).max() < 1e-7: break
    return 12 * -A / B, -12 / B
midh = abs(D['pz'] - mid) < half - .35; midx = abs(D['px']) < W - .3
print('3. The umpire\'s edge, inches outside the rule book\'s (ball touching), and the blur. The side edges use no recorded zone height; "fixed" top and bottom use one zone for every batter and year')
F = {'side, inside to a batter': lambda: (np.where(D['L'], D['px'], -D['px']) - W, midh), 'side, away': lambda: (-np.where(D['L'], D['px'], -D['px']) - W, midh), 'top, recorded': lambda: (D['pz'] - t, midx), 'bottom, recorded': lambda: (b - D['pz'], midx), 'top, fixed 3.5': lambda: (D['pz'] - 3.5, midx), 'bottom, fixed 1.6': lambda: (1.6 - D['pz'], midx)}
for n, f in F.items(): x, g = f(); print(f'  {n:26s}' + '  '.join('%s %+.2f (%.2f)' % ((q,) + cross(x[take & g & (y == q)], D['cs'][take & g & (y == q)])) for q in Y))
print('   side edge, both, by month (April, May ... September)'); s = abs(D['px']) - W; mo = D['day'].astype('datetime64[D]').astype('datetime64[M]').astype(int) % 12 + 1
for q in Y: print(f'   {q}: ' + ' '.join('%+.2f' % cross(s[m], D['cs'][m])[0] for k in range(4, 10) for m in [take & midh & (y == q) & ((mo == k) | (k == 4) & (mo == 3) | (k == 9) & (mo == 10))]))
print('4. Placebo: do hitters\' swings shift with it? Swings % just off the side (0 to 0.3 ft), middle heights; whiffs there; hit batters per 1,000 pitches 1.0 ft or more inside')
u = np.where(D['L'], D['px'], -D['px']) - W
for q in Y: m = midh & (y == q) & (s > 0) & (s < .3); n = (y == q) & (u > 1); print(f"  {q}: swings {100 * D['sw'][m].mean():.2f}, whiffs {100 * D['wh'][m].sum() / D['sw'][m].sum():.2f}; pitches off the side {100 * m.sum() / (y == q).sum():.2f} %; hit batters {1000 * D['hb'][n].mean():.0f}; mean height of pitches {12 * D['pz'][y == q].mean():.2f} in, spread of place across {12 * D['px'][y == q].std():.2f} in")
print('5. Every home park: side edge 2025 less 2024, inches'); P = np.unique(D['park']); v = []
for p in P:
    g = take & midh & (D['park'] == p)
    if min((g & (y == q)).sum() for q in (2024, 2025)) > 1500: v.append(cross(s[g & (y == 2025)], D['cs'][g & (y == 2025)])[0] - cross(s[g & (y == 2024)], D['cs'][g & (y == 2024)])[0])
v = np.array(v); print(f'  {len(v)} parks: mean {v.mean():+.2f}, spread {v.std(ddof=1):.2f}, moved in {(v < 0).sum()} of {len(v)}')
