# The two ground-ball averages, season by season: today's engine and the point. Does pairing by seed help, and is the point's rise real?   python3 ground.py PIT_DIR     from the repo's root
import json, os, sys, numpy as np
P = sys.argv[1]; D = 'tools/lib/audit/r24-04b8/out/seasons'; T = ['FF','SI','FC','SL','ST','CU','CH','FS']; L = {l['id']: l for l in json.load(open('tools/lib/audit/r24-04b8/rule.json'))['lines']}; M = np.array([L['6 ground ' + t]['band']['mlb'] for t in T])
def g(d, a, s): j = json.load(open(f'{d}/{a}-{s}.json'))['types']; return [j[t]['ground'] for t in T], [j[t]['bip'] for t in T], [j[t]['n'] for t in T]
def arm(d, a, S): x = np.array([g(d, a, s) for s in S], float); return x[:, 0], x[:, 1], x[:, 2]
sets = [('104-109 r4', D, 'today', D, 'r4', range(104, 110)), ('269-280', D, 'jhead', D, 'jbuild', range(269, 281)), ('122-127', P, 'today', P, 'point', range(122, 128))]
H, B = [], []; W = np.zeros(8)
for n, d0, a0, d1, a1, S in sets:
    S = [s for s in S if os.path.exists(f'{d0}/{a0}-{s}.json') and os.path.exists(f'{d1}/{a1}-{s}.json')]
    if not S: continue
    h, b = arm(d0, a0, S), arm(d1, a1, S); H.append(h[0]); B.append(b[0]); W += h[2].sum(0); print(n, len(S), 'seasons: build less head', ' '.join('%s %+.2f' % (t, x) for t, x in zip(T, (b[0] - h[0]).mean(0))))
H, B = np.concatenate(H), np.concatenate(B); w = W / W.sum(); q = np.array([0, 0, 1, 1, 1, 1, 1, 1]) * w; q /= q.sum(); n = len(H); print('MLB        ', ' '.join('%s %5.2f' % x for x in zip(T, M))); print('ours less MLB, today', ' '.join('%s %+.2f' % x for x in zip(T, H.mean(0) - M))); print('ours less MLB, point', ' '.join('%s %+.2f' % x for x in zip(T, B.mean(0) - M)))
d = B - H; print('point less today    ', ' '.join('%s %+.2f(%.2f)' % x for x in zip(T, d.mean(0), d.std(0, ddof=1) / n ** .5)))
for nm, v in (('eight', w), ('six', q)):
    f = lambda X, i: (abs(X[i].mean(0) - M) * v).sum(); r = np.random.default_rng(1); I = [r.integers(0, n, n) for _ in range(4000)]; dd = np.array([f(B, i) - f(H, i) for i in I]); du = np.array([f(B, i) - f(H, r.integers(0, n, n)) for i in I]); a = np.arange(n); jk = np.array([f(B, np.delete(a, i)) - f(H, np.delete(a, i)) for i in a]); print(f'{nm}: today {f(H, a):.3f}, point {f(B, a):.3f}, rise {f(B, a) - f(H, a):+.3f}; its standard error over {n} seasons paired {np.sqrt((n - 1) / n * ((jk - jk.mean()) ** 2).sum()):.3f} (redrawn {dd.std():.3f}), unpaired {du.std():.3f}')
print('correlation of today and the point, season by season:', ' '.join('%s %+.2f' % (T[j], np.corrcoef(H[:, j], B[:, j])[0, 1]) for j in range(8)))
