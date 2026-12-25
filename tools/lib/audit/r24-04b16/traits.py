# Step 4b16: what do MLB's hitters' holes go with? Swing traits (2024 to 2026), pitches held. SKL=.. python3 -I traits.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
TR = ['attack_angle', 'bat_speed', 'swing_length', 'swing_path_tilt', 'attack_direction']
d = load('mlb', ['batter', 'A', 'tc', 'h', 's', 'release_speed', 'strikes', 'whiff', 'pm', 'pc', 'C', 'lhb', 'same', 'sz_top', 'sz_bot'] + TR, '2024-2026')
ch = d[d.C >= 0].assign(c=lambda x: 100. * (x.swing == 1) - 100 * x.pc).groupby(['batter', 'y']).c.mean()
zt = d.groupby(['batter', 'y']).agg(top=('sz_top', 'mean'), bot=('sz_bot', 'mean'), l=('lhb', 'mean'))
d = d[d.swing == 1]; n = d.groupby(['batter', 'y']).size(); r = 100. * (d.whiff == 1) - 100 * d.pm
ids, ys, S, N = sums(d, 'batter', 'A', r, n); q = N.sum((0, 1)); q /= q.sum(); k = 60; num, den = within(S, N, k); C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); H = sym(P @ C @ P.T)
key = [d.y, d.tc, pd.cut(d.s, [-9, -.7, -.23, .23, .7, 9]), pd.cut(d.h, [-9, 0, .33, .66, 1, 9]), pd.cut(d.release_speed, [0, 78, 84, 88, 92, 95, 120]), d.strikes == 2]
ok = d.bat_speed >= 50; X = {}
for t in TR: z = d[t].where(ok); X[t] = (z - z.groupby(key, observed=True).transform('mean')).groupby([d.batter, d.y]).mean()
X = pd.DataFrame(X); X['zone top (tall)'] = zt.top; X['zone bottom'] = zt.bot; X['left-handed'] = zt.l.gt(.5) * 1.; X['switch'] = zt.l.between(.05, .95) * 1.; X['chases'] = ch
ix = pd.MultiIndex.from_arrays([ids, ys]); X = X.reindex(ix); ok = X.notna().all(axis=1).values; ids, ys, S, N, num, den = ids[ok], ys[ok], S[ok], N[ok], num[ok], den[ok]; X = X[ok]; X = X - X.groupby(level=1).transform('mean'); sdx = X.std(); Z = (X / sdx).values; nm = list(X)
m = S / np.maximum(N, 1); g = N / (N + k); m = m - (g * m).sum(0) / g.sum(0)
C = sym(num.sum(0) / den.sum(0)); v, b, P = split(C, q); H = sym(P @ C @ P.T); D = np.sqrt(q); ev, V = np.linalg.eigh(H * np.outer(D, D)); V = V[:, np.argsort(-ev)]
V[:, 0] *= np.sign(V[0, 0]); print(len(ids), 'hitter-seasons, holes', round(size(H, q), 2), 'raw spreads of the traits', sdx.round(2).to_dict())
def wls(X_, y, w): A = np.linalg.pinv(X_.T @ (X_ * w[:, None])); return A @ (X_.T @ (w * y)), A
def clust(X_, y, w, i):
    be, A = wls(X_, y, w); e = y - X_ @ be; u, inv = np.unique(i, return_inverse=True); U = np.zeros((len(u), X_.shape[1])); np.add.at(U, inv, X_ * (w * e)[:, None]); return be, np.sqrt(np.diag(A @ U.T @ U @ A))
full = S.sum(1) / N.sum(1); full = full - (g.sum(1) * full).sum(0) / g.sum(1).sum(0); W = N.sum((1, 2)).clip(0, 1200)
own = full @ P.T; nm12 = AN
print('\npoints of misses for one SD of the trait, others held, by kind (kind 1: + = fast high worse, slow low better)')
for a in range(2):
    sc = own @ (D * V[:, a]) ; tv = (V[:, a] @ (H * np.outer(D, D)) @ V[:, a]); s1 = np.sqrt(tv)
    be, se = clust(Z, sc / s1, W, ids); hb = [(m[:, h] @ P.T) @ (D * V[:, a]) for h in (0, 1)]
    r2 = np.mean([(W * (Z @ wls(Z, hb[h], W)[0]) * hb[1 - h]).sum() / W.sum() for h in (0, 1)]) / tv
    print(f'kind {a+1}: told by the traits together {100*r2:.0f} %;  in SDs of the kind: ' + ', '.join(f'{x} {y:+.2f} ({z:.2f})' for x, y, z in zip(nm, be, se)))
    for j, x in enumerate(nm): r1 = np.mean([(W * (Z[:, [j]] @ wls(Z[:, [j]], hb[h], W)[0]) * hb[1 - h]).sum() / W.sum() for h in (0, 1)]) / tv; print(f'     {x} alone: {100*r1:.0f} %', end='')
    print()
def told(cols):
    t = 0
    for h in (0, 1):
        o1, o2 = m[:, h] @ P.T, m[:, 1 - h] @ P.T; Zc = Z[:, cols]; gg = np.sqrt(g[:, h] * g[:, 1 - h])
        for c in range(12): w = gg[:, c]; be, _ = wls(Zc, o1[:, c], w); t += q[c] * (w * (Zc @ be) * o2[:, c]).sum() / w.sum() / 2
    return 100 * t / (q * np.diag(H)).sum()
print('\nall 12 cells: share of the holes told by every trait %.0f %%; by attack angle alone %.0f, bat speed %.0f, swing length %.0f, tilt %.0f, zone %.0f, side %.0f' % (told(list(range(len(nm)))), told([0]), told([1]), told([2]), told([3]), told([5, 6]), told([7, 8])))
print('\nattack angle and the rest, points of misses a SD, others held, each cell: ' ); G = np.column_stack([clust(Z, own[:, c], W, ids)[0] for c in range(12)]); E = np.column_stack([clust(Z, own[:, c], W, ids)[1] for c in range(12)])
print(pd.DataFrame(G, nm, nm12).round(1).to_string()); print('errors about', E.mean(1).round(2))
