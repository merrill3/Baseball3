# B/G: binned curves by 1-mph step of bat speed over own mean, depth (3 in.), pitch speed, pitch side held by reweighting to MLB's mix.
import sys; sys.path.insert(0, "/tmp/claude-0/s/436410762147/scratchpad/v750/pay/"); from lib import *
ED = np.arange(-8, 9); QS = (25, 50, 75, 90, 95); NB = 16; NS = 1 + len(QS)
def cells(q): return (np.clip(np.digitize(q.dep.values, np.arange(12, 49, 3)) - 1, -1, 12), np.digitize(q.mph.values, [84, 89, 94]), np.digitize(q.ins.values, [-.304, .168]))
def setup(q, v='d'):
    k, a, s = cells(q); ok = (k >= 0) & (k < 12) & (q[v].values > -8) & (q[v].values <= 8); q = q[ok].reset_index(drop=True)
    q['cell'] = (k[ok] * 4 + a[ok]) * 3 + s[ok]; q['bin'] = np.clip(np.ceil(q[v].values).astype(int) + 7, 0, 15); return q
def wq(x, w, qs):  # x sorted
    c = np.cumsum(w); t = c[-1]; return [x[min(np.searchsorted(c, t * p / 100.), len(x) - 1)] for p in qs]
class Curve:
    def __init__(s, q, y, T, v='d'):
        s.T = T; s.B = []
        for j in range(NB):
            g = q[q.bin == j]; i = np.argsort(g[y].values); s.B.append((g[y].values[i], g.cell.values[i], g.who.values[i] if 'who' in g else None, g[v].values[i]))
    def stats(s, c=None):  # c: multiplicity by batter (bootstrap) or None
        out = np.full((NB, NS + 3), np.nan)
        for j, (x, cell, who, d) in enumerate(s.B):
            m = np.ones(len(x)) if c is None else c[who]
            n = np.bincount(cell, m, len(s.T)); w = m * (s.T / np.maximum(n, 1e-9))[cell] * (n[cell] > 0)
            if w.sum() <= 0: continue
            out[j] = [np.sum(w * x) / w.sum()] + wq(x, w, QS) + [np.sum(w * d) / w.sum(), s.T[n > 0].sum(), w.sum() ** 2 / np.sum(w * w)]
        return out
def slopes(S, k1=2, k2=4, lo=-6, hi=8):  # continuous three-piece line through the bins' values, by statistic
    d = S[:, NS]; g = (d > lo) & (d < hi) & ~np.isnan(S[:, 0]); X = np.column_stack([np.ones(g.sum())] + pieces(d[g], k1, k2)); w = np.sqrt(S[g, NS + 2])
    return np.array([np.linalg.lstsq(X * w[:, None], S[g, i] * w, rcond=None)[0][1:] for i in range(NS)])
def run(q, y, T, mlb_, v='d', draws=120, seed=5):
    C = Curve(q, y, T, v); S = C.stats()
    if mlb_:
        r = np.random.default_rng(seed); nb = q.who.max() + 1; D = [C.stats(np.bincount(r.integers(0, nb, nb), minlength=nb).astype(float)) for _ in range(draws)]
    else: D = [Curve(q[q.y == k], y, T, v).stats() for k in sorted(q.y.unique())]
    D = np.array(D); f = 1 if mlb_ else 1 / np.sqrt(len(D)); E = np.nanstd(D, 0, ddof=1) * f
    SL = {k: (slopes(S, *k), np.nanstd([slopes(x, *k) for x in D], 0, ddof=1) * f) for k in ((2, 4), (0, 4), (3, 5))}
    return S, E, SL
def table(t, S, E, SL, f=sys.stdout):
    print('\n## ' + t, file=f); print('step  n_eff cover | mean (err) | 25th | 50th | 75th | 90th | 95th', file=f)
    for j in range(NB): print('%+d..%+d %6d %.2f | ' % (ED[j], ED[j + 1], S[j, NS + 2], S[j, NS + 1]) + ' | '.join('%.1f (%.1f)' % (S[j, i], E[j, i]) for i in range(NS)), file=f)
    for k, (a, e) in SL.items():
        print('three-piece line through the steps, knots %+d %+d (below | between | past):' % k, file=f)
        for i, nm in enumerate(('mean',) + tuple('%dth' % p for p in QS)): print('   %-5s ' % nm + ' | '.join('%+.2f (%.2f)' % (a[i, p], e[i, p]) for p in range(3)), file=f)
if __name__ == '__main__':
    m0, o0 = mlb(), ours(); m = setup(prep(m0)); o = setup(prep(o0)); od = setup(prep(o0), 'dv')
    T = np.bincount(m.cell, minlength=144).astype(float); T /= T.sum()
    # hitter-and-pitch-adjusted exit speed: take off what the hitter's own mean bat and the pitch's speed give at the ceiling
    for q in (m, o, od): q['eva'] = q.ev - 1.23 * (q.mu - 71.5) - .2116 * (q.mph - 89)
    # ours with the hold-back undone: losses are multiplicative on top, so scale by the ceiling's ratio
    for q in (o, od):
        paid = q.bs - .9 * 1.4 * np.log1p(np.exp((q.dv - 2.1) / 1.4)); q['evn'] = q.ev * (.2242 * .9 * q.mph + 1.2242 * q.bs) / (.2242 * .9 * q.mph + 1.2242 * paid); q['held'] = q.bs - paid
    print('ours: mph of bat held back, mean by stretch of dv (<2, 2-4, 4-6, 6+): ' + ' '.join('%.2f' % od.held[(od.dv > a) & (od.dv <= b)].mean() for a, b in ((-99, 2), (2, 4), (4, 6), (6, 99))))
    print('n: MLB %d ours %d | foul of 100 MLB %.1f ours %.1f' % (len(m), len(o), 100 * (~m.fair).mean(), 100 * (~o.fair).mean()))
    f = open('/tmp/claude-0/s/436410762147/scratchpad/v750/pay/b1.txt', 'w'); R = {}
    for t, q, y, ml, v in (('MLB all touched, exit speed', m, 'ev', True, 'd'), ('ours all touched, paid, by bs over own mean', o, 'ev', False, 'd'), ('ours, paid, by engine dv', od, 'ev', False, 'dv'),
                           ('MLB all touched, adjusted for hitter and pitch speed', m, 'eva', True, 'd'), ('ours adjusted', o, 'eva', False, 'd'), ('ours, hold-back undone, bs', o, 'evn', False, 'd'),
                           ('MLB fair only', m[m.fair].reset_index(drop=True), 'ev', True, 'd'), ('MLB fouls only', m[~m.fair].reset_index(drop=True), 'ev', True, 'd'),
                           ('ours fair only', o[o.fair].reset_index(drop=True), 'ev', False, 'd'), ('ours fouls only (paid)', o[~o.fair].reset_index(drop=True), 'ev', False, 'd'), ('ours as written', o, 'evw', False, 'd')):
        R[t] = run(q, y, T, ml, v); table(t, *R[t], f=f); f.flush()
    pd.to_pickle(R, '/tmp/claude-0/s/436410762147/scratchpad/v750/pay/b1.pkl')
