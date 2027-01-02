# C3 and the chain-only endings: the committed arm's tables on MLB's own plays. Counts and shares only.
#   python3 -I -B c3.py PLAYS.pkl ARM.json [OTHER.json]
import sys, os, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L
P = L.load(sys.argv[1]); M = L.Model(P)
def test(path, label):
    T = L.arm_tables(path); A = {}
    for k in L.K5:
        for occ in range(8):
            for o2 in (0, 1):
                c = M.counts(k, occ, o2); n = sum(c.values())
                if not n: continue
                D = {e: p for p, e in T[k, occ, o2]}; x = L.cells(D, occ); got = collections.Counter((j, e[j]) for e, v in c.items() for j in range(4) if j == 0 or L.on(occ, j) for _ in range(v))
                for nm in ((k, occ, o2), (k, occ, 'any'), (k, 'WHOLE', '')):
                    a = A.setdefault(nm, {'n': 0, 'c': {}}); a['n'] += n
                    for cc in x: v = a['c'].setdefault(cc, [0, 0, 0.0]); v[0] += n; v[1] += got.get(cc, 0); v[2] += n * x[cc]
    out = {}
    for t, S in (('states with 30 plays', [q for q in A if q[1] != 'WHOLE' and A[q]['n'] >= 30]), ('wholes', [q for q in A if q[1] == 'WHOLE'])):
        Z = [(q, c, L.zcell(*v)) for q in S for c, v in A[q]['c'].items()]
        print('%s %s: %d (own out state %d, any outs %d), cells %d; past one error %d, past two %d, largest %.2f' % (label, t, len(S), sum(q[2] in (0, 1) for q in S), sum(q[2] == 'any' for q in S), len(Z), sum(abs(z) > 1 + 1e-6 for _, _, z in Z), sum(abs(z) > 2 for _, _, z in Z), max(abs(z) for _, _, z in Z)))
        for q, c, z in Z:
            if abs(z) > 1 + 1e-6:
                v = A[q]['c'][c]; print('     %s on %s %s n %d: %s>%s %.1f for %.1f of 100 (%+.2f)' % (q[0], L.ON[q[1]] if q[1] != 'WHOLE' else 'WHOLE', {0: 'under', 1: 'two out', 'any': 'any outs', '': ''}[q[2]], v[0], 'B123'[c[0]], '-123H'[c[1]], 100 * v[2] / v[0], 100 * v[1] / v[0], z))
    print('  worst cell of each whole: ' + ', '.join('%s %+.1f' % (k, max((L.zcell(*v) for v in A[k, 'WHOLE', '']['c'].values()), key=abs)) for k in L.K5))
    for k in ('dropOut', 'dropIn'):
        v = A[k, 'WHOLE', '']['c'][2, 4]; print('  man on second home after %s: %d runners, arm %.1f of 100, MLB %.1f (%+.2f)' % (k, v[0], 100 * v[2] / v[0], 100 * v[1] / v[0], L.zcell(*v)))
    return T, A
T, A = test(sys.argv[2], 'y8')
if len(sys.argv) > 3: test(sys.argv[3], 'other')

print('\nTHE WHOLES BY OUT STATE (a whole can hide two misses that cancel): the man on second home, and the man on third home, arm for MLB of 100 (errors)')
for k in L.K5:
    s = []
    for f in (2, 3):
        for o2 in (0, 1):
            n = cnt = 0; x = 0.0
            for occ in range(8):
                if not L.on(occ, f): continue
                c = M.counts(k, occ, o2); m = sum(c.values())
                if not m: continue
                D = {e: p for p, e in T[k, occ, o2]}; n += m; cnt += sum(v for e, v in c.items() if e[f] == 4); x += m * sum(p for e, p in D.items() if e[f] == 4)
            if n: s.append('from %d %s n %d: %.0f for %.0f (%+.1f)' % (f, 'two out' if o2 else 'under', n, 100 * x / n, 100 * cnt / n, L.zcell(n, cnt, x)))
    print('  %-8s %s' % (k, '; '.join(s)))

print('\nRUNNERS WHO DO NOT MOVE WITH TWO OUT (they run on contact), all base states: arm expects for MLB had, of runners')
tot = [0, 0, 0.0]
for k in L.K5:
    s = []
    for f in (1, 2, 3):
        n = cnt = 0; x = 0.0
        for occ in range(8):
            if not L.on(occ, f): continue
            c = M.counts(k, occ, 1); m = sum(c.values())
            if not m: continue
            D = {e: p for p, e in T[k, occ, 1]}; n += m; cnt += sum(v for e, v in c.items() if e[f] == f); x += m * sum(p for e, p in D.items() if e[f] == f)
        if f > 1: tot[0] += n; tot[1] += cnt; tot[2] += x
        if n: s.append('from %d: %.1f for %d of %d (%+.1f)' % (f, x, cnt, n, L.zcell(n, cnt, x)))
    print('  %-8s %s' % (k, '; '.join(s)))
print('  from second or third, all kinds: arm %.1f for MLB %d of %d runners (%+.1f errors)' % (tot[2], tot[1], tot[0], L.zcell(*tot)))

print('\nENDINGS THE CHAIN GIVES AND MLB NEVER HAD IN THAT STATE (kind, out state, men on)')
rows = []; per = []; wsum = 0.0; wn = 0
for (k, occ, o2), lst in T.items():
    c = M.counts(k, occ, o2); n = sum(c.values()); z = [(p, e) for p, e in lst if e not in c]; tot0 = sum(p for p, e in z)
    per.append((tot0, k, o2, occ, n, len(z), len(lst))); wsum += n * tot0; wn += n
    for p, e in z: rows.append((p, k, o2, occ, n, e))
print('endings with no own play: %d of %d; lists with any: %d of 80' % (len(rows), sum(len(l) for l in T.values()), sum(1 for x in per if x[5])))
print('share of a list on such endings: expected over MLB\'s plays %.4f (of 100 plays %.2f); with somebody on %.4f' % (wsum / wn, 100 * wsum / wn, sum(x[4] * x[0] for x in per if x[3]) / sum(x[4] for x in per if x[3])))
for lab, f in (('30 plays or more', lambda n: n >= 30), ('20 to 29', lambda n: 20 <= n < 30), ('5 to 19', lambda n: 5 <= n < 20), ('1 to 4', lambda n: 1 <= n < 5), ('none', lambda n: n == 0)):
    g = [x for x in per if f(x[4])]
    if g: print('  states with %-16s %2d lists: mean share on no-own endings %.3f, largest %.3f, plays %d' % (lab, len(g), sum(x[0] for x in g) / len(g), max(x[0] for x in g), sum(x[4] for x in g)))
print('the five lists with the most share on no-own endings: ' + '; '.join('[%s, %s, %s] %.3f (%d own plays, %d of %d endings)' % (x[1], 'two out' if x[2] else 'under', L.ON[x[3]], x[0], x[4], x[5], x[6]) for x in sorted(per, reverse=True)[:5]))
print('the same among lists with 10 own plays or more: ' + '; '.join('[%s, %s, %s] %.3f (%d own plays)' % (x[1], 'two out' if x[2] else 'under', L.ON[x[3]], x[0], x[4]) for x in sorted([x for x in per if x[4] >= 10], reverse=True)[:5]))
fmt = lambda e, occ: 'B>%s' % '-123H'[e[0]] + ''.join(' %d>%s' % (b, '-123H'[e[b]]) for b in (1, 2, 3) if L.on(occ, b))
print('the five largest single no-own endings, any state: ' + '; '.join('[%s, %s, %s, %s] %.3f (%d own plays)' % (r[1], 'two out' if r[2] else 'under', L.ON[r[3]], fmt(r[5], r[3]), r[0], r[4]) for r in sorted(rows, reverse=True)[:5]))
print('the five largest in states with 10 own plays or more: ' + '; '.join('[%s, %s, %s, %s] %.3f (%d own plays)' % (r[1], 'two out' if r[2] else 'under', L.ON[r[3]], fmt(r[5], r[3]), r[0], r[4]) for r in sorted([r for r in rows if r[4] >= 10], reverse=True)[:5]))
# nonsense: two out, a runner from second or third who does not move, in an ending MLB never had in that state AND never had with two out in that kind at all
never = []
for p, k, o2, occ, n, e in rows:
    if not o2: continue
    stay = [b for b in (2, 3) if L.on(occ, b) and e[b] == b]
    if not stay: continue
    # did MLB ever have, with two out and this kind, a runner from that base not moving (any base state)?
    seen = sum(v for (q, c) in ((q, M.own[q]) for q in M.own if len(q) == 3 and q[0] == k and q[2] == 1) for ee, v in c.items() for b in stay if L.on(q[1], b) and ee[b] == b)
    tries = sum(v for (q, c) in ((q, M.own[q]) for q in M.own if len(q) == 3 and q[0] == k and q[2] == 1) for ee, v in c.items() for b in stay if L.on(q[1], b))
    never.append((p, k, occ, fmt(e, occ), n, seen, tries))
print('two out, a man from second or third who stays, in an ending with no own play: %d endings, share summed over lists %.3f' % (len(never), sum(x[0] for x in never)))
print('   the five largest: ' + '; '.join('[%s, two out, %s, %s] %.4f (%d own plays; in MLB with two out and this kind such a runner stayed %d times of %d)' % (x[1], L.ON[x[2]], x[3], x[0], x[4], x[5], x[6]) for x in sorted(never, reverse=True)[:5]))
w3 = [x for x in never if x[1] == 'wild' and ' 3>3' in x[3]]
print('   wild throw, two out, the man on third holds, no own play: %d endings, shares %s' % (len(w3), ', '.join('%s %.4f' % (L.ON[x[2]], x[0]) for x in sorted(w3, reverse=True))))
