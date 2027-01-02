# Extras: (1) the arm from an independent parse; (2) do the out states differ (permutation test); (3) a chain that knows the outs as the ten plays; (4) kind-by-out-state wholes.
#   python3 -I -B c4.py SESSION_PLAYS.pkl MYPLAYS.pkl ARM.json
import sys, os, math, pickle, collections, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L
P = L.load(sys.argv[1]); M = L.Model(P); T = L.arm_tables(sys.argv[3])
Q = [(k, y, occ, o2, tuple(e)) for k, y, occ, o2, e, *_ in pickle.load(open(sys.argv[2], 'rb')) if k in L.K5]; nq = len(Q); Q = [p for p in Q if L.legal(p[2], p[4])]; MQ = L.Model(Q)
print('(1) INDEPENDENT PARSE: plays %d (legal %d) against the session\'s %d; by kind mine/session %s' % (nq, len(Q), len(P), {k: (sum(p[0] == k for p in Q), sum(p[0] == k for p in P)) for k in L.K5}))
d = []; cd = 0
for k in L.K5:
    for occ in range(8):
        for o2 in (0, 1):
            A = {e: p for p, e in T[k, occ, o2]}; D = MQ.mix(k, occ, o2, 10); a = M.counts(k, occ, o2); b = MQ.counts(k, occ, o2); cd += sum(abs(a.get(e, 0) - b.get(e, 0)) for e in set(a) | set(b))
            for e in set(A) | set(D): d.append((abs(A.get(e, 0) - D.get(e, 0)), k, o2, occ, sum(a.values()), sum(b.values())))
d.sort(reverse=True); x = np.array([r[0] for r in d])
print('   own counts: sum of |differences| over all states and endings %d' % cd)
print('   shares of y8 against the same form on my parse: endings compared %d, largest difference %.4f, mean %.5f, over .01: %d, over .02: %d, over .05: %d' % (len(x), x.max(), x.mean(), (x > .01).sum(), (x > .02).sum(), (x > .05).sum()))
print('   the five largest: ' + '; '.join('[%s, %s, %s] %.3f (own plays session %d, mine %d)' % (r[1], 'two out' if r[2] else 'under', L.ON[r[3]], r[0], r[4], r[5]) for r in d[:5]))
print('   by kind, largest: ' + ', '.join('%s %.4f' % (k, max(r[0] for r in d if r[1] == k)) for k in L.K5))

print('\n(2) DO THE TWO OUT STATES OF A BASE STATE DIFFER? G statistic of the endings by out state, summed over base states; 4,000 shuffles of the out state within (kind, men on)')
rng = random.Random(751)
def G(rows):
    c = collections.defaultdict(lambda: [0, 0]); n = [0, 0]
    for o2, e in rows: c[e][o2] += 1; n[o2] += 1
    if not n[0] or not n[1]: return 0.0
    t = n[0] + n[1]; g = 0.0
    for e, (a, b) in c.items():
        for v, m in ((a, n[0]), (b, n[1])):
            if v: g += 2 * v * math.log(v * t / ((a + b) * m))
    return g
groups = collections.defaultdict(list)
for k, y, occ, o2, e in P: groups[k, occ].append((o2, e))
def shuffled(rows):
    o = [r[0] for r in rows]; rng.shuffle(o); return [(a, r[1]) for a, r in zip(o, rows)]
sel = {'all kinds': lambda q: True, 'somebody on': lambda q: q[1] > 0, 'nobody on': lambda q: q[1] == 0}
for k in L.K5: sel[k] = (lambda k: lambda q: q[0] == k)(k)
for k in L.K5: sel[k + ', somebody on'] = (lambda k: lambda q: q[0] == k and q[1] > 0)(k)
obs = {q: G(r) for q, r in groups.items()}; N = 4000; sims = {q: [G(shuffled(r)) for _ in range(N)] for q, r in groups.items()}
for nm, f in sel.items():
    qs = [q for q in groups if f(q)]; o = sum(obs[q] for q in qs); s = np.sum([sims[q] for q in qs], axis=0)
    print('   %-22s states %2d plays %4d: G %.1f, shuffled mean %.1f (sd %.1f), chance of as much by luck %.4f' % (nm, len(qs), sum(len(groups[q]) for q in qs), o, s.mean(), s.std(), ((s >= o).sum() + 1) / (N + 1)))
one = sorted(((((np.array(sims[q]) >= obs[q]).sum() + 1) / (N + 1)), q) for q in groups if min(sum(r[0] == 0 for r in groups[q]), sum(r[0] == 1 for r in groups[q])) >= 5)
print('   base states with 5 plays in each out state: %d; with chance under .05: %d, under .01: %d, under .001: %d; they are: %s' % (len(one), sum(p < .05 for p, q in one), sum(p < .01 for p, q in one), sum(p < .001 for p, q in one), ', '.join('%s %s (%.4f)' % (q[0], L.ON[q[1]], p) for p, q in one if p < .05)))

print('\n(3) THE TEN PLAYS FROM A CHAIN THAT KNOWS THE OUTS (runner words keyed by out state first, then 747\'s ladder; batter word as 747), held-out, less the mix with 747\'s chain')
class MO(L.Model):
    def __init__(self, plays, mode='runner'):
        super().__init__(plays); self.mode = mode; self.runo = collections.defaultdict(collections.Counter); self.bato = collections.defaultdict(collections.Counter); self._co = {}
        for k, y, occ, o2, e in plays:
            self.bato[k, occ & 1, o2][e[0]] += 1
            for f in (1, 2, 3):
                if not L.on(occ, f): continue
                s, forced = L.trailer(occ, f); w = e[s]
                for kk in (k, 'all'):
                    for ss in (s, 'x'): self.runo[kk, o2, f, ss, forced, w][e[f]] += 1
    def chaino(self, k, occ, o2):
        if (k, occ, o2) in self._co: return self._co[k, occ, o2]
        q = None
        if self.mode == 'both' and sum(self.bato[k, occ & 1, o2].values()) >= self.min: c0 = self.bato[k, occ & 1, o2]
        else:
            for q in ((k, occ & 1), (k,), ()):
                if sum(self.bat[q].values()) >= self.min: break
            c0 = self.bat[q]
        tot = sum(c0.values()); D = {(b, 0, 0, 0): v / tot for b, v in c0.items()}
        for f in (1, 2, 3):
            if not L.on(occ, f): continue
            s, forced = L.trailer(occ, f); N2 = collections.defaultdict(float)
            for e, p in D.items():
                w = e[s]
                if max(f, w + 1) >= 4: dist = {4: 1.0}
                else:
                    cand = [self.runo.get((k, o2, f, s, forced, w)), self.runo.get((k, o2, f, 'x', forced, w)), self.run.get((k, f, s, forced, w)), self.run.get((k, f, 'x', forced, w)), self.runo.get(('all', o2, f, s, forced, w)), self.runo.get(('all', o2, f, 'x', forced, w)), self.run.get(('all', f, s, forced, w)), self.run.get(('all', f, 'x', forced, w))]
                    if self.mode == 'allfirst': cand = [cand[0], cand[1], cand[4], cand[5], cand[2], cand[3], cand[6], cand[7]]
                    c = next((x for x in cand if x is not None and sum(x.values()) >= self.min), None)
                    if c is None: c = cand[-1]
                    if c is None: lo = max(f, w + 1); dist = {t: 1.0 / (5 - lo) for t in range(lo, 5)}
                    else: m = sum(c.values()); dist = {t: v / m for t, v in c.items()}
                for t, x in dist.items():
                    g = list(e); g[f] = t; N2[tuple(g)] += p * x
            D = dict(N2)
        self._co[k, occ, o2] = D; return D
    def mixo(self, k, occ, o2, m):
        c = self.counts(k, occ, o2); n = sum(c.values()); ch = self.chaino(k, occ, o2)
        return {e: (c.get(e, 0) + m * ch.get(e, 0)) / (n + m) for e in set(c) | set(ch)}
def sc(p, occ): return math.log(.98 * p + .02 / len(L.ALL[occ]))
for mode in ('runner', 'allfirst', 'both'):
    R = collections.defaultdict(list); meta = []
    for y in (2024, 2025, 2026):
        t = MO([p for p in P if p[1] != y], mode); memo = {}
        for k, yy, occ, o2, e in (p for p in P if p[1] == y):
            if (k, occ, o2) not in memo: memo[k, occ, o2] = (t.mix(k, occ, o2, 10), t.chain(k, occ), t.chaino(k, occ, o2), {m: t.mixo(k, occ, o2, m) for m in (5, 10, 20, 30)})
            a, c, co, mo = memo[k, occ, o2]; meta.append((k, yy, occ, o2)); R['mix10'].append(sc(a.get(e, 0), occ)); R['chain'].append(sc(c.get(e, 0), occ)); R['chaino'].append(sc(co.get(e, 0), occ))
            for m in mo: R['mixo%d' % m].append(sc(mo[m].get(e, 0), occ))
    R = {n: np.array(v) for n, v in R.items()}
    def line(a, b, f=None):
        m = np.ones(len(meta), bool) if f is None else np.array([bool(f(x)) for x in meta]); dd = (R[a] - R[b])[m]
        return '%+.4f (%.4f) n %d [%s]' % (dd.mean(), dd.std(ddof=1) / math.sqrt(len(dd)), len(dd), ' '.join('%+.3f' % (R[a] - R[b])[m & np.array([x[1] == y for x in meta])].mean() for y in (2024, 2025, 2026)))
    print('  ladder %s:' % mode)
    print('     outs-chain everywhere less 747\'s chain everywhere: %s' % line('chaino', 'chain'))
    for m in (5, 10, 20, 30): print('     own + %2d of the outs-chain less y8\'s form: all %s | somebody on %s' % (m, line('mixo%d' % m, 'mix10'), line('mixo%d' % m, 'mix10', lambda x: x[2] > 0)))
    print('     own + 10 of the outs-chain less y8\'s form, by kind: ' + '; '.join('%s %s' % (k, line('mixo10', 'mix10', lambda x: x[0] == k).split(' n ')[0]) for k in L.K5))
    print('     the same by out state: under %s | two out %s' % (line('mixo10', 'mix10', lambda x: x[3] == 0).split(' [')[0], line('mixo10', 'mix10', lambda x: x[3] == 1).split(' [')[0]))

print('\n(4) KIND-BY-OUT-STATE WHOLES on MLB\'s own plays (ten wholes; not in 747\'s test, which has each kind whole and states with 30 plays)')
def wholes(tab, label):
    A = {}
    for k in L.K5:
        for occ in range(8):
            for o2 in (0, 1):
                c = M.counts(k, occ, o2); n = sum(c.values())
                if not n: continue
                D = tab(k, occ, o2); x = L.cells(D, occ); got = collections.Counter((j, e[j]) for e, v in c.items() for j in range(4) if j == 0 or L.on(occ, j) for _ in range(v))
                a = A.setdefault((k, o2), {});
                for cc in x: v = a.setdefault(cc, [0, 0, 0.0]); v[0] += n; v[1] += got.get(cc, 0); v[2] += n * x[cc]
    Z = [(q, c, L.zcell(*v), v) for q in A for c, v in A[q].items()]
    print('  %s: cells %d; past one error %d, past two %d, past three %d, largest %.2f' % (label, len(Z), sum(abs(z) > 1 + 1e-6 for _, _, z, _ in Z), sum(abs(z) > 2 for _, _, z, _ in Z), sum(abs(z) > 3 for _, _, z, _ in Z), max(abs(z) for _, _, z, _ in Z)))
    for q, c, z, v in sorted(Z, key=lambda r: -abs(r[2])):
        if abs(z) > 2: print('       %s %s n %d: %s>%s %.0f for %.0f of 100 (%+.1f)' % (q[0], 'two out' if q[1] else 'under', v[0], 'B123'[c[0]], '-123H'[c[1]], 100 * v[2] / v[0], 100 * v[1] / v[0], z))
wholes(lambda k, occ, o2: {e: p for p, e in T[k, occ, o2]}, 'y8')
T7 = L.arm_tables(sys.argv[4]) if len(sys.argv) > 4 else None
if T7: wholes(lambda k, occ, o2: {e: p for p, e in T7[k, occ, o2]}, 'y7')
mo = MO(P, 'runner'); wholes(lambda k, occ, o2: mo.mixo(k, occ, o2, 10), 'own + 10 of the outs-chain (fitted on the same plays)')
wholes(lambda k, occ, o2: M.chain(k, occ), '747\'s chain everywhere')
