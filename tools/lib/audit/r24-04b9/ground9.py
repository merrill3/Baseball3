# Ground balls by type under other numbers, by arithmetic: the chance of a grounder by where the bat meets the ball (today's balls in play), over the offsets each point leaves in the fair core.   SCR=.. python3 ground9.py [POINT ..]   prints it beside the played arms; Ground(o) is used by next9.py
from arith9 import *
MLBG = np.array([34.21, 57.03, 40.24, 43.49, 35.6, 47.47, 51.18, 54.85]); USE = None
class Ground:
    def __init__(g, o, d):                                              # o: the thinned swings; d: every swing (for the fit)
        from sklearn.linear_model import LogisticRegression as LR
        g.o = o; g.u = np.linspace(-.975, .975, 40); k = d['res'] == 3; g.fit = {}
        for t in range(8): m = k & (d['t'] == t) & np.isfinite(d['la']); g.fit[t] = LR(max_iter=300).fit(g.X(d['off'][m], d['z_'][m], d['s'][m] == 2), d['la'][m] < 10)
        g.k = k
    def X(g, off, z, two): return np.column_stack([off, off ** 2, off ** 3, z - 2.5, (z - 2.5) ** 2, two, off * two])
    def run(g, **a):                                                     # -> ground %, by type; the same shifts as Swings.run
        o, d = g.o, g.o.d; ro = o.run; keep = {}
        side, height, rnd, ch, core = a.get('side', (0, 0)), a.get('height', (0, 0)), a.get('round', 0.), a.get('chase'), a.get('core')
        chv = d['ch'] if not ch else np.select([d['t'] == t for t in ch], list(ch.values()), d['ch']); i = d['u'] > 0; e = dist(d['a'] + np.where(i, *side), d['v'] + np.where(d['up'], *height), rnd); loc = 2.4 * np.maximum(0, e + .8) + 3. * chv * np.maximum(0, e)
        kk = d['kk'] * d['eff'] * d['short'] * (np.asarray(a.get('share', SHARE)) / o.share0)[d['s']]; sd = kk * np.sqrt(d['csd'] ** 2 + (d['mm'] * loc) ** 2 + d['bb'] ** 2); f = (np.asarray(a.get('reach', REACH)) / o.reach0)[d['t']]; w = 1 if core is None else core; c = np.minimum(d['core'] * f * w, d['r0'] * f)
        out = []
        for t in range(8):
            m = (d['t'] == t) & ~o.dead & (c > 0); W = 0; G = 0; ww = np.broadcast_to(w, m.shape)[m]
            for u in g.u: x = u * c[m]; p = np.exp(-.5 * ((x - d['mean'][m]) / sd[m]) ** 2) / sd[m] * c[m] * (1 - o.line[m]); q = g.fit[t].predict_proba(g.X(x / ww / f[m], d['z_'][m], d['s'][m] == 2))[:, 1]; W += p.sum(); G += (p * q).sum()
            out.append(100 * G / W)
        return np.array(out)
def args(L):
    M = L.get('SWING.missAt'); F = L.get('SWING.fairShare'); a = {}
    if M: a.update(side=(M['inside'], M['outside']), height=(M['up'], M['low']), round=M['round'], chase={1: L['TYPE.SI.chase'], 2: L['TYPE.FC.chase']}, reach=[L[f'TYPE.{t}.reach'] for t in T], share=[L['SWING.noStrike'], L['SWING.oneStrike'], L['SWING.twoStrike'][0]])
    return a, F
def core(d, F): return None if F is None else np.array([F[t] for t in T])[d['t']] * np.where(d['s'] == 2, F['two'], 1) * np.exp(-F.get('off', 0) * np.clip((d['e'] + .3) / .6, 0, 1))
if __name__ == '__main__':
    d = eng(S + '/pit', 'today', list(range(104, 116))); o = Swings(d, 25); G = Ground(o, d); base = G.run(); pl = lambda a: np.mean([[json.load(open(f'{H}/out/seasons/{a}-{s}.json'))['types'][t]['ground'] for t in T] for s in range(104, 116)], 0); t0 = pl('today'); print('today played', t0.round(2), 'arithmetic', base.round(2))
    for a in sys.argv[1:]: L, F = args(json.load(open(f'{H}/points/{a}.json'))); r = G.run(**L, core=core(o.d, F)) - base; print('%-4s change by arithmetic' % a, r.round(2)); print('     played             ', (pl(a) - t0).round(2)) if os.path.exists(f'{H}/out/seasons/{a}-104.json') else None
