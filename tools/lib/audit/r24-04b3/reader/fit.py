# One round of the crude fit: from an arm's own seasons, the next levers.   python3 fit.py MLB_DIR PIT_DIR ARM LEVERS_IN.json LEVERS_OUT.json PARTS(U,S,Z) [YEAR for umpire and zone, 2025] [YEARS for swings, 2024,2025] [--count]  (--count: the umpire's level at B's, only the count's part)
# U: 3 numbers (level, a ball, a strike). S: the 24 numbers of CPU.swing.line and .take. Z: the 12 of CPU.pitch.zone. Our curves are moved, MLB's rate at our pitches' places is the target.
import sys, json; from lib5 import *
md, pd, arm, fi, fo, parts = sys.argv[1:7]; r = [a for a in sys.argv[7:] if a[0] != '-']; YU = [int(x) for x in (r[0] if r else '2025').split(',')]; YS = [int(x) for x in (r[1] if len(r) > 1 else '2024,2025').split(',')]
L = json.load(open(fi)); E = engine(pd, arm); c = E['c']; sg = lambda x: 1 / (1 + np.exp(-x)); rnd = lambda r_: np.where((E['dx'] > -r_) & (E['dz'] > -r_), np.hypot(np.maximum(E['dx'] + r_, 0), np.maximum(E['dz'] + r_, 0)) - r_, E['e'])
LINE = [[-0.07, 0.01, 0.19], [-0.07, 0.04, 0.19], [-0.08, -0.02, 0.17], [-0.3, -0.05, 0.14]]; TAKE = [[0.44, 0.1, 0.009], [0.22, 0.1, 0.009], [0.25, 0.03, 0.009], [0.8, 0.1, 0.009]]; pr = lambda n, v: print(f'{n:34s}' + ' '.join(f'{x:7.3f}' for x in np.ravel(v)))
if 'U' in parts:
    U = mlb(md, YU); t = E['tk']; q = like(U, E, lambda d: d['o'] == 1, U['tk'], t); y = (E['o'][t] == 1).astype(float); e = rnd(L['PITCH.callRound'])[t]; ct = c[t]; b, s = E['b'][t], E['s'][t]; now = L['PITCH.callOut'] + L.get('PITCH.callBall', 0) * b + L.get('PITCH.callStrike', 0) * s; d = np.zeros(12); w = np.zeros(12)
    p = sg((now - e) / .085); off = np.bincount(ct, y - p, 12)                                   # what framing and rounding add
    for i in range(12):
        m = ct == i; lo, hi = -.4, .4
        for _ in range(30): x = (lo + hi) / 2; g = sg((x - e[m]) / .085).sum() + off[i] - q[m].sum(); lo, hi = (lo, x) if g > 0 else (x, hi)
        d[i] = x; pp = sg((x - e[m]) / .085); w[i] = (pp * (1 - pp)).sum()
    A = np.c_[np.ones(12), np.repeat(range(4), 3), np.tile(range(3), 4)]; k = np.linalg.lstsq(A * np.sqrt(w)[:, None], d * np.sqrt(w), rcond=None)[0]; pr('edge each count needs, feet', d); pr('three numbers give', A @ k); 
    if '--count' in sys.argv: k[0] = L['PITCH.callOut'] - np.average((A @ np.r_[0, k[1:]]), weights=w); print('the count only: the average edge stays')
    L.update({'PITCH.callOut': round(k[0], 4), 'PITCH.callBall': round(k[1], 4), 'PITCH.callStrike': round(k[2], 4)}); print({x: L[x] for x in L if x.startswith('PITCH.call')})
if 'S' in parts:
    M = mlb(md, YS); al = np.ones(len(c), bool); q = like(M, E, lambda d: d['sw'], M['o'] < 9, al); q[E['o'] == 6] = 0; ln = np.array(L.get('CPU.swing.line', LINE), float); tk = np.array(L.get('CPU.swing.take', TAKE), float) * L.pop('CPU.swing.takeAll', 1); L['CPU.swing.takeAll'] = 1; e = rnd(L.get('CPU.swing.eyeRound', 0)); g = np.arange(-1.2, 1.6, .04)
    for i in range(12):
        m = c == i; em, iz = e[m], E['e'][m] <= 0; n = np.bincount(np.searchsorted(g, em), minlength=len(g) + 1); k = np.bincount(np.searchsorted(g, em), E['sw'][m], len(g) + 1); p = (k + .3) / (n + 1); f = np.convolve(np.r_[p[1], p[1:-1], p[-2]], [.25, .5, .25], 'valid'); at = lambda dx: np.interp(em - dx, g[:-1] + .02, f); wi, wo = q[m][iz].sum(), q[m][~iz].sum(); a0 = E['sw'][m][iz].sum() - at(0)[iz].sum(); b0 = E['sw'][m][~iz].sum() - at(0)[~iz].sum(); T = tk[i // 3, i % 3]; best = None
        for dx in np.arange(-.3, .3, .005):
            v = at(dx); vi, vo = v[iz].sum() + a0, v[~iz].sum() + b0; mu = min((1 - 0) / (1 - T), (wi * vi / iz.sum() + wo * vo / (~iz).sum()) / (vi * vi / iz.sum() + vo * vo / (~iz).sum())); er = (mu * vi - wi) ** 2 / iz.sum() ** 2 + (mu * vo - wo) ** 2 / (~iz).sum() ** 2
            if best is None or er < best[0]: best = (er, dx, mu, 100 * (mu * vi - wi) / iz.sum(), 100 * (mu * vo - wo) / (~iz).sum())
        ln[i // 3, i % 3] += best[1]; tk[i // 3, i % 3] = max(0, 1 - best[2] * (1 - T)); print(f'{CNT[i]} line {best[1]:+.3f} -> {ln[i // 3, i % 3]:+.3f}, takes {T:.3f} -> {tk[i // 3, i % 3]:.3f}; left in the zone {best[3]:+.1f}, off it {best[4]:+.1f} points')
    L['CPU.swing.line'] = np.round(ln, 4).tolist(); L['CPU.swing.take'] = np.round(tk, 4).tolist()
if 'T' in parts:                                                       # the 3 numbers of CPU.swing.lineType: each family's swings, all counts together, moved until zone and off are both as near as one shift allows; then S again
    M = mlb(md, YS); q = like(M, E, lambda d: d['sw'], M['o'] < 9, c < 99); e = rnd(L.get('CPU.swing.eyeRound', 0)); g = np.arange(-1.2, 1.6, .04); lt = np.array(L.get('CPU.swing.lineType', [0, 0, 0]), float)
    for f in range(3):
        best = None; mm = (E['g'] == f) & (E['o'] != 6); fs = []
        for i in range(12): m = mm & (c == i); n = np.bincount(np.searchsorted(g, e[m]), minlength=len(g) + 1); k = np.bincount(np.searchsorted(g, e[m]), E['sw'][m], len(g) + 1); p = (k + .3) / (n + 1); fs.append((m, np.convolve(np.r_[p[1], p[1:-1], p[-2]], [.25, .5, .25], 'valid')))
        iz = E['e'] <= 0
        for dx in np.arange(-.25, .25, .01):
            v = np.zeros(len(c)); 
            for m, h in fs: v[m] = np.interp(e[m] - dx, g[:-1] + .02, h) - np.interp(e[m], g[:-1] + .02, h) + E['sw'][m]
            a, b = 100 * (v - q)[mm & iz].mean(), 100 * (v - q)[mm & ~iz].mean(); er = a * a + b * b
            if best is None or er < best[0]: best = (er, dx, a, b)
        lt[f] += best[1]; print(['fastballs', 'breaking', 'off-speed'][f], f'line {best[1]:+.2f} -> {lt[f]:+.2f}; left in the zone {best[2]:+.1f}, off it {best[3]:+.1f}')
    L['CPU.swing.lineType'] = np.round(lt, 3).tolist()
if 'Z' in parts:
    U = mlb(md, YU); r = lambda d: 100 * np.bincount(d['c'], d['e'] <= 0, 12) / np.bincount(d['c'], minlength=12); g = r(U) - r(E); z = np.array(L['CPU.pitch.zone']); L['CPU.pitch.zone'] = np.round(z + g.reshape(4, 3) / 100 / .5, 4).tolist(); pr('zone %, MLB', r(U)); pr('ours less MLB', -g)
json.dump(L, open(fo, 'w')); print('->', fo)
