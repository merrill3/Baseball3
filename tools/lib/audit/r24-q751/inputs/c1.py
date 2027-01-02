# C1: rebuild y8 with my own code and compare with the committed arm. Counts and shares only.
#   python3 -I -B c1.py PLAYS.pkl ARM.json
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L
P = L.load(sys.argv[1]); print('plays', len(P), 'all legal', all(L.legal(p[2], p[4]) for p in P))
M = L.Model(P); raw = json.load(open(sys.argv[2])); W = raw['ERR.bases']
print('kinds in the arm', sorted(W), '; out states per kind', {k: len(W[k]) for k in W}, '; base states', {k: [len(s) for s in W[k]] for k in W})
T = L.arm_tables(sys.argv[2])
mx = 0; mxwhere = None; nend = 0; longest = 0; shortest = 99; bad_sum = 0; worst_sum = 0; illegal = 0; missing = 0; extra = 0; dup = 0; tiny = 1; notint = 0; mxint = 0
nstate = collections.Counter(); order_bad = 0; nonefmt = 0; places = 0
for k in L.K5:
    for o2 in (0, 1):
        for occ in range(8):
            rows = T[k, occ, o2]; D = M.mix(k, occ, o2, 10); n = sum(M.counts(k, occ, o2).values()); ch = M.chain(k, occ)
            nstate['none' if n == 0 else 'under 20' if n < 20 else '20-29' if n < 30 else '30+'] += 1
            nend += len(rows); longest = max(longest, len(rows)); shortest = min(shortest, len(rows))
            s = sum(p for p, e in rows); worst_sum = max(worst_sum, abs(s - 1)); bad_sum += abs(s - 1) > 1e-9
            A = {}
            for p, e in rows:
                if e in A: dup += 1
                A[e] = p; illegal += not L.legal(occ, e); tiny = min(tiny, p)
                places = max(places, len(repr(p).split('.')[1]) if '.' in repr(p) and 'e' not in repr(p) else 99 if 'e' in repr(p) else 0)
            missing += len(set(D) - set(A)); extra += len(set(A) - set(D))
            for e in set(A) | set(D):
                d = abs(A.get(e, 0) - D.get(e, 0))
                if d > mx: mx = d; mxwhere = (k, 'two out' if o2 else 'under', L.ON[occ], e, A.get(e, 0), D.get(e, 0))
            # the raw list's empties must be null, the men on a number
            for r in W[k][o2][occ]:
                for i in range(3):
                    if (r[2 + i] is None) != (not L.on(occ, i + 1)): nonefmt += 1
            # recover the own counts from the arm alone: share*(n+10) - 10*chain must be the whole number I count
            c = M.counts(k, occ, o2)
            for e, p in A.items():
                x = p * (n + 10) - 10 * ch.get(e, 0); notint += abs(x - c.get(e, 0)) > 1e-3; mxint = max(mxint, abs(x - c.get(e, 0)))
print('lists', sum(nstate.values()), 'endings', nend, 'longest', longest, 'shortest', shortest)
print('states by own plays', dict(nstate))
print('largest |arm share - my share| %.3e at %s' % (mx, mxwhere))
print('endings I have and the arm lacks', missing, '; the arm has and I lack', extra, '; an ending twice in a list', dup)
print('lists not summing to 1 within 1e-9:', bad_sum, 'worst |sum-1| %.2e' % worst_sum, '; illegal endings', illegal, '; null/number misplaced', nonefmt)
print('smallest share %.7f ; most decimal places written %d' % (tiny, places))
print('own counts recovered from the arm (share*(n+10)-10*chain) not equal to mine within .001:', notint, 'largest gap %.2e' % mxint)
# the ten: what m fits the arm best if it were free (least squares over all shares)
best = None
for m10 in [x / 10 for x in range(50, 151)]:
    sse = 0
    for (k, occ, o2), rows in T.items():
        D = M.mix(k, occ, o2, m10)
        sse += sum((p - D.get(e, 0)) ** 2 for p, e in rows)
    if best is None or sse < best[0]: best = (sse, m10)
print('m that fits the arm best on a grid of .1: %.1f (sum of squares %.3e)' % (best[1], best[0]))
# other keys
print('top-level keys', len(raw), 'ERR.steal present', 'ERR.steal' in raw)
