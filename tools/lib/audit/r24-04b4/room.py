# The room inside the gates against walks. A quadratic surface in the five numbers is fitted to 160 points of the arithmetic (chain.py), then searched: for each ceiling on the rise in walks, the point whose worst gate is smallest against its limit
# (7a, 7b: today's own miss), and the point with the smallest sum of squares.   python3 room.py PIT_DIR SEED FP RISE ... [--add={...}] [--walks=0]  --base=WALKS,K,FIRST --lim7=A,B: today's, for another arm's pitches (PROBE=, PIT=).      FP: how far first-pitch strikes may fall; walks: seasons less arithmetic
import sys; args = sys.argv[1:]; B_ = [a for a in args if not a.startswith('--')]; O_ = dict(a[2:].split('=', 1) for a in args if a.startswith('--')); sys.argv = ['x', B_[0], B_[1]]; import chain as ch; from chain import *; from concurrent.futures import ProcessPoolExecutor
LO, HI = np.array([.2, -.04, .4, 0, .7]), np.array([.65, .07, 1.3, .18, 1.25]); t0 = np.array([0, 0, 0, 0, 1.]); ADD = np.array([json.loads(O_.get('add', '{}')).get(g, 0.) for g in GI] + [float(O_.get('walks', 0)), 0, 0])
def ev(v): return np.concatenate([gates(v), np.subtract(chain(*rates(v)), b0)])
b0 = chain(*rates(t0)) if 'base' not in O_ else tuple(float(x) for x in O_['base'].split(',')); L2 = LIM.copy(); L2[6:] = abs(gates(t0))[6:] if 'lim7' not in O_ else [float(x) for x in O_['lim7'].split(',')]
def ph(V): x = (V - LO) / (HI - LO) * 2 - 1; return np.concatenate([np.ones((len(x), 1)), x] + [x[:, [i]] * x[:, [j]] for i in range(5) for j in range(i, 5)], 1)
if __name__ == '__main__':
    r = np.random.default_rng(3); V = LO + (HI - LO) * r.random((160, 5))
    with ProcessPoolExecutor(4) as P: Y = np.array(list(P.map(ev, V, chunksize=8)))
    B = np.linalg.lstsq(ph(V), Y, rcond=None)[0]; print('surface error (rms):', np.round((Y - ph(V) @ B).std(0), 2).tolist(), 'limits', np.round(L2, 2).tolist())
    X = LO + (HI - LO) * r.random((1500000, 5)); Z = ph(X) @ B + ADD; m = abs(Z[:, :8]) / L2; w, ss = m.max(1), (m ** 2).sum(1)
    for f in (.7, .85, 1.): i = np.where(w <= f)[0]; print(f'every gate inside {f} of its limit:', 'no point' if not len(i) else 'the least walks: ' + ' '.join(f'{a} {b:+.2f}' for a, b in zip(GI + ['walks', 'K', 'first'], Z[i[Z[i, 8].argmin()]])) + f" at {np.round(X[i[Z[i, 8].argmin()]], 3).tolist()}; first pitch at best {Z[i, 10].max():+.2f}")
    for rise in map(float, B_[3:]):
        ok_ = (Z[:, 8] <= rise) & (Z[:, 10] >= -float(B_[2]))
        for n, q in (('worst gate', w), ('sum of squares', ss)): i = np.where(ok_)[0]; i = i[q[i].argmin()]; e = ev(X[i]) + ADD; print(f"walks {rise:+.2f}, {n:14s} {np.round(X[i], 3).tolist()} | " + ' '.join(f'{g}:{a:+.2f}' for g, a in zip(GI, e)) + f" | walks {e[8]:+.2f} K {e[9]:+.2f} first {e[10]:+.2f} | worst {(abs(e[:8]) / L2).max():.2f}, squares {((e[:8] / L2) ** 2).sum():.2f}")
