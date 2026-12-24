# The arithmetic: any five numbers -> all eight gates, from probe seasons (probe.py). Fits them, corrected by what the last seasons read above the arithmetic.
# PROBE=ARM reads another arm's probe seasons.
#   python3 fit.py PIT_DIR SEEDS [--at=r,o,R,O,T] [--add=JSON of gate: points read above the arithmetic] [--take=1] [--map]
import sys, os, json, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from sum import C, S; from lib import *
pos = [a for a in sys.argv[1:] if not a.startswith('--')]; opt = dict((a[2:].split('=', 1) + [True])[:2] for a in sys.argv[1:] if a.startswith('--')); GI = [g[0] for g in GATES]; LIM = np.array([2, 2.62, 3.37, 2, 2, 2, .5, .5])
x = np.concatenate([np.fromfile(f'{pos[0]}/{os.environ.get("PROBE", "probe")}-{s}.probe', '<f4').reshape(-1, 12) for s in pos[1].split(',')]); c = x[:, 10].astype(int); d = dict(px=x[:, 0], z=x[:, 1], t=x[:, 9].astype('u1'), b=(c // 3).astype('u1'), s=(c % 3).astype('u1'), sl=x[:, 11].astype('u1'), sw=np.zeros(len(x), bool), hb=np.zeros(len(x), bool)); d = place(d, BOT, TOP); G = regions(d)
seen = dict(a=abs(x[:, 2]) - W, bb_=np.maximum(BOT - x[:, 3], x[:, 3] - TOP)); off, sd, fr, line, tk = x[:, 4], x[:, 5], x[:, 6], x[:, 7], x[:, 8]; pc, ps = C.at(d), S.at(d); ok = ~np.isnan(pc); gx = np.linspace(-6, 6, 4001); gp = np.array([.5 * (1 + math.erf(v / math.sqrt(2))) for v in gx]); u_ = {k: d[k] for k in ('a', 'bb_')}; I = {k: np.where(v)[0] for k, v in G.items()}
def gates(v):
    r, o, R_, O, T_ = v; p = (1 - np.minimum(1, tk * T_)) * np.interp((line - rnd(seen, R_) - off + O) / sd, gx, gp); q = 1 / (1 + np.exp(np.clip((rnd(u_, r) - o - fr) / .085, -30, 30))); out = []
    for g, rg, k in GATES:
        i = I[rg]
        if k == 'cs': i = i[ok[i]]; w = 1 - p[i]; out.append(100 * (w * (q[i] - pc[i])).sum() / w.sum())
        else: out.append(100 * (p[i] - ps[i]).mean())
    return np.array(out)
add = np.array([json.loads(opt.get('add', '{}')).get(g, 0.) for g in GI]); show = lambda v: ' '.join(f'{g}:{m:+.2f}' for g, m in zip(GI, gates(v) + add))
if __name__ == '__main__':
    base = np.array([0, 0, 0, 0, 1.]); print('today, arithmetic', show(base))
    if 'at' in opt: print('at', opt['at'], show(np.array([float(q) for q in opt['at'].split(',')]))); sys.exit()
    for free in ([0, 1, 2, 3], [0, 1, 2, 3, 4]) if 'take' not in opt else ([0, 1, 2, 3, 4],):
        v = np.array([.5, .03, .8, .08, 1.]); f = lambda v: (gates(v) + add) / LIM; h = np.array([.02, .005, .03, .01, .1])
        for it in range(8):                                             # Gauss-Newton with a halved step where it doesn't help
            e = f(v); Jm = np.array([(f(v + h * (np.arange(5) == k)) - e) / h[k] for k in free]).T; st = np.linalg.lstsq(Jm, -e, rcond=None)[0]; t = 1.
            while t > .05:
                w = v.copy(); w[free] += t * st; w = np.clip(w, [0, -.2, 0, -.2, 0], [1, .3, 1.5, .5, 1.25])
                if (f(w) ** 2).sum() < (e ** 2).sum(): break
                t /= 2
            if t <= .05 or abs(w - v).max() < 5e-4: break
            v = w
        print('fitted' + (' with takes' if 4 in free else ''), np.round(v, 3).tolist(), show(v), f'sum of squares {(f(v) ** 2).sum():.2f}, worst {abs(f(v)).max():.2f} of a limit')
