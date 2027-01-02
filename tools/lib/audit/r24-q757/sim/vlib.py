# Checker's own simulation of 757's pass rule. Counts and fitted numbers only.
# Only NM, G, GS, ST (names and groups) come from the packet's lib757.
import sys, numpy as np
sys.path.insert(0, '/home/user/Baseball3/tools/lib/audit/r24-07b2g13')
from lib757 import NM, G, GS, ST
W = '/root/w'
NR = len(NM)
SETS = ['all', '2024', '2025', '2026', 'even', 'odd', 'input', 'judged']
YK = ['2024', '2025', '2026']
_P = np.load(W + '/p757.npy')
PV = {k: _P[0][i] for i, k in enumerate(SETS)}      # way 1
PV2 = {k: _P[1][i] for i, k in enumerate(SETS)}     # way 2
BOOT = {k: np.load(W + '/b757-%s.npy' % k) for k in ['judged'] + YK}
DEV = {k: v - v.mean(0) for k, v in BOOT.items()}   # a set's resampled rows about their own mean

# families of form P (indices into the 129 rows)
FAM = [('A fair by step', range(0, 9)), ('A fouls 25 up by step', range(9, 18)), ('A fair by kind', range(18, 27)), ('A fouls by kind', range(27, 36)),
       ('B SD', range(36, 45)), ('B middle half', range(45, 54)), ('C squared up', [54]), ('C foul speeds', range(55, 71)),
       ('D 25th', range(71, 80)), ('D 50th', range(80, 89)), ('D 75th', range(89, 98)), ('D 90th', range(98, 107)),
       ('E hard balls a game', range(107, 111)), ('E launch shares', range(111, 120)),
       ('F d spread', range(120, 124)), ('F mph an inch', range(124, 127)), ('F correlation', [127]), ('F mph for 10 deg', [128])]
FAM = [(n, np.array(list(i))) for n, i in FAM]
assert sorted(np.concatenate([i for _, i in FAM]).tolist()) == list(range(NR))
for n, i in FAM:
    assert len(set(G[i])) == 1 and G[i][0] == n[0]
IC = np.arange(55, 71)
ID = np.arange(71, 107)
ORDER = [0, 3, 1, 2, 4, 5]   # A, D, B, C, E, F


class Layout:
    """The rows a form judges: a straight map of the 129 rows, its groups and families."""
    def __init__(s, level):
        if level:
            L = np.eye(NR)
            for i in (ID, IC):
                L[np.ix_(i, i)] -= 1.0 / len(i)
            a = np.zeros((2, NR)); a[0, ID] = 1.0 / len(ID); a[1, IC] = 1.0 / len(IC)
            s.L = np.vstack([L, a]); s.G = np.append(G, ['D', 'C'])
            s.fam = FAM + [('D level', np.array([NR])), ('C foul speed level', np.array([NR + 1]))]
            s.names = ['%s %s, %s' % r for r in NM] + ['D level, all 36', 'C foul speed level, all 16']
        else:
            s.L = np.eye(NR); s.G = G.copy(); s.fam = FAM; s.names = ['%s %s, %s' % r for r in NM]
        s.n = len(s.G)
        s.gi = [np.flatnonzero(s.G == g) for g in GS]
        s.size = [len(i) for i in s.gi]
        s.famof = np.zeros(s.n, int)
        for f, (_, i) in enumerate(s.fam):
            s.famof[i] = f
        s.nf = len(s.fam)
        s.famn = np.bincount(s.famof, minlength=s.nf)
        d = {k: v @ s.L.T for k, v in DEV.items()}
        s.sJ = d['judged'].std(0, ddof=1)
        s.sy = np.stack([d[k].std(0, ddof=1) for k in YK])
        s.svar = (s.sy ** 2).mean(0)          # one season's sampling variance
        s.Y = np.stack([PV[k] for k in YK]) @ s.L.T
        s.J1 = PV['judged'] @ s.L.T; s.J2 = PV2['judged'] @ s.L.T

    def t(s, x):
        return x @ s.L.T

    def pool(s, v):   # mean of v over each family's rows, given back row by row
        out = np.zeros(v.shape[:-1] + (s.nf,))
        for f, (_, i) in enumerate(s.fam):
            out[..., f] = v[..., i].mean(-1)
        return out[..., s.famof]


BASE = Layout(False)
SD3 = BASE.Y.std(0, ddof=1)
TAU = np.sqrt(np.maximum(0, SD3 ** 2 - BASE.svar))     # the packet's drift, row by row
TAUP = np.sqrt(BASE.pool(TAU ** 2))                    # the family's pooled drift
UNIT = (BASE.Y - BASE.Y.mean(0)) / np.maximum(np.sqrt(((BASE.Y - BASE.Y.mean(0)) ** 2).sum(0)), 1e-12)   # each row's years, unit length


def world(rng, T, tau=None, ties='mix', jtied=False, seasons='packet', mdrift=False):
    """A right model and MLB, in the 129 rows. Gives J (T,NR), the three years (T,3,NR), the four seasons (T,4,NR)."""
    tau = TAU if tau is None else tau
    pick = lambda k, n=None: DEV[k][rng.integers(0, len(DEV[k]), T if n is None else n)]

    def drift(ny):
        if ties == 'mix':      # one random mix of the three observed year vectors for each made year
            return tau * (rng.standard_normal((T, ny, 3)) @ UNIT)
        if ties == 'none':     # every row drifts by itself
            return tau * rng.standard_normal((T, ny, NR))
        if ties == 'family':   # half of a row's drift variance is one shift common to its family, half its own
            c = rng.standard_normal((T, ny, len(FAM)))
            fo = np.zeros(NR, int)
            for f, (_, i) in enumerate(FAM):
                fo[i] = f
            return tau * (np.sqrt(.5) * c[..., fo] + np.sqrt(.5) * rng.standard_normal((T, ny, NR)))
    dd = drift(3)
    ysamp = np.stack([pick(k) for k in YK], 1)
    Yv = ysamp + dd
    if jtied:   # JUDGED shares its games with the years: all of 2026, and half of 2024 and of 2025 (a half = the year + an independent part of the same size)
        h = [pick(k) * rng.choice([-1., 1.], (T, 1)) for k in YK[:2]]
        Js = .25 * (ysamp[:, 0] + h[0]) + .25 * (ysamp[:, 1] + h[1]) + .5 * ysamp[:, 2]
    else:
        Js = pick('judged')
    J = Js + .25 * dd[:, 0] + .25 * dd[:, 1] + .5 * dd[:, 2]
    if seasons == 'packet':
        ky = [0, 1, 2, 0]
        mo = np.stack([pick(YK[j]) for j in ky], 1)
    else:       # each season one of the three years at random
        ky = rng.integers(0, 3, (T, 4)); mo = np.empty((T, 4, NR))
        for q in range(4):
            for y in range(3):
                m = ky[:, q] == y
                mo[m, q] = pick(YK[y], int(m.sum()))
    if mdrift:
        mo = mo + drift(4)
    return J, Yv, mo


# ---- errors, as each form would work them out from what it is handed ----
def err_plan(lay, Yv, mo):      # the packet's plan: larger of sampling and the years' SD over root n, row by row
    e1 = np.maximum(lay.sJ, Yv.std(-2, ddof=1) / np.sqrt(3))
    e2 = np.maximum(np.sqrt(lay.svar) / 2, mo.std(-2, ddof=1) / 2) if mo is not None else None
    return e1, e2


def err_P(lay, Yv, mo):         # form P: larger of sampling and the family's pooled drift over root n
    t2 = np.maximum(0, Yv.var(-2, ddof=1) - lay.svar)
    e1 = np.maximum(lay.sJ, np.sqrt(lay.pool(t2) / 3))
    e2 = None
    if mo is not None:
        m2 = np.maximum(0, mo.var(-2, ddof=1) - lay.svar)
        e2 = np.maximum(np.sqrt(lay.svar) / 2, np.sqrt(lay.pool(m2) / 4))
    return e1, e2


def zmodel(lay, errf, J, Yv, mo, shift=None):
    Jt, Yt, mt = lay.t(J), lay.t(Yv), lay.t(mo)
    e1, e2 = errf(lay, Yt, mt)
    d = mt.mean(1) - Jt
    if shift is not None:
        d = d + lay.t(shift)
    return d / np.hypot(e1, e2)


def zyear(lay, pooled, Yt):     # each year against the other two; Yt (...,3,n)
    out = []
    for a in range(3):
        b, c = [i for i in range(3) if i != a]
        g2 = (Yt[..., b, :] - Yt[..., c, :]) ** 2
        so2 = lay.sy[b] ** 2 + lay.sy[c] ** 2
        t2 = np.maximum(0, g2 / 2 - so2 / 2)          # the other two's drift (variance)
        if pooled:
            t2 = lay.pool(t2)
            eo = np.maximum(np.sqrt(so2) / 2, np.sqrt(t2 / 2))
        else:
            eo = np.maximum(np.sqrt(so2) / 2, np.sqrt(g2) / 2)
        ea = np.sqrt(lay.sy[a] ** 2 + t2)
        out.append((Yt[..., a, :] - (Yt[..., b, :] + Yt[..., c, :]) / 2) / np.hypot(ea, eo))
    return np.stack(out, -2)


def tally(lay, z):              # rows past two and the largest miss, by group
    a = np.abs(z)
    return np.stack([(a[..., i] > 2).sum(-1) for i in lay.gi], -1), np.stack([a[..., i].max(-1) for i in lay.gi], -1)


def passes(n, x, K, cap):
    return (n <= np.array(K)) & (x <= cap)


def find_k(lay, n, x, cap):
    """k a group = the smallest a right model passes 9 in 10 (None: no k does). Then the raises for all six at once."""
    K0 = []
    for i in range(6):
        k = next((k for k in range(lay.size[i] + 1) if ((n[:, i] <= k) & (x[:, i] <= cap)).mean() >= .9), None)
        K0.append(k)
    Kn = [lay.size[i] if k is None else k for i, k in enumerate(K0)]
    al = lambda K: passes(n, x, K, cap).all(1).mean()
    K = list(Kn); j = 0
    while al(K) < .9 and j < 12:
        K[ORDER[j % 6]] += 1; j += 1
    return K0, Kn, K, j


# ---- wrong models ----
def step_weights():   # the share of balls at each 2-mph step is not among my inputs: a normal of F's own spread (SD of d in cells, row 120), step = d/2 rounded, past 9 out
    from math import erf, sqrt
    s = PV['all'][120]; cdf = lambda v: .5 * (1 + erf(v / s / sqrt(2)))
    w = np.array([cdf(min(x + 1, 9)) - cdf(max(x - 1, -9)) for x in ST]); return w / w.sum()


WT = step_weights()
LINES = [('A fair', range(0, 9)), ('A fouls 25 up', range(9, 18)), ('B SD', range(36, 45)), ('B middle half', range(45, 54))] + [('D %dth' % q, range(71 + 9 * i, 80 + 9 * i)) for i, q in enumerate((25, 50, 75, 90))]


def slope(v, i, w=WT):
    y = v[list(i)]; mx = (w * ST).sum()
    return (w * (ST - mx) * y).sum() / (w * (ST - mx) ** 2).sum()


def slope_shift(frac, w=WT):   # every by-step row of A, B, D at `frac` of MLB's slope about d = 0; A's by-kind rows likewise
    h = np.zeros(NR)
    for _, i in LINES:
        h[list(i)] = -(1 - frac) * slope(PV['all'], i, w) * ST
    for a in range(18, 36, 3):
        h[a:a + 3] = -(1 - frac) * (PV['all'][a + 2] - PV['all'][a]) / 8 * np.array([-4, 0, 4])
    return h


def level_shift(mph):
    h = np.zeros(NR); h[ID] = mph; return h


pc = lambda v: ' '.join('%5.1f' % (100 * x) for x in np.atleast_1d(v))
