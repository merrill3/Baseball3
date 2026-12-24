# What a step in each number does to misses, fouls and balls in play by strikes (arithmetic on the point's own swings), and what those do to strikeouts (chain.py). Slopes only; no level is taken from these seasons.   SCR=.. python3 slope.py PIT_DIR SEED [no= one= two= f1= f2= fall=]   (ln changes)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/..', H]
import arith9 as A; import numpy as np; from chain import flow, own; import fits
pit, seed = sys.argv[1], int(sys.argv[2]); d = A.eng(pit, 'jbuild', [seed]); A.REACH = np.ones(8); A.SHARE = np.ones(3); o = A.Swings(d, 3); s = o.d['s']; E = fits.eng(pit, 'jbuild', [seed]); R0 = own(E); base = flow(R0)
def go(no=0, one=0, two=0, f1=0, f2=0, fall=0): return o.run(side=(-.4967, -.2648), height=(-.1524, -.1322), round=1.2689, share=np.exp([no, one, two]), core=np.exp(fall + np.array([0, f1, f2]))[s])
m0, f0 = go(); c = o.d['c']; g = lambda v, w=None: np.array([(v[c == k] if w is None else v[c == k] * w[c == k]).sum() / (np.sum(c == k) if w is None else w[c == k].sum()) for k in range(12)])
def show(name, **k):
    m, f = go(**k); dm = g(m) - g(m0); df = g(f, 1 - m) - g(f0, 1 - m0); R = R0.copy()
    for q in range(12): sw = R0[q, 2:5].sum(); mm = R0[q, 2] / sw + dm[q]; ff = R0[q, 3] / (R0[q, 3] + R0[q, 4]) + df[q]; R[q, 2:5] = sw * mm, sw * (1 - mm) * ff, sw * (1 - mm) * (1 - ff)
    F = flow(R); st = lambda a, w=1: ' '.join('%+.2f' % (100 * np.average(a[t::3], weights=np.bincount(c, minlength=12)[t::3])) for t in range(3)); print('%-26s misses %s | fouls of contact %s | reach two %+.2f, K %+.2f (looking %+.2f), walks %+.2f, all in play %+.2f' % (name, st(dm), st(df), *[F[x] - base[x] for x in ('two', 'k', 'kl', 'bb', 'play')]))
print('check: misses %.2f worked out %.2f; fouls %.2f, %.2f' % (100 * o.d['wh'].mean(), 100 * m0.mean(), 100 * o.d['foul'].sum() / (~o.d['wh']).sum(), 100 * ((1 - m0) * f0).sum() / (1 - m0).sum()))
if len(sys.argv) > 3: K = {a.split('=')[0]: float(a.split('=')[1]) for a in sys.argv[3:]}; show(' '.join(sys.argv[3:]), **K)
else: [show(k + ' %+.2f' % v, **{k: v}) for k, v in (('no', .02), ('one', .02), ('two', .02), ('f1', -.02), ('f2', -.02), ('fall', -.02))]
