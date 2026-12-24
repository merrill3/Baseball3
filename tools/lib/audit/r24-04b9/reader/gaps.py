# Where each chance is off at like places: ours less MLB's chance at our own pitches, by count, by band and by type.   SCR=.. python3 gaps.py PIT_DIR ARM SEEDS MLB_FIT [thin]
from fits import *
def bands(d):
    e, u, v, a, up = d['e'], d['u'], d['v'], d['a'], d['up']; E = .3; i = u > 0; return {'middle': e <= -E, 'just in, side': (a > -E) & (a <= 0) & (v <= -E), 'just in, height': (v > -E) & (v <= 0) & (a <= -E), 'corner in': (a > -E) & (a <= 0) & (v > -E) & (v <= 0), 'inside off': (a > 0) & (a <= E) & i & (v <= 0), 'outside off': (a > 0) & (a <= E) & ~i & (v <= 0), 'high off': (v > 0) & (v <= E) & up & (a <= 0), 'low off': (v > 0) & (v <= E) & ~up & (a <= 0), 'two edges': (a > 0) & (v > 0), 'far': (e > E) & ((a <= 0) | (v <= 0))}
if __name__ == '__main__':
    pit, arm, sd, fm = sys.argv[1:5]; a, b = map(int, sd.split('-')); d = eng(pit, arm, range(a, b + 1)); d = sub(d, np.random.default_rng(0).random(len(d['c'])) < float(sys.argv[5] if len(sys.argv) > 5 else 1)); F = load(fm); Q = X(d); B = bands(d)
    for k, (w, y) in ask(d).items():
        g = 100 * (y[w] - F[k].predict_proba(Q[w])[:, 1]); s = d['s'][w]; c = d['c'][w]; print(f"\n{k}: ours less MLB's at like places, points; all {g.mean():+.2f}"); print('  counts  ' + ' '.join(f'{b}-{t} {g[c == 3 * b + t].mean():+.1f}' for b in range(4) for t in range(3)))
        for n, m in B.items(): m = m[w]; print('  %-16s share %4.1f %%   0 strikes %+5.1f  1 %+5.1f  2 %+5.1f' % (n, 100 * m.mean(), *[g[m & (s == t)].mean() for t in range(3)]))
        for z, nm in ((False, 'in'), (True, 'off')): m = (d['e'] > 0)[w] == z; print('  type, %-3s ' % nm + ' | '.join('%d str: ' % t + ' '.join('%+.1f' % g[m & (s == t) & (d['t'][w] == q)].mean() for q in range(8)) for t in range(3)))
