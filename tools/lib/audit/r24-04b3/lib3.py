# Shared by step 4b3's scripts: a side's pitches (MLB's pack or the engine's .pit files), the chain through the 12 counts, and the seven parts as tables by place, type and count.
#   P where pitches go (and of which type)   U the umpire on takes   S swings   W whiffs a swing   F fouls a contact   C wOBA on balls in play   H hit batters on takes
import sys, os, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../r24-04b4'); from lib import place, cut, regions, rnd, DT, BOT, TOP, W as HW, CNT, T, TG
WV = np.array([0, .7, .7, 0, .9, 1.25, 1.6, 2., 0, 0, 0, 0], 'f4'); BB = HB = .7; PARTS = 'PUSWFCH'
NAMES = dict(P='where pitches go', U='the umpire', S='swings', W='whiffs a swing', F='fouls', C='contact quality', H='hit batters')
def finish(d, bot, top): d['t'] = np.minimum(d['t'], 7); d['sw'] = np.isin(d['o'], (2, 3, 4)); d['hb'] = d['o'] == 5; d['cs'] = d['o'] == 1; place(d, bot, top); d['e'] = np.maximum(d['a'], d['bb_']); return d
def mlb(npz, years, plain=True):
    z = np.load(npz); m = np.isin(z['y'], list(years)); m = m & z['plain'] if plain else m; d = {k: z[k][m] for k in z.files}; return finish(d, d['bot'], d['top'])
def engine(files):                                                    # one side's seasons together; pa: a new plate appearance after an ended one, a new batter or a new 0-0
    X = [np.fromfile(f, DT) for f in files]; out = []
    for k, x in enumerate(X):
        f = x['f']; o = np.where(f & 64, 5, np.where(f & 4, 4, np.where(f & 2, 2, np.where(f & 1, 3, np.where(x['cs'] == 1, 1, 0))))).astype('u1'); end = (f & 8) > 0; new = np.r_[True, end[:-1] | (x['bid'][1:] != x['bid'][:-1]) | ((x['b'][1:] == 0) & (x['s'][1:] == 0))]; pa = np.cumsum(new) - 1; n = pa[-1] + 1
        w = np.zeros(n, 'f4'); w[pa[end]] = WV[x['o'][end]]; ok = np.zeros(n, bool); ok[pa[end]] = ~np.isin(x['o'][end], (8, 9)); r = np.zeros(n, 'u1'); r[pa[end]] = np.where(x['o'][end] == 1, 1, np.where(x['o'][end] == 3, 2, np.where(x['o'][end] == 2, 3, 0))); m = ok[pa]
        out.append({**{a: x[a][m] for a in ('px', 'z', 't', 'b', 's', 'sl', 'tl', 'pid', 'bid')}, 'o': o[m], 'end': end[m], 'w': w[pa][m], 'res': r[pa][m], 'pa': pa[m] + k * 10 ** 7, 'gm': np.full(m.sum(), k)})
    d = {a: np.concatenate([y[a] for y in out]) for a in out[0]}; return finish(d, BOT, TOP)
def real(d): e = d['end']; c0 = d['c'] == 0; return np.array([100 * (d['res'][e] == 1).mean(), 100 * (d['res'][e] == 2).mean(), 100 * ((d['o'] != 0) & (d['o'] != 5))[c0].mean(), 1000 * d['w'][e].mean()])
def after(d):                                                          # wOBA of the plate appearances that reached each count
    k = np.unique(d['pa'] * 12 + d['c'], return_index=True)[1]; return 1000 * np.bincount(d['c'][k], d['w'][k], 12) / np.bincount(d['c'][k], minlength=12)
def tally(d):                                                          # each count's own outcomes: ball, strike, foul, in play, hit; wOBA in play
    c = d['c']; n = np.bincount(c, minlength=12); f = lambda *o: np.bincount(c, np.isin(d['o'], o), 12) / n; ip = d['o'] == 4; return f(0), f(1, 2), f(3), f(4), f(5), np.bincount(c[ip], d['w'][ip], 12) / np.maximum(1, np.bincount(c[ip], minlength=12))
def chain(B, K, F, X, H, w, each=False):                              # walks %, strikeouts %, first-pitch strikes %, wOBA x 1000 (and wOBA after every count)
    f = np.zeros((5, 4)); f[0, 0] = 1; bb = k = 0.; v = np.zeros((5, 4)); v[4] = BB; v[:4, 3] = 0
    for b in range(4):
        for s in range(3):
            i = 3 * b + s; a = f[b, s] / (1 - F[i] if s == 2 else 1); bb += a * B[i] if b == 3 else 0; k += a * K[i] if s == 2 else 0; f[b + 1, s] += a * B[i]
            if s < 2: f[b, s + 1] += a * (K[i] + F[i])
    for b in (3, 2, 1, 0):
        for s in (2, 1, 0):
            i = 3 * b + s; r = B[i] * v[b + 1, s] + H[i] * HB + X[i] * w[i]; v[b, s] = r / (1 - F[i]) if s == 2 else r + (K[i] + F[i]) * v[b, s + 1]
    o = np.array([100 * bb, 100 * k, 100 * (1 - B[0] - H[0]), 1000 * v[0, 0]]); return (o, 1000 * v[:4, :3].ravel()) if each else o
# ---- the tables: a level for each count x type group x distance from the edge (C: count x type), a value for each place, type (S, W, F also two strikes or not), added up (on the log odds but for C); the levels' margins are met exactly
sg = lambda x: 1 / (1 + np.exp(-np.clip(x, -30, 30)))
def keys(d):                                                           # each pitch's cells
    c, g, t, two = d['c'], d['g'], d['t'].astype(int), (d['s'] == 2).astype(int); sc, NS = cut(d, .1, [.45, .65, .9, 1.3]); uc, NU = cut(d, .05, [.45]); cc, NC = cut(d, .15, [.5]); up = np.clip((d['h'] * 3).astype(int), 0, 2)
    hc = np.searchsorted([.2, .5, .8, 1, 1.2, 1.4, 1.6, 1.8, 2.1, 2.5], d['u'] - HW) * 3 + up
    z = (c * 3 + g) * 7 + np.searchsorted([-.4, -.2, 0, .15, .3, .6], d['e']); st = (sc * 8 + t) * 2 + two  # a level by distance too: hitters are choosier in some counts, not only quieter
    return {'S': (z, st), 'U': (z, uc), 'W': (z, st), 'F': (z, st), 'C': (c * 8 + t, cc * 3 + g), 'H': (np.zeros(len(c), int), hc)}, {'S': (252, NS * 16), 'U': (252, NU), 'W': (252, NS * 16), 'F': (252, NS * 16), 'C': (96, NC * 3), 'H': (1, 33)}
def fit(i, j, y, N, lin=False, w=None, rounds=40):
    nA, nB = N; q, inv = np.unique(i.astype(np.int64) * nB + j, return_inverse=True); n = np.bincount(inv, w); k = np.bincount(inv, y if w is None else y * w); i, j = q // nB, q % nB; A, B = np.zeros(nA), np.zeros(nB)
    if lin:
        A[:] = k.sum() / n.sum()
        for _ in range(rounds): B = np.bincount(j, k - n * A[i], nB) / (np.bincount(j, n, nB) + 60); A = A + np.bincount(i, k - n * (A[i] + B[j]), nA) / (np.bincount(i, n, nA) + 1e-9)
        return A, B
    for _ in range(rounds):
        p = sg(A[i] + B[j]); B = B + np.clip((np.bincount(j, k - n * p, nB) - .3 * B) / (np.bincount(j, n * p * (1 - p), nB) + .3), -1.5, 1.5); p = sg(A[i] + B[j]); A = A + np.clip(np.bincount(i, k - n * p, nA) / (np.bincount(i, n * p * (1 - p), nA) + 1e-3), -1.5, 1.5)
    return A, B
def tables(d, which='USWFCH'):
    K, N = keys(d); sw, tk, ct, ip = d['sw'], ~d['sw'], np.isin(d['o'], (3, 4)), d['o'] == 4; spec = {'S': (np.ones(len(sw), bool), sw), 'U': (tk & ~d['hb'], d['cs']), 'W': (sw, d['o'] == 2), 'F': (ct, d['o'] == 3), 'C': (ip, d['w']), 'H': (tk, d['hb'])}
    return {p: fit(K[p][0][spec[p][0]], K[p][1][spec[p][0]], spec[p][1][spec[p][0]].astype('f8'), N[p], p == 'C') for p in which}
def cells(d):                                                          # a side's pitches gathered by all their cells together: (count, keys, how many)
    K, N = keys(d); code = np.zeros(len(d['c']), np.int64)
    for a, m in ((d['c'] * 8 + d['t'], 96), (K['S'][0] % 7, 7), (K['S'][1] // 16, N['S'][1] // 16), (K['U'][1], N['U'][1]), (K['C'][1] // 3, N['C'][1] // 3), (K['H'][1], 33)): code = code * m + a
    _, k, n = np.unique(code, return_index=True, return_counts=True); return d['c'][k], {p: (K[p][0][k], K[p][1][k]) for p in K}, n.astype('f8')
def at(tab, key, p): x = tab[p][0][key[p][0]] + tab[p][1][key[p][1]]; return x if p == 'C' else sg(x)
class Swap:                                                            # sides: {name: (cells, tables)}; rates worked out once a side's pitches and tables
    def __init__(s, sides): s.x = sides; s.m = {}
    def r(s, P, p, side):
        if (P, p, side) not in s.m: s.m[P, p, side] = at(s.x[side][1], s.x[P][0][1], p)
        return s.m[P, p, side]
    def counts(s, who):                                                # who: {part: side}
        P = who['P']; c, _, n = s.x[P][0]; g = {p: s.r(P, p, who[p]) for p in 'USWFCH'}; N = np.bincount(c, n, 12); m = lambda v: np.bincount(c, n * v, 12) / N
        tk, ct = 1 - g['S'], g['S'] * (1 - g['W']); h = m(tk * g['H']); q = m(tk * (1 - g['H']) * g['U']); b = m(tk * (1 - g['H']) * (1 - g['U'])); x = m(ct * (1 - g['F'])); return b, q + m(g['S'] * g['W']), m(ct * g['F']), x, h, m(ct * (1 - g['F']) * g['C']) / x
    def go(s, who, each=False): return chain(*s.counts(who), each=each)
def one(side, **k): return {**{p: side for p in PARTS}, **k}
