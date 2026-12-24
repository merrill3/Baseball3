# One round's arithmetic: from an arm's own seasons (.rec, .probe) and its levers, the line and take by count, the lean and take by type and the sinker's two-strike lean that bring swings to MLB's by count (4b5's table) and by type (surface8.npz) at once; then walks, strikeouts and whiffs through the counts.
#   python3 fit8.py PIT_DIR ARM LEVERS_IN.json SEEDS [OUT.json] [--R=radius of the hitters' corners] [--free=lean,take,two] [--two=SI | all] [--whiffs=0.5: turn reach so that whiffs land that share of the way from today's to MLB's] [--reach=x: every reach x this]
#   --in2=points: swings in the zone with two strikes aimed that much off MLB's
#   --by2=a,b,c,d: the same for 0-2, 1-2, 2-2, 3-2 by count only; --w02: more weight on swings in the zone at 0-2
#   --aim=eight whiff rates to land on instead; --w2, --w30: more weight on swings off the zone with two strikes, and on 3-0
#   The probe's line and take are the count's, before the type's part. Elasticity of whiffs to reach: -1.9 (480b), or --el=
from lib8 import *; import json; sys.path[:0] = [H + '/../r24-04b5']; import join; from join import surfaces, want, keys, regions
LINE = [[-0.0904, 0.0113, 0.1343], [-0.0578, 0.0252, 0.1936], [-0.082, 0.0228, 0.215], [-0.2967, -0.0465, 0.1977]]; TAKE = [[0.4429, 0.1441, 0.0476], [0.2817, 0.1236, 0.0456], [0.2954, 0.1145, 0.0442], [0.7951, 0.1493, 0.043]]; REACH = dict(FF=1.0504, SI=1.3196, FC=1.1059, SL=.9861, ST=1.1009, CU=1.0395, CH=1.0593, FS=.9949); WH = json.load(open(H + '/targets.json'))['whiff']
pos = [a for a in sys.argv[1:] if a[:2] != '--']; opt = dict((a[2:].split('=', 1) + ['1'])[:2] for a in sys.argv[1:] if a[:2] == '--'); L = json.load(open(pos[2])) if os.path.exists(pos[2]) else {}; d = rec(pos[0], pos[1], [int(x) for x in pos[3].split(',')], True); c, t, z = d['c'], d['t'].astype(int), d['zone'].astype(int); two = (d['s'] == 2) * 1
g = dict(px=d['px'], z=d['z'], t=d['t'], b=d['b'], s=d['s'], sl=d['sl'].astype('u1'), sw=d['sw'], hb=d['hb'], cs=d['cs']); g = join.b4.place(g, BOT, TOP); g['e'] = np.maximum(g['a'], g['bb_']); g['g'] = join.lib3.TG[g['t']]; X = surfaces(); K, _ = keys(g); wS = join.lib3.at(X, K, 'S'); w4 = X['s4'].at(g); w8 = want8(d); REG = regions(g)
l0, t0 = np.ravel(L.get('CPU.swing.line', LINE)), np.ravel(L.get('CPU.swing.take', TAKE)); W0 = L.get('CPU.swing.type') or {k: dict(lean=0, two=0, take=1) for k in T}; agg = d['line'] - l0[c]; tf = d['tk'] / np.maximum(1e-9, t0[c]); lt = lambda x: np.log(x / (1 - x))
R0 = L.get('CPU.swing.eyeRound', .82); R = float(opt.get('R', R0)); base = agg - edge(d['sx'], d['sz'], R) - d['o'] + L.get('CPU.swing.eyeOut', .097); base0 = agg - edge(d['sx'], d['sz'], R0) - d['o'] + L.get('CPU.swing.eyeOut', .097); sd = d['nsd']; cell = (c * 8 + t) * 2 + z; N = np.bincount(cell, minlength=192); phi = lambda v: np.exp(-v * v / 2) / 2.50662827
def P(l, tk, le, o, tw, b=base, der=False):                            # o: log odds of the type's take
    a = np.clip(np.ravel(tk)[c] * tf, 1e-9, .995); q = 1 / (1 + (1 - a) / a * np.exp(-o[t])); v = (np.ravel(l)[c] + le[t] + tw[t] * two + b) / sd; F = Phi(v); p = (1 - q) * F
    return (p, (1 - q) * phi(v) / sd, -q * (1 - q) * F) if der else p
v0 = (l0, t0, np.array([W0[k]['lean'] for k in T]), np.log([W0[k]['take'] for k in T]), np.array([W0[k]['two'] for k in T])); p0 = P(*v0, b=base0); print('check, swings that happened less worked out: %.3f points' % (100 * (d['sw'].mean() - p0.mean())))
bc = lambda x: np.bincount(cell, x, 192); SC, S8 = bc(wS), bc(w8); CI, TI, ZI = np.arange(192) // 16, np.arange(192) // 2 % 8, np.arange(192) % 2; TW = CI % 3 == 2
rows = [(CI == k) & (ZI == q) for k in range(12) for q in (1, 0)]; rowt = [(TI == k) & (ZI == q) & (TW == h) for k in range(8) for q in (0, 1) for h in (False, True)]; A = np.array(rows + rowt, float); n = A @ N; tgt = np.r_[A[:24] @ SC, A[24:] @ S8]; in2 = float(opt.get('in2', 0)); tgt[[4, 10, 16, 22]] += in2 / 100 * n[[4, 10, 16, 22]]; tgt[27::4] += in2 / 100 * n[27::4]; by2 = [float(v) for v in opt.get('by2', '0,0,0,0').split(',')]; tgt[[4, 10, 16, 22]] += np.array(by2) / 100 * n[[4, 10, 16, 22]]; wt = np.sqrt(n / n.sum()); wt[24:] *= np.where(np.arange(32) % 4 == 1, float(opt.get('w2', 1)) ** .5, 1); wt[18:20] *= float(opt.get('w30', 1)) ** .5; wt[4] *= float(opt.get('w02', 1)) ** .5; fr = opt.get('free', 'lean,take,two').split(','); ts = range(8) if opt.get('two') == 'all' else [1]
def solve():
    l, tk, le, o, tw = [np.array(x, float) for x in v0]
    for _ in range(14):
        p, dl, dt = P(l, tk, le, o, tw, der=True); r = (A @ bc(p) - tgt) / n * 100 * wt; Dl, Dt = bc(dl), bc(dt); J = []
        for k in range(12): J.append(A @ (Dl * (CI == k)))
        for k in range(12): J.append(A @ (Dt * (CI == k)))
        for k in range(8): J.append(A @ (Dl * (TI == k)) * ('lean' in fr))
        for k in range(8): J.append(A @ (Dt * (TI == k)) * ('take' in fr))
        for k in range(8): J.append(A @ (Dl * (TI == k) * TW) * ('two' in fr and k in ts))
        J = np.array(J).T / n[:, None] * 100 * wt[:, None]; rid = np.r_[np.zeros(24) + 1e-3, np.zeros(24) + .02]; cur = np.r_[np.zeros(24), le, o, tw]
        st = np.linalg.lstsq(np.r_[J, np.diag(rid)], np.r_[-r, -rid * cur], rcond=None)[0]; l += np.clip(st[:12], -.15, .15); tk = 1 / (1 + np.exp(-(lt(np.clip(tk, 1e-6, .99)) + np.clip(st[12:24], -.8, .8)))); le += np.clip(st[24:32], -.15, .15); o += np.clip(st[32:40], -.5, .5); tw += np.clip(st[40:], -.15, .15)
        if abs(st).max() < 1e-3: break
    return l, tk, le, o, tw
eb = np.searchsorted([-.6, -.4, -.2, -.1, 0, .1, .2, .3, .45, .6, .8, 1, 1.4], d['e']); hz = (eb * 8 + t) * 2 + two; uu = np.searchsorted(np.arange(-.4, .45, .05), d['e']) * 12 + c
def rate(m, y, k, M): return (np.bincount(k[m], y[m], M) + 1e-9) / (np.bincount(k[m], minlength=M) + 1e-6)
sw = d['sw']; wh = rate(sw, d['wh'] * 1., hz, 14 * 16)[hz]; ip = rate(sw, d['ip'] * 1., hz, 14 * 16)[hz]; cs = rate(~sw & ~d['hb'], d['cs'] * 1., uu, 20 * 12)[uu]; hb = np.bincount(c, d['hb'], 12) / np.bincount(c, minlength=12)
def chain(p, wx=np.ones(8)):
    m = lambda x: np.bincount(c, x, 12) / np.bincount(c, minlength=12); w_ = wh * wx[t]; ipx = ip * (1 - w_) / (1 - wh); B, C, W, F = m((1 - p) * (1 - cs)) * (1 - hb), m((1 - p) * cs), m(p * w_), m(p * (1 - w_ - ipx)); f = np.zeros((5, 4)); f[0, 0] = 1; o = np.zeros(3)
    for b in range(4):
        for s in range(3):
            i = 3 * b + s; a = f[b, s] / (1 - F[i] if s == 2 else 1); o += [a * B[i] if b == 3 else 0, a * C[i] if s == 2 else 0, a * W[i] if s == 2 else 0]; f[b + 1, s] += a * B[i]
            if s < 2: f[b, s + 1] += a * (C[i] + W[i] + F[i])
    return 100 * o
def show(nm, p):
    q = bc(p); r = (A @ q - np.r_[A[:24] @ SC, A[24:] @ S8]) / n * 100; T8 = lambda z_, tw_=None: [100 * ((q - S8)[m].sum()) / N[m].sum() for k in range(8) for m in [(TI == k) & (ZI == z_) & (True if tw_ is None else TW == tw_)]]; print(nm); print('   by count, in  ', row(r[0:24:2], '%+5.1f')); print('   by count, off ', row(r[1:24:2], '%+5.1f'))
    for a, b, h in (('off', 0, None), ('in', 1, None), ('off, two', 0, True), ('in, two', 1, True)): x = T8(b, h); m_ = [N[(TI == k) & (ZI == b) & (True if h is None else TW == h)].sum() for k in range(8)]; print(f'   by type, {a:9s}', row(x, '%+5.1f'), '  average %.2f' % (np.abs(x) @ m_ / sum(m_)))
    print('   places (4b5 gates 4, 5, 6):', ' '.join('%+.2f' % (100 * (p - w4)[REG[k] & ~np.isnan(w4)].mean()) for k in ('off2', 'off1', 'inc')))
show('as played', p0); v = solve(); p1 = P(*v); show('new levers, the same pitches', p1); wa, wb = [np.array([(p * wh)[t == k].sum() / p[t == k].sum() * 100 for k in range(8)]) for p in (p0, p1)]; got = np.array([100 * d['wh'][sw & (t == k)].mean() for k in range(8)]); wn = got * wb / wa
tg = got + float(opt.get('whiffs', 1)) * (np.array([WH[k] for k in T]) - got); el = float(opt.get('el', 1.9)); x = np.ones(8) * float(opt.get('reach', 1))
if 'aim' in opt: tg = np.array([float(v) for v in opt['aim'].split(',')]); x = x * (tg / wn) ** (-1 / el)
if 'whiffs' in opt: x = x * (tg / wn) ** (-1 / el)
wx = x ** -el; print('   whiffs: played', row(got, '%5.1f'), '\n   new levers    ', row(wn, '%5.1f'), '\n   and new reach ', row(wn * wx, '%5.1f'), '\n   aimed at      ', row(tg, '%5.1f')); a, b, e = chain(p0), chain(p1), chain(p1, wx); pa = d['pa'].sum(); k3 = d['pa'] & (d['evt'] == 3); real = 100 * np.array([(d['pa'] & (d['evt'] == 1)).sum(), (k3 & d['cs']).sum(), (k3 & ~d['cs']).sum()]) / pa
print('   walks, strikeouts looking, swinging: played', real.round(2), '| new levers', (real + b - a).round(2), '| and reach', (real + e - a).round(2), 'together %.2f' % (real + e - a)[1:].sum())
N_ = dict(L); gm = lambda y: float((y * np.bincount(t, minlength=8)).sum() / len(t)); s_ = gm(v[2]); N_['CPU.swing.line'] = np.round((v[0] + s_).reshape(4, 3), 4).tolist(); N_['CPU.swing.take'] = np.round(v[1].reshape(4, 3), 4).tolist(); N_['CPU.swing.type'] = {k: dict(lean=round(float(v[2][i] - s_), 4), two=round(float(v[4][i]), 4), take=round(float(np.exp(v[3][i])), 3)) for i, k in enumerate(T)}
if R != R0: N_['CPU.swing.eyeRound'] = R
for i, k in enumerate(T): N_[f'TYPE.{k}.reach'] = round(L.get(f'TYPE.{k}.reach', REACH[k]) * float(x[i]), 4)
print(json.dumps(N_)); len(pos) > 4 and json.dump(N_, open(pos[4], 'w'))
