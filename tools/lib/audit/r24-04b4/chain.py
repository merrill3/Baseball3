# Walks, strikeouts and first-pitch strikes by arithmetic: a chain through the counts on fit.py's probe pitches, a swing's result by place as today's. Also each count's swings and calls against MLB's at the same places.
#   python3 chain.py PIT_DIR SEEDS r,o,R,O,T [...]     (each point against today; seasons decide, this only points the way)
import sys, os; A = sys.argv[1:]; sys.argv = sys.argv[:3]; from fit import *
TD = os.environ.get('PIT', 'today'); e = np.maximum(d['a'], d['bb_']); two = (d['a'] > 0) & (d['bb_'] > 0); z = (np.searchsorted([-.4, -.2, 0, .15, .3, .6, 1], e) * 2 + two) * 6 + d['g'] * 2 + (d['s'] == 2); P = np.concatenate([np.fromfile(f'{pos[0]}/{TD}-{s}.pit', DT) for s in pos[1].split(',')]); q_ = pit([f'{pos[0]}/{TD}-{s}.pit' for s in pos[1].split(',')]); e2 = np.maximum(q_['a'], q_['bb_']); z2 = (np.searchsorted([-.4, -.2, 0, .15, .3, .6, 1], e2) * 2 + ((q_['a'] > 0) & (q_['bb_'] > 0))) * 6 + q_['g'] * 2 + (q_['s'] == 2); sw = q_['sw']
n = np.bincount(z2[sw], minlength=96) + 1e-9; WH = (np.bincount(z2[sw], ((P['f'] & 2) > 0)[sw], 96) / n)[z]; IP = (np.bincount(z2[sw], ((P['f'] & 4) > 0)[sw], 96) / n)[z]; HB = np.bincount(q_['c'], q_['hb'], 12) / np.bincount(q_['c'], minlength=12)
def rates(v):
    r, o, R_, O, T_ = v; return (1 - np.minimum(1, tk * T_)) * np.interp((line - rnd(seen, R_) - off + O) / sd, gx, gp), 1 / (1 + np.exp(np.clip((rnd(u_, r) - o - fr) / .085, -30, 30)))
def chain(p, q):
    m = lambda x: np.bincount(c, x, 12) / np.bincount(c, minlength=12); B = m((1 - p) * (1 - q)) * (1 - HB); K1 = m((1 - p) * q + p * WH); F = m(p * (1 - WH - IP)); X = m(p * IP); f = np.zeros((4, 3)); f[0, 0] = 1; bb = k = 0.
    for b in range(4):
        for s in range(3):
            i = 3 * b + s; a = f[b, s]
            if s == 2: a = a / (1 - F[i]); k += a * K1[i]
            else: f[b, s + 1] += a * (K1[i] + F[i])
            if b == 3: bb += a * B[i]
            else: f[b + 1, s] += a * B[i]
    return 100 * bb, 100 * k, 100 * (1 - B[0] - HB[0])
def main():
    t = np.array([0, 0, 0, 0, 1.]); p0, q0 = rates(t); b0 = chain(p0, q0); mp = ps; mq = np.where(ok, pc, q0); print(f"today by arithmetic: walks {b0[0]:.2f}, strikeouts {b0[1]:.2f}, first-pitch strikes {b0[2]:.2f}\nchange with:  walks, strikeouts, first-pitch strikes"); row = lambda n, p, q: print(f'  {n:44s}' + ' '.join(f'{x - y:+.2f}' for x, y in zip(chain(p, q), b0)))
    row("MLB's swings at every place and count", mp, q0); row("MLB's calls", p0, mq); row('both', mp, mq)
    for a in A[2:]:
        v = np.array([float(x) for x in a.split(',')]); p, q = rates(v); row(a, p, q); row('   its umpire alone', p0, q); row('   its hitters alone', p, q0); print('      gates', show(v))
        print('      by count, swings less MLB\'s at the same places (today, the point):', ' '.join(f"{CNT[i]} {100 * (p0 - ps)[c == i].mean():+.1f} {100 * (p - ps)[c == i].mean():+.1f};" for i in range(12)))
if __name__ == '__main__': main()
