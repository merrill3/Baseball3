# Question 3: the reader's own chain through the counts, against seasons.   python3 chain2.py PIT_DIR SEEDS BASE ARM ...
# From two arms' real pitches: how walks, strikeouts and first-pitch strikes change if only one part of each count's line moves (swings, calls on takes, a swing's result, where pitches go, hit batters).
# Then the test the trial didn't make: does the sum built from the BASE's results by place tell the seasons' change, arm by arm?
import sys, numpy as np, json
D, sd, base, arms = sys.argv[1], sys.argv[2].split(','), sys.argv[3], sys.argv[4:]; DT = np.dtype([('px','<f4'),('z','<f4'),('pid','<u4'),('bid','<u4'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('f','u1'),('cs','u1'),('o','u1')])
def load(a): return [np.fromfile(f'{D}/{a}-{s}.pit', DT) for s in sd]
def T(x):                                                             # a count's five outcomes: ball, called or missed strike, foul, in play, hit batter
    c = x['b'].astype(int) * 3 + x['s']; f = x['f']; sw = (f & 1) > 0; n = np.bincount(c, minlength=12); m = lambda v: np.bincount(c, v, 12) / n; hb = m((f & 64) > 0); K = m(sw & ((f & 2) > 0)); I = m(sw & ((f & 4) > 0)); s = m(sw); q = m(x['cs'] == 1)
    return dict(s=s, q=q / (1 - s - hb), w=K / s, i=I / s, h=hb)
def run(t):
    s, q, w, i, h = (t[k] for k in 'sqwih'); tk = 1 - s - h; B, K, F, I = tk * (1 - q), tk * q + s * w, s * (1 - w - i), s * i; P = np.zeros((4, 3)); P[0, 0] = 1; bb = k = hb = 0.
    for b in range(4):
        for st in range(3):
            j = 3 * b + st; a = P[b, st] / (1 - F[j] if st == 2 else 1); hb += a * h[j]
            if st == 2: k += a * K[j]
            else: P[b, st + 1] += a * (K[j] + F[j])
            if b == 3: bb += a * B[j]
            else: P[b + 1, st] += a * B[j]
    return np.array([100 * bb, 100 * k, 100 * (1 - B[0] - h[0])])
def real(x): f = np.concatenate([v['f'] for v in x]); pa = ((f & 8) > 0).sum(); c0 = np.concatenate([(v['b'] == 0) & (v['s'] == 0) for v in x]); y = np.concatenate([v['cs'] == 1 for v in x]); sw = (f & 1) > 0; return np.array([100 * ((f & 16) > 0).sum() / pa, 100 * ((f & 32) > 0).sum() / pa, 100 * (sw | y)[c0].mean()])
B = load(base); tb = [T(x) for x in B]; mean = lambda ts: {k: np.mean([t[k] for t in ts], 0) for k in ts[0]}; rb, cb = real(B), run(mean(tb)); np.set_printoptions(precision=2, suppress=True)
print('walks, strikeouts, first-pitch strikes. ' + base + ': seasons', rb, 'its own counts through the chain', cb)
for a in arms:
    A = load(a); t = mean([T(x) for x in A]); t0 = mean(tb); print(f'{a}: seasons {real(A) - rb}  its own counts through the chain {run(t) - cb}')
    print('    only swings', run({**t0, 's': t['s']}) - cb, '| only calls on takes', run({**t0, 'q': t['q']}) - cb, '| only whiffs and balls in play per swing', run({**t0, 'w': t['w'], 'i': t['i']}) - cb, '| only hit batters', run({**t0, 'h': t['h']}) - cb, '| swings and calls', run({**t0, 's': t['s'], 'q': t['q']}) - cb)
