# Reviewer's own out-of-sample test of the forms for ERR.bases. Counts and scores only.
#   python3 -I -B overfit.py PLAYS.pkl [mine]
import sys, pickle, math, collections, itertools
import numpy as np
K5 = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn']; GRP = {'fumble': 'g', 'wild': 'g', 'catch': 'g', 'dropOut': 'd', 'dropIn': 'd'}
GRP2 = {'fumble': 'f', 'wild': 't', 'catch': 't', 'dropOut': 'd', 'dropIn': 'd'}

def load(path, mine=False):
    if mine:
        return [(k, y, occ, o2, tuple(e)) for k, y, occ, o2, e, *_ in pickle.load(open(path, 'rb')) if k in K5]
    import pandas as pd
    P = pd.read_pickle(path); return [(k, int(y), int(occ), int(o2), tuple(int(v) for v in e)) for k, y, occ, o2, e in zip(P.k, P.y, P.occ, P.o2, P.e)]

def valid(occ, e):
    if not 1 <= e[0] <= 4: return False
    last = e[0]
    for i in range(3):
        if occ >> i & 1:
            if e[i + 1] < max(i + 1, min(4, last + 1)): return False
            last = e[i + 1]
        elif e[i + 1] != 0: return False
    return True
VALID = {occ: [e for e in itertools.product(range(1, 5), *[(range(1, 5) if occ >> i & 1 else (0,)) for i in range(3)]) if valid(occ, e)] for occ in range(8)}

def behind(occ, e, f):
    s = 0
    for b in range(f - 1, 0, -1):
        if occ >> (b - 1) & 1: s = b; break
    forced = all(occ >> (b - 1) & 1 for b in range(1, f))
    return s, e[s], forced

# the runner words' key ladders: each returns a list of keys, most particular first
def lad_session(k, o2, f, b, fo, w): return [(k, f, b, fo, w), (k, f, 'x', fo, w), ('all', f, b, fo, w), ('all', f, 'x', fo, w)]
def lad_group(k, o2, f, b, fo, w): g = GRP[k]; return [(k, f, b, fo, w), (k, f, 'x', fo, w), (g, f, b, fo, w), (g, f, 'x', fo, w), ('all', f, b, fo, w), ('all', f, 'x', fo, w)]
def lad_group3(k, o2, f, b, fo, w): g = GRP2[k]; return [(k, f, b, fo, w), (k, f, 'x', fo, w), (g, f, b, fo, w), (g, f, 'x', fo, w), ('all', f, b, fo, w), ('all', f, 'x', fo, w)]
def lad_grouponly(k, o2, f, b, fo, w): g = GRP[k]; return [(g, f, b, fo, w), (g, f, 'x', fo, w), ('all', f, b, fo, w), ('all', f, 'x', fo, w)]
def lad_nokind(k, o2, f, b, fo, w): return [('all', f, b, fo, w), ('all', f, 'x', fo, w)]
def lad_outs(k, o2, f, b, fo, w): return [(k, o2, f, b, fo, w)] + lad_session(k, o2, f, b, fo, w)
def lad_groupouts(k, o2, f, b, fo, w): g = GRP[k]; return [(k, o2, f, b, fo, w), (k, f, b, fo, w), (k, f, 'x', fo, w), (g, o2, f, b, fo, w), (g, f, b, fo, w), (g, f, 'x', fo, w), ('all', f, b, fo, w), ('all', f, 'x', fo, w)]
LADS = dict(session=lad_session, group=lad_group, group3=lad_group3, grouponly=lad_grouponly, nokind=lad_nokind, outs=lad_outs, groupouts=lad_groupouts)

class Fit:
    def __init__(s, plays, MIN=30):
        s.MIN = MIN; s.J = collections.defaultdict(collections.Counter); s.B = collections.defaultdict(collections.Counter); s.R = collections.defaultdict(collections.Counter); s.cache = {}
        for k, y, occ, o2, e in plays:
            s.J[k, occ, o2][e] += 1; s.J[k, occ][e] += 1
            for q in ((k, occ & 1), (k,), ()): s.B[q][e[0]] += 1
            for f in (1, 2, 3):
                if occ >> (f - 1) & 1:
                    b, w, fo = behind(occ, e, f)
                    for g in {k, GRP[k], GRP2[k], 'all'}:
                        for bb in (b, 'x'):
                            s.R[g, f, bb, fo, w][e[f]] += 1
                            s.R[g, o2, f, bb, fo, w][e[f]] += 1
    def n(s, q): return sum(s.J[q].values()) if q in s.J else 0
    def chain(s, k, occ, o2, lad='session'):
        key = ('c', k, occ, o2 if 'outs' in lad else 0, lad)
        if key in s.cache: return s.cache[key]
        q = next((q for q in ((k, occ & 1), (k,), ()) if sum(s.B[q].values()) >= s.MIN), ()); c = s.B[q]; n = sum(c.values()); D = {(b, 0, 0, 0): v / n for b, v in c.items()}
        for f in (1, 2, 3):
            if not occ >> (f - 1) & 1: continue
            N = collections.defaultdict(float)
            for e, p in D.items():
                b, w, fo = behind(occ, e, f); lo = max(f, w + 1)
                if lo >= 4: c = {4: 1.}
                else:
                    Q = LADS[lad](k, o2, f, b, fo, w); cc = next((s.R[q] for q in Q if q in s.R and sum(s.R[q].values()) >= s.MIN), None)
                    if cc is None: cc = s.R[Q[-1]] if Q[-1] in s.R and sum(s.R[Q[-1]].values()) else None
                    if cc is None: c = {t: 1. / (5 - lo) for t in range(lo, 5)}
                    else: m = sum(cc.values()); c = {t: v / m for t, v in cc.items()}
                for t, x in c.items(): g = list(e); g[f] = t; N[tuple(g)] += p * x
            D = dict(N)
        s.cache[key] = D; return D
    def own(s, k, occ, o2, T, pool=True, lad='session'):
        """own table at T plays, (the outs together at T), else the chain"""
        if s.n((k, occ, o2)) >= T: c = s.J[k, occ, o2]
        elif pool and s.n((k, occ)) >= T: c = s.J[k, occ]
        else: return s.chain(k, occ, o2, lad)
        n = sum(c.values()); return {e: v / n for e, v in c.items()}
    def mix(s, k, occ, o2, m, lad='session'):
        c = s.J[k, occ, o2] if (k, occ, o2) in s.J else {}; n = sum(c.values()); ch = s.chain(k, occ, o2, lad)
        return {e: (c.get(e, 0) + m * ch.get(e, 0)) / (n + m) for e in set(c) | set(ch)}
    def mix2(s, k, occ, o2, m, lad='session'):
        """two levels: own outs state <- outs together <- chain, m pseudo-plays at each level"""
        c1 = s.J[k, occ] if (k, occ) in s.J else {}; n1 = sum(c1.values()); ch = s.chain(k, occ, o2, lad)
        mid = {e: (c1.get(e, 0) + m * ch.get(e, 0)) / (n1 + m) for e in set(c1) | set(ch)}
        c = s.J[k, occ, o2] if (k, occ, o2) in s.J else {}; n = sum(c.values())
        return {e: (c.get(e, 0) + m * mid.get(e, 0)) / (n + m) for e in set(c) | set(mid)}

def forms():
    F = collections.OrderedDict()
    F['(a) chain everywhere'] = lambda t, k, occ, o2: t.chain(k, occ, o2)
    for T in (20, 30, 60, 100, 200, 400): F['(b) own>=%d, outs pooled, chain' % T] = (lambda T: lambda t, k, occ, o2: t.own(k, occ, o2, T))(T)
    for T in (20, 30, 60, 100, 200, 400): F['(b2) own>=%d, chain below' % T] = (lambda T: lambda t, k, occ, o2: t.own(k, occ, o2, T, pool=False))(T)
    for m in (10, 30, 100, 300): F['(c) own counts + %d chain' % m] = (lambda m: lambda t, k, occ, o2: t.mix(k, occ, o2, m))(m)
    for m in (10, 30, 100): F['(c2) two-level mix m=%d' % m] = (lambda m: lambda t, k, occ, o2: t.mix2(k, occ, o2, m))(m)
    for l in ('group', 'group3', 'grouponly', 'nokind', 'outs', 'groupouts'): F['(d) chain, ladder %s' % l] = (lambda l: lambda t, k, occ, o2: t.chain(k, occ, o2, l))(l)
    F['(e) own>=30 pooled, chain group'] = lambda t, k, occ, o2: t.own(k, occ, o2, 30, lad='group')
    F['(f) own + 30 chain-group'] = lambda t, k, occ, o2: t.mix(k, occ, o2, 30, 'group')
    F['(f) own + 30 chain-groupouts'] = lambda t, k, occ, o2: t.mix(k, occ, o2, 30, 'groupouts')
    F['(f) own + 100 chain-groupouts'] = lambda t, k, occ, o2: t.mix(k, occ, o2, 100, 'groupouts')
    return F

def score(P, eps=.02, floor='uniform', MIN=30, years=(2024, 2025, 2026)):
    F = forms(); S = {n: [] for n in F}; meta = []
    for y in years:
        t = Fit([p for p in P if p[1] != y], MIN); test = [p for p in P if p[1] == y]; memo = {}
        for k, yy, occ, o2, e in test:
            meta.append((k, yy, occ, o2))
            for n, f in F.items():
                q = (n, k, occ, o2)
                if q not in memo: memo[q] = f(t, k, occ, o2)
                p = memo[q].get(e, 0.)
                if floor == 'uniform': p = (1 - eps) * p + eps / len(VALID[occ])
                else: p = max(p, eps)
                S[n].append(math.log(p))
    return {n: np.array(v) for n, v in S.items()}, meta

def table(S, meta, sel=None, names=None, base='(a) chain everywhere'):
    m = np.ones(len(meta), bool) if sel is None else np.array([sel(x) for x in meta]); out = []
    for n in (names or S):
        d = (S[n] - S[base])[m]; by = [float(np.mean((S[n] - S[base])[m & np.array([x[1] == y for x in meta])])) for y in (2024, 2025, 2026)]
        out.append('  %-34s score %.4f  less chain %+.4f (%.4f)  by year [%s]' % (n, S[n][m].mean(), d.mean(), d.std(ddof=1) / math.sqrt(len(d)) if len(d) > 1 else 0, ' '.join('%+.4f' % v for v in by)))
    return '\n'.join(out), int(m.sum())

if __name__ == '__main__':
    P = load(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == 'mine'); print('plays', len(P), dict(collections.Counter(p[1] for p in P)), dict(collections.Counter(p[0] for p in P)))
    assert all(valid(p[2], p[4]) for p in P)
    S, meta = score(P); txt, n = table(S, meta); print('\nALL PLAYS n %d, floor: .98 p + .02 / (valid endings of the state)' % n); print(txt)
    txt, n = table(S, meta, lambda x: x[2] > 0); print('\nSOMEBODY ON n %d' % n); print(txt)
    short = ['(b) own>=20, outs pooled, chain', '(b) own>=30, outs pooled, chain', '(b) own>=100, outs pooled, chain', '(b) own>=400, outs pooled, chain', '(c) own counts + 10 chain', '(c) own counts + 30 chain', '(c) own counts + 100 chain', '(d) chain, ladder group', '(d) chain, ladder nokind', '(d) chain, ladder outs', '(d) chain, ladder groupouts', '(f) own + 30 chain-groupouts']
    for k in K5: txt, n = table(S, meta, lambda x: x[0] == k, short); print('\n%s n %d' % (k, n)); print(txt)
    print('\nDOES THE FLOOR DECIDE IT? less chain, all plays')
    for fl, eps in (('uniform', .005), ('uniform', .02), ('uniform', .05), ('uniform', .2), ('hard', 1e-4), ('hard', 1e-3), ('hard', 1e-2)):
        S2, m2 = score(P, eps, fl); print(' floor %s %g: ' % (fl, eps) + '; '.join('%s %+.4f (%.4f)' % (n.split(')')[0] + ')' + n.split(')')[1][:14], (S2[n] - S2['(a) chain everywhere']).mean(), (S2[n] - S2['(a) chain everywhere']).std(ddof=1) / math.sqrt(len(m2))) for n in ('(b) own>=20, outs pooled, chain', '(b) own>=30, outs pooled, chain', '(c) own counts + 30 chain', '(c) own counts + 100 chain', '(d) chain, ladder group', '(d) chain, ladder groupouts', '(f) own + 30 chain-groupouts')))
    # how often the held-out ending was unseen (probability nought before the floor)
    print('\nheld-out endings given no chance before the floor:', {n: int((np.exp(S[n]) < .02 / 1 * 1.0001 / 1).sum()) for n in ('(a) chain everywhere', '(b) own>=30, outs pooled, chain', '(c) own counts + 30 chain')})
