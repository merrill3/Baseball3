# C2 and the extra held-out questions: fit on two years, score the third (log chance of the whole ending), against the chain everywhere.
#   python3 -I -B c2.py PLAYS.pkl [mine]
import sys, os, math, pickle, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L
if len(sys.argv) > 2 and sys.argv[2] == 'mine':
    P = [(k, y, occ, o2, tuple(e)) for k, y, occ, o2, e, *_ in pickle.load(open(sys.argv[1], 'rb')) if k in L.K5]; P = [p for p in P if L.legal(p[2], p[4])]
else: P = L.load(sys.argv[1])
YEARS = (2024, 2025, 2026); print('plays', len(P), dict(collections.Counter(p[1] for p in P)))
FULL = L.Model(P); NFULL = {q: FULL.n(q) for q in FULL.own}
F = collections.OrderedDict()
F['chain'] = lambda t, k, occ, o2: t.chain(k, occ)
F['747'] = lambda t, k, occ, o2: t.form747(k, occ, o2)
for m in (0, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100): F['mix%d' % m] = (lambda m: lambda t, k, occ, o2: t.mix(k, occ, o2, m))(m)
for m in (5, 10, 20, 30): F['pool%d' % m] = (lambda m: lambda t, k, occ, o2: t.mixpool(k, occ, o2, m))(m)
for a, b in ((5, 10), (10, 10), (20, 10), (30, 10), (10, 5), (20, 5), (50, 10)): F['two%d_%d' % (a, b)] = (lambda a, b: lambda t, k, occ, o2: t.mix2(k, occ, o2, a, b))(a, b)

def run(eps=.02, hard=False):
    S = {n: [] for n in F}; meta = []
    for y in YEARS:
        t = L.Model([p for p in P if p[1] != y]); memo = {}
        for k, yy, occ, o2, e in (p for p in P if p[1] == y):
            meta.append((k, yy, occ, o2, e))
            for n, f in F.items():
                q = (n, k, occ, o2)
                if q not in memo: memo[q] = f(t, k, occ, o2)
                p = memo[q].get(e, 0.0)
                p = max(p, eps) if hard else (1 - eps) * p + eps / len(L.ALL[occ])
                S[n].append(math.log(p))
    return {n: np.array(v) for n, v in S.items()}, meta

def line(S, meta, a, b, sel=None):
    m = np.ones(len(meta), bool) if sel is None else np.array([sel(x) for x in meta]); d = (S[a] - S[b])[m]
    by = [float((S[a] - S[b])[m & np.array([x[1] == y for x in meta])].mean()) if (m & np.array([x[1] == y for x in meta])).any() else float('nan') for y in YEARS]
    return '%+.4f (%.4f) n %d by year [%s]' % (d.mean(), d.std(ddof=1) / math.sqrt(len(d)), len(d), ' '.join('%+.3f' % v for v in by))

S, meta = run()
print('\nC2, floor .98 p + .02 / (legal endings of the state):')
print('  747 form less chain      ', line(S, meta, '747', 'chain'))
print('  mix 10 less chain        ', line(S, meta, 'mix10', 'chain'))
print('  mix 10 less 747 form     ', line(S, meta, 'mix10', '747'))
print('  mix 10 less 747, somebody on', line(S, meta, 'mix10', '747', lambda x: x[2] > 0))
for k in L.K5: print('  mix 10 less 747, %-8s' % k, line(S, meta, 'mix10', '747', lambda x: x[0] == k))
print('\nm swept, all plays, less chain:')
for m in (0, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100): print('  m %3d ' % m, line(S, meta, 'mix%d' % m, 'chain'))
big = lambda x: NFULL.get((x[0], x[2], x[3]), 0) >= 30
mid = lambda x: 20 <= NFULL.get((x[0], x[2], x[3]), 0) < 30
small = lambda x: NFULL.get((x[0], x[2], x[3]), 0) < 20
print('\nTHE 22 STATES WITH 30 PLAYS OR MORE (three years), plays in them %d; less chain, and less mix 10:' % sum(big(x) for x in meta))
for m in (0, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 100): print('  m %3d  less chain %s | less m=10 %s' % (m, line(S, meta, 'mix%d' % m, 'chain', big), line(S, meta, 'mix%d' % m, 'mix10', big)))
print('  747   less chain', line(S, meta, '747', 'chain', big))
print('the same, somebody on only (nobody on has a rich own table):')
bigon = lambda x: big(x) and x[2] > 0
for m in (0, 3, 5, 10, 20, 30, 100): print('  m %3d  less m=10 %s' % (m, line(S, meta, 'mix%d' % m, 'mix10', bigon)))
print('states under 20 plays, less m=10:')
for m in (3, 5, 10, 20, 30, 100): print('  m %3d  %s' % (m, line(S, meta, 'mix%d' % m, 'mix10', small)))
print('\nTHE OUT STATES: pooled (both out states + m chain) and two-level forms, less mix 10 (each out state by itself):')
for n in ('pool5', 'pool10', 'pool20', 'pool30', 'two5_10', 'two10_10', 'two20_10', 'two30_10', 'two50_10', 'two10_5', 'two20_5'):
    print('  %-9s all %s | somebody on %s' % (n, line(S, meta, n, 'mix10'), line(S, meta, n, 'mix10', lambda x: x[2] > 0)))
print('  pool10 less mix10 by kind: ' + '; '.join('%s %s' % (k, line(S, meta, 'pool10', 'mix10', lambda x: x[0] == k).split(' n ')[0]) for k in L.K5))
print('  two20_10 less mix10 by out state: under %s | two out %s' % (line(S, meta, 'two20_10', 'mix10', lambda x: x[3] == 0), line(S, meta, 'two20_10', 'mix10', lambda x: x[3] == 1)))
print('  pool10 less mix10 by out state: under %s | two out %s' % (line(S, meta, 'pool10', 'mix10', lambda x: x[3] == 0), line(S, meta, 'pool10', 'mix10', lambda x: x[3] == 1)))
print('  pool10 less mix10, a man on third: %s' % line(S, meta, 'pool10', 'mix10', lambda x: x[2] & 4))
print('\nDOES THE FLOOR DECIDE? mix10 less 747 | pool10 less mix10 | two20_10 less mix10 | mix5 less mix10 | mix30 less mix10')
for hard, eps in ((False, .005), (False, .02), (False, .1), (True, 1e-4), (True, 1e-3), (True, 1e-2)):
    S2, m2 = run(eps, hard); print('  %s %g: %s | %s | %s | %s | %s' % ('hard' if hard else 'uniform', eps, *(line(S2, m2, a, b).split(' n ')[0] for a, b in (('mix10', '747'), ('pool10', 'mix10'), ('two20_10', 'mix10'), ('mix5', 'mix10'), ('mix30', 'mix10')))))
print('held-out plays whose ending had no chance before the floor: ' + ', '.join('%s %d' % (n, int(sum(1 for i, x in enumerate(meta) if S[n][i] <= math.log(.02 / len(L.ALL[x[2]])) + 1e-12))) for n in ('chain', '747', 'mix0', 'mix10', 'pool10')))
