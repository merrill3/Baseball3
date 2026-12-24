# The arithmetic for one round: from an arm's own seasons (.probe, .pit) and its levers, every gate and count as chances for any corners, lines, takes and umpire; then the levers that bring them nearest.
#   python3 fit.py PIT_DIR ARM LEVERS_IN.json SEEDS [OUT.json] [--parts=U,S,Z] [--R=0.7] [--K=points of strikeouts wanted, by reach] [--soft=0.5] [--two=points: swings in the zone with two strikes aimed that much off MLB's] [--behind=points: zone % behind in the count aimed that much under 2025's, toward 4b2's lines by type]
# U: callRound, callOut, callBall, callStrike. S: eyeRound, line, take (eyeOut only shifts every line, so it stays as it is). Z: CPU.pitch.zone.
from join import *; from concurrent.futures import ThreadPoolExecutor
LIM = np.array([2, 2.62, 3.37, 2, 2, 2]); gx = np.linspace(-6, 6, 4001); gp = np.array([.5 * (1 + math.erf(v / math.sqrt(2))) for v in gx]); Phi = lambda v: np.interp(v, gx, gp); lgs = lambda v: 1 / (1 + np.exp(-np.clip(v, -30, 30)))
LINE = [[-0.07, 0.01, 0.19], [-0.07, 0.04, 0.19], [-0.08, -0.02, 0.17], [-0.3, -0.05, 0.14]]; TAKE = [[0.44, 0.1, 0.009], [0.22, 0.1, 0.009], [0.25, 0.03, 0.009], [0.8, 0.1, 0.009]]; ZONE = [[0.5967, 0.4829, 0.2982], [0.6390, 0.5577, 0.3934], [0.6891, 0.6651, 0.5186], [0.6732, 0.6931, 0.6683]]
M = json.load(open(H + '/mlb.json')); wc = np.array(M['calls n'], float); ws = np.array(M['in n'] + M['off n'], float)
class Side:
    def __init__(s, pdir, arm, L, seeds):
        x = np.concatenate([np.fromfile(f'{pdir}/{arm}-{k}.probe', '<f4').reshape(-1, 12) for k in seeds]); c = x[:, 10].astype(int); f = np.zeros(len(x), bool)
        d = dict(px=x[:, 0], z=x[:, 1], t=x[:, 9].astype('u1'), b=(c // 3).astype('u1'), s=(c % 3).astype('u1'), sl=x[:, 11].astype('u1'), sw=f, hb=f, cs=f); d = b4.place(d, BOT, TOP); d['e'] = np.maximum(d['a'], d['bb_']); s.d, s.c = d, c; s.w = want(d, surfaces()); s.R = regions(d)
        s.seen = dict(a=abs(x[:, 2]) - HW, bb_=np.maximum(BOT - x[:, 3], x[:, 3] - TOP)); s.off, s.sd, s.fr = x[:, 4], x[:, 5], x[:, 6]; s.agg = x[:, 7] - np.ravel(L.get('CPU.swing.line', LINE))[c]; s.tf = x[:, 8] / np.maximum(1e-9, np.ravel(L.get('CPU.swing.take', TAKE))[c]); s.u = {k: d[k] for k in ('a', 'bb_')}; s.i = [np.where(c == k)[0] for k in range(12)]
        q = b4.pit([f'{pdir}/{arm}-{k}.pit' for k in seeds]); P = np.concatenate([np.fromfile(f'{pdir}/{arm}-{k}.pit', DT)['f'] for k in seeds]); e2 = np.maximum(q['a'], q['bb_']); z = lambda a, b, e, g, two: (np.searchsorted([-.4, -.2, 0, .15, .3, .6, 1], e) * 2 + ((a > 0) & (b > 0))) * 6 + g * 2 + two
        z2 = z(q['a'], q['bb_'], e2, q['g'], q['s'] == 2); m = q['sw']; n = np.bincount(z2[m], minlength=96) + 1e-9; z1 = z(d['a'], d['bb_'], d['e'], d['g'], d['s'] == 2); s.WH = (np.bincount(z2[m], ((P & 2) > 0)[m], 96) / n)[z1]; s.IP = (np.bincount(z2[m], ((P & 4) > 0)[m], 96) / n)[z1]; s.HB = np.bincount(q['c'], q['hb'], 12) / np.bincount(q['c'], minlength=12); s.zone = 100 * np.bincount(q['c'], e2 <= 0, 12) / np.bincount(q['c'], minlength=12)
    def swing(s, R, line, take, O): return (1 - np.minimum(1, np.ravel(take)[s.c] * s.tf)) * Phi((np.ravel(line)[s.c] + s.agg - rnd(s.seen, R) - s.off + O) / s.sd)
    def call(s, r, o, b, k): return lgs((o + b * s.d['b'] + k * s.d['s'] + s.fr - rnd(s.u, r)) / .085)
    def chain(s, p, q):
        c = s.c; m = lambda x: np.bincount(c, x, 12) / np.bincount(c, minlength=12); B = m((1 - p) * (1 - q)) * (1 - s.HB); K1 = m((1 - p) * q + p * s.WH); F = m(p * (1 - s.WH - s.IP)); f = np.zeros((4, 3)); f[0, 0] = 1; bb = k = 0.
        for b in range(4):
            for t in range(3):
                i = 3 * b + t; a = f[b, t]
                if t == 2: a = a / (1 - F[i]); k += a * K1[i]
                else: f[b, t + 1] += a * (K1[i] + F[i])
                if b == 3: bb += a * B[i]
                else: f[b + 1, t] += a * B[i]
        return np.array([100 * bb, 100 * k, 100 * (1 - B[0] - s.HB[0])])
def read(o):                                                           # gates 1-6, calls by count, swings by cell
    return np.array([miss(o[g]) for g in '123456']), miss(o['calls']), np.concatenate([miss(o['in']), miss(o['off'])])
def solve(s, R, O, line, take, aim):                                   # each count's line and take so that its two cells sit at aim (points off MLB); the take can't go under 0
    rs = rnd(s.seen, R); ln, tk = np.ravel(line).copy(), np.ravel(take).copy()
    def one(k):
        i = s.i[k]; iz = s.d['e'][i] <= 0; w = s.w['S'][i]; ti = w[iz].mean() + aim[k] / 100; to = w[~iz].mean() + aim[12 + k] / 100; base = s.agg[i] - rs[i] - s.off[i] + O; sd = s.sd[i]; tf = s.tf[i]; l, t = ln[k], tk[k]; f = lambda l, t: (lambda p: np.array([p[iz].mean() - ti, p[~iz].mean() - to]))((1 - np.minimum(1, t * tf)) * Phi((l + base) / sd)); W = np.array([iz.mean(), 1 - iz.mean()]) ** .5
        for _ in range(8):
            e = f(l, t); J = np.array([(f(l + .01, t) - e) / .01, (f(l, t + .01) - e) / .01]).T; st = np.linalg.lstsq(J * W[:, None], -e * W, rcond=None)[0]
            if t + st[1] < 0: st = np.array([-(J[:, 0] * W) @ ((e - J[:, 1] * t) * W) / ((J[:, 0] * W) ** 2).sum(), -t])
            l += np.clip(st[0], -.1, .1); t += st[1]
            if abs(st).max() < 1e-4: break
        return l, t
    with ThreadPoolExecutor(4) as P: r = list(P.map(one, range(12)))
    return np.array([x[0] for x in r]), np.array([x[1] for x in r])
def show(n, s, L, h=None):
    g, c, w = read(sums(s.d, s.w, *(v := (s.swing(L.get('CPU.swing.eyeRound', 0), L.get('CPU.swing.line', LINE), L.get('CPU.swing.take', TAKE), L.get('CPU.swing.eyeOut', 0)), s.call(L.get('PITCH.callRound', 0), L.get('PITCH.callOut', 0), L.get('PITCH.callBall', 0), L.get('PITCH.callStrike', 0)))))); ch = s.chain(*v)
    f = lambda v: ' '.join(f'{x:+.1f}' for x in v); print(f"{n}\n  gates 1-6 {f(g)} (limits 2 2.6 3.4 2 2 2)\n  calls by count {f(c)}  mean {abs(c) @ wc / wc.sum():.2f}\n  swings in {f(w[:12])}\n  swings off {f(w[12:])}  mean {abs(w) @ ws / ws.sum():.2f}\n  chain: walks {ch[0]:.2f} strikeouts {ch[1]:.2f} first-pitch strikes {ch[2]:.2f}"); return ch
if __name__ == '__main__':
    pos = [a for a in sys.argv[1:] if a[:2] != '--']; opt = dict((a[2:].split('=', 1) + [True])[:2] for a in sys.argv[1:] if a[:2] == '--'); pd_, arm, fi, se = pos[:4]; L = json.load(open(fi)); s = Side(pd_, arm, L, [int(x) for x in se.split(',')]); parts = opt.get('parts', 'U,S,Z').split(','); c0 = show('as played', s, L); N = dict(L)
    if 'S' in parts:
        O = L.get('CPU.swing.eyeOut', 0); aim = np.zeros(24); two = float(opt.get('two', 0)); aim[[2, 5, 8, 11]] = two; best = None
        for R in ([float(opt['R'])] if 'R' in opt else np.arange(.4, 1.01, .1)):
            ln, tk = solve(s, R, O, L.get('CPU.swing.line', LINE), L.get('CPU.swing.take', TAKE), aim); p = s.swing(R, ln, tk, O); g = read(sums(s.d, s.w, p, s.call(L['PITCH.callRound'], L['PITCH.callOut'], L.get('PITCH.callBall', 0), L.get('PITCH.callStrike', 0))))[0]; e = ((g[3:] / 2) ** 2).sum(); print(f'  R {R:.2f}: gates 4-6 {g[3]:+.2f} {g[4]:+.2f} {g[5]:+.2f}, squares {e:.2f}')
            if best is None or e < best[0]: best = (e, R, ln, tk)
        _, R, ln, tk = best; N['CPU.swing.eyeRound'] = round(float(R), 4); N['CPU.swing.line'] = np.round(ln.reshape(4, 3), 4).tolist(); N['CPU.swing.take'] = np.round(tk.reshape(4, 3), 4).tolist()
    if 'U' in parts:
        p = s.swing(N.get('CPU.swing.eyeRound', 0), N.get('CPU.swing.line', LINE), N.get('CPU.swing.take', TAKE), N.get('CPU.swing.eyeOut', 0)); v = np.array([L['PITCH.callRound'], L['PITCH.callOut'], L.get('PITCH.callBall', 0), L.get('PITCH.callStrike', 0)]); soft = float(opt.get('soft', .8)); free = [0, 1, 2, 3] if 'level' not in opt else [0, 1]
        def f(v): g, c, _ = read(sums(s.d, s.w, p, s.call(*v))); return np.concatenate([g[:3] / LIM[:3], c / soft * np.sqrt(wc / wc.sum())])
        for _ in range(6):
            e = f(v); h = np.array([.02, .005, .003, .003]); J = np.array([(f(v + h * (np.arange(4) == k)) - e) / h[k] for k in free]).T; st = np.linalg.lstsq(J, -e, rcond=None)[0]; v[free] += st
            if abs(st).max() < 5e-4: break
        for k, x in zip(('callRound', 'callOut', 'callBall', 'callStrike'), v): N['PITCH.' + k] = round(float(x), 4)
    if 'Z' in parts: g = np.array(M['zone']) - s.zone; g[[3, 6, 7, 9, 10, 11]] -= float(opt.get('behind', 0)); print('  zone %, ours less MLB 2025:', (s.zone - np.array(M['zone'])).round(1).tolist()); N['CPU.pitch.zone'] = np.round(np.array(L.get('CPU.pitch.zone', ZONE)) + g.reshape(4, 3) / 100 / .5, 4).tolist()
    if 'K' in opt:
        x = 1 - float(opt['K']) / 30
        for t in lib3.T: N[f'TYPE.{t}.reach'] = round(N[f'TYPE.{t}.reach'] * x, 4)
        print(f'  reach x {x:.4f}')
    c1 = show('the new levers, on these pitches', s, N); print('  change by the chain (without zone % and reach):', np.round(c1 - c0, 2).tolist()); print({k: N[k] for k in N if k[:5] == 'PITCH' or k.startswith('CPU.swing')})
    if len(pos) > 4: json.dump(N, open(pos[4], 'w')); print('->', pos[4])
