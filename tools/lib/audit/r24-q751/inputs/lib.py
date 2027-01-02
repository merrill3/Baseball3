# v751 reviewer's own code: the pooled chain (written from 747's plan words), the mix, legality, cells. Counts only.
import itertools, collections, math
K5 = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn']
ON = ['-', '1', '2', '12', '3', '13', '23', '123']
MIN = 30

def load(path):
    import pandas as pd
    P = pd.read_pickle(path)
    return [(str(k), int(y), int(occ), int(o2), tuple(int(v) for v in e)) for k, y, occ, o2, e in zip(P.k, P.y, P.occ, P.o2, P.e)]

def on(occ, base): return bool(occ >> (base - 1) & 1)

def legal(occ, e):
    """e = (batter end, end of man from 1st, 2nd, 3rd); 0 where nobody was. Nobody goes back, nobody passed, no two on a base short of home."""
    if len(e) != 4 or not 1 <= e[0] <= 4: return False
    prev = e[0]
    for b in (1, 2, 3):
        if on(occ, b):
            if not b <= e[b] <= 4: return False           # never back
            if e[b] < 4 and e[b] <= prev: return False     # not passed, not sharing a base
            if prev == 4 and e[b] != 4: return False      # the player behind is home: so is this one
            prev = e[b]
        elif e[b] != 0: return False
    return True

ALL = {occ: [e for e in itertools.product(range(0, 5), repeat=4) if legal(occ, e)] for occ in range(8)}

def trailer(occ, f):
    """nearest player behind the man on f: base he started (0 = batter); and is the man on f forced"""
    s = 0
    for b in range(f - 1, 0, -1):
        if on(occ, b): s = b; break
    return s, all(on(occ, b) for b in range(1, f))

class Model:
    def __init__(self, plays, minimum=MIN):
        self.min = minimum
        self.own = collections.defaultdict(collections.Counter)     # (k,occ,o2) and (k,occ)
        self.bat = collections.defaultdict(collections.Counter)
        self.run = collections.defaultdict(collections.Counter)
        for k, y, occ, o2, e in plays:
            self.own[k, occ, o2][e] += 1; self.own[k, occ][e] += 1
            self.bat[k, occ & 1][e[0]] += 1; self.bat[k,][e[0]] += 1; self.bat[()][e[0]] += 1
            for f in (1, 2, 3):
                if not on(occ, f): continue
                s, forced = trailer(occ, f); w = e[s]
                for kk in (k, 'all'):
                    for ss in (s, 'x'):
                        self.run[kk, f, ss, forced, w][e[f]] += 1
        self._c = {}
    def n(self, q): return sum(self.own[q].values()) if q in self.own else 0
    def chain(self, k, occ):
        if (k, occ) in self._c: return self._c[k, occ]
        for q in ((k, occ & 1), (k,), ()):
            if sum(self.bat[q].values()) >= self.min: break
        tot = sum(self.bat[q].values()); D = {(b, 0, 0, 0): v / tot for b, v in self.bat[q].items()}
        for f in (1, 2, 3):
            if not on(occ, f): continue
            s, forced = trailer(occ, f); N = collections.defaultdict(float)
            for e, p in D.items():
                w = e[s]
                if max(f, w + 1) >= 4: dist = {4: 1.0}
                else:
                    keys = [(k, f, s, forced, w), (k, f, 'x', forced, w), ('all', f, s, forced, w), ('all', f, 'x', forced, w)]
                    c = None
                    for q2 in keys:
                        if q2 in self.run and sum(self.run[q2].values()) >= self.min: c = self.run[q2]; break
                    if c is None: c = self.run[keys[-1]] if keys[-1] in self.run else None
                    if c is None: lo = max(f, w + 1); dist = {t: 1.0 / (5 - lo) for t in range(lo, 5)}
                    else: m = sum(c.values()); dist = {t: v / m for t, v in c.items()}
                for t, x in dist.items():
                    g = list(e); g[f] = t; N[tuple(g)] += p * x
            D = dict(N)
        self._c[k, occ] = D; return D
    def counts(self, k, occ, o2): return self.own[k, occ, o2] if (k, occ, o2) in self.own else collections.Counter()
    def mix(self, k, occ, o2, m):
        c = self.counts(k, occ, o2); n = sum(c.values()); ch = self.chain(k, occ)
        if m == 0:
            return {e: v / n for e, v in c.items()} if n else dict(ch)
        return {e: (c.get(e, 0) + m * ch.get(e, 0)) / (n + m) for e in set(c) | set(ch)}
    def mixpool(self, k, occ, o2, m):
        c = self.own[k, occ] if (k, occ) in self.own else collections.Counter(); n = sum(c.values()); ch = self.chain(k, occ)
        return {e: (c.get(e, 0) + m * ch.get(e, 0)) / (n + m) for e in set(c) | set(ch)}
    def mix2(self, k, occ, o2, m1, m2):
        """own out state + m1 plays of (both out states + m2 plays of the chain)"""
        mid = self.mixpool(k, occ, o2, m2); c = self.counts(k, occ, o2); n = sum(c.values())
        return {e: (c.get(e, 0) + m1 * mid.get(e, 0)) / (n + m1) for e in set(c) | set(mid)}
    def form747(self, k, occ, o2):
        for q in ((k, occ, o2), (k, occ)):
            if self.n(q) >= self.min:
                c = self.own[q]; n = sum(c.values()); return {e: v / n for e, v in c.items()}
        return self.chain(k, occ)

def cells(D, occ):
    return {(j, t): sum(p for e, p in D.items() if e[j] == t) for j in range(4) if j == 0 or on(occ, j) for t in range(max(1, j), 5)}

def zcell(m, cnt, x):
    p = cnt / m; q = p if 0 < cnt < m else (cnt + 1) / (m + 2); se = math.sqrt(q * (1 - q) / m); return (x / m - p) / se

def arm_tables(path):
    import json
    W = json.load(open(path))['ERR.bases']; T = {}
    for k in W:
        for o2 in (0, 1):
            for occ in range(8):
                T[k, occ, o2] = [(r[0], tuple(x or 0 for x in r[1:])) for r in W[k][o2][occ]]
    return T
