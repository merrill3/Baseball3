# The levers, fitted without playing: the expected choice from stored pitches (who faced which side, count, runners, time through) and each
# pitcher's own pull. python3 fit.py DUMP_DIR ARM SEEDS OUT.json [START.json]   (DUMP_DIR: seasons.sh's DUMP; it must hold the head arm too)
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from target import *
D, arm, sd, out = sys.argv[1:5]; a, z = map(int, sd.split('-')); FB = [0, 1, 2]
AIM = dict(two=1.13, before=0.94, risp=-4.37, tto2=-6.2, tto3=-7.4)
def dump(arm, s):
    x = np.fromfile(f'{D}/{arm}-{s}.bin', np.uint8).reshape(-1, 6).astype(np.int64); return x[:, 0] + 256 * x[:, 1], x[:, 2], x[:, 3], x[:, 4] & 3, x[:, 4] >> 2
NN, PULL, BEST, REL, PICK = [], [], [], [], []; use_head = np.zeros((2, 8))
for s in range(a, z + 1):
    u, t, c, on, k = dump(arm, s); U = json.load(open(f'{D}/{arm}-{s}.units.json')); W = json.load(open(f'{D}/{arm}-{s}.best.json'))
    N = np.zeros((len(U), 24, 3, 4)); np.add.at(N, (u, c, on, k), 1); NN.append(N)
    PULL.append([[x['pull'].get(y, 0) for y in T] for x in U]); BEST.append([[y == x['best'] for y in T] for x in U]); REL.append([bool(x['relief']) for x in U])
    PICK.append([[-9 if v is None else v for v in W[x['id']]] for x in U])
    _, t, _, _, k = dump('head', s); use_head += np.array([np.bincount(t[k > 0], minlength=8), np.bincount(t[k == 0], minlength=8)])
N, PULL, BEST, REL, PICK = (np.concatenate([np.array(x) for x in v]).astype(float) for v in (NN, PULL, BEST, REL, PICK))
n = N.sum((1, 2, 3)); Q = n >= 300; use_head /= use_head.sum(1, keepdims=True); TWO = np.arange(24) % 3 == 2
L = dict(use=np.array([2.67, 1.56, 1.31, 1.25, 1.17, 1.12, 1.18, 1.38]), relief=np.array([.754, 1.01, 1.18, 1.15, 1.38, .938, .751, 1]), mix=MLB.copy(), put=1.8, runners=.816, times=np.array([1, .78, .74]))
if len(sys.argv) > 5:
    j = json.load(open(sys.argv[5])); g = lambda k: j['CPU.pitch.' + k]
    L = dict(use=np.array([g('use.' + t) for t in T]), relief=np.array([g('relief.' + t) for t in T]), mix=np.array([sum(g('mix.' + t), []) for t in T]), put=g('putAway')[1], runners=g('runners'), times=np.array(g('times')))
def factor(m, p, x):
    lo, hi = .1, 10.
    for _ in range(40):
        k = (lo * hi) ** .5
        if (m * k * p / (k * p + 1 - p)).sum() < x: lo = k
        else: hi = k
    return k
def model(L):
    w = PULL * L['use'] * np.where(REL[:, None] > 0, L['relief'], 1)                                     # unit, type
    w = w[:, None, :] * L['mix'].T[None] * np.where(BEST[:, None, :] * TWO[None, :, None] > 0, L['put'], 1)  # unit, cell, type
    fb = np.ones((3, 4)); fb[2] *= L['runners']; fb[:, 1:] *= L['times']; X = np.zeros(N.shape + (8,)); f = w[..., FB].sum(-1); o = w.sum(-1) - f
    q = fb[None, None] / (f[..., None, None] * fb + o[..., None, None]); X = N[..., None] * w[:, :, None, None, :] * np.concatenate([np.repeat(q[..., None], 3, -1), np.repeat((q / fb)[..., None], 5, -1)], -1)
    r = {}; C = X.sum((2, 3)); Nc = N.sum((2, 3)); own = C.sum(1) / n[:, None]; ok = (own >= .03) & Q[:, None]
    ws = np.repeat([(1 - OPP) / Nc[:, :12].sum(), OPP / Nc[:, 12:].sum()], 12) * Nc.sum()                 # each side counted as often as MLB's pitchers face it
    os_ = (C * ws[None, :, None]).sum(1) / (Nc * ws).sum(1)[:, None]; O = np.einsum('uct,ut->tc', C, ok) * ws; E = np.einsum('uc,ut->tc', Nc * ws, os_ * ok); r['R'] = O / E; r['off'] = move(O, E)
    O = np.einsum('uct,ut->tc', C, ok); E = np.einsum('uc,ut->tc', Nc, own * ok); r['raw'] = move(O, E); R1 = O / E; s = C.sum(0); r['side'] = [100 * s[i:i + 12].sum(0) / s[i:i + 12].sum() for i in (0, 12)]
    s = X.sum((0, 1, 2)); r['use'] = np.array([s[1:].sum(0) / s[1:].sum(), s[0] / s[0].sum()])
    F = X[..., FB].sum(-1); n1, n0 = N[:, :, 2].sum(-1), N[:, :, 0].sum(-1); big = (n >= 975)[:, None] & (n1 > 0) & (n0 > 0)   # 250 batters: about 975 pitches
    W = np.where(big, n1 * n0 / np.maximum(n1 + n0, 1), 0); r['risp'] = 100 * (W * (F[:, :, 2].sum(-1) / np.maximum(n1, 1) - F[:, :, 0].sum(-1) / np.maximum(n0, 1))).sum() / W.sum()
    p = own[:, None, :] * R1.T[None]; p /= p.sum(-1, keepdims=True); e = p[..., FB].sum(-1); v = [(F[Q][..., k].sum(2) - N[Q][..., k].sum(2) * e[Q]).sum() / N[Q][..., k].sum() for k in range(1, 4)]
    r['tto2'], r['tto3'] = 100 * (v[1] - v[0]), 100 * (v[2] - v[0])
    v = np.where(own >= .05, PICK, -9); u = np.nonzero(Q & ((v > -9).sum(1) >= 2))[0]; b = v[u].argmax(1); pb = p[u, :, b]; cb = C[u, :, b]; m = Nc[u]
    r['two'], r['before'] = (factor(m[:, i], pb[:, i], cb[:, i].sum()) for i in (TWO, ~TWO)); r['own'] = own; r['best'] = (own * BEST)[Q].sum(1).mean()
    return r
start = model(L); print(f"at the start: off the table {start['off']:.2f} %, two {start['two']:.3f} before {start['before']:.3f}, runners {start['risp']:.2f}, times {start['tto2']:.2f} {start['tto3']:.2f}; rated best thrown {100 * start['best']:.1f} %")
for it in range(150):
    r = model(L); d = .8
    L['mix'] = L['mix'] * (MLB / r['R']) ** d; L['use'] = L['use'] * (use_head[0] / r['use'][0]) ** d; L['relief'] = L['relief'] * (use_head[1] / r['use'][1] / (use_head[0] / r['use'][0])) ** d
    L['put'] *= (AIM['two'] / AIM['before'] / (r['two'] / r['before'])) ** 1.5; L['runners'] *= np.exp((AIM['risp'] - r['risp']) / 25); L['times'][1:] *= np.exp((np.array([AIM['tto2'], AIM['tto3']]) - [r['tto2'], r['tto3']]) / 25)
    wt = r['R'] * 0 + np.bincount(np.arange(24), weights=N.sum((0, 2, 3)))[None]
    L['mix'] /= np.exp((np.log(L['mix']) * use_head.mean(0)[:, None]).sum(0) / use_head.mean(0).sum())[None]; g = (L['mix'] * wt).sum(1) / wt.sum(1); L['mix'] /= g[:, None]; L['use'] *= g; L['use'] /= np.exp(np.mean(np.log(L['use']))) / 1.401; L['relief'] /= L['relief'][7]
r = model(L)
print(f"fitted: off the table {r['off']:.2f} %, two {r['two']:.3f} before {r['before']:.3f}, runners {r['risp']:.2f}, times {r['tto2']:.2f} {r['tto3']:.2f}; rated best thrown {100 * r['best']:.1f} %; use off the head's by at most {100 * np.abs(r['use'] - use_head).max():.2f}")
print('  use by side, same | opposite, less MLB:', ', '.join(f"{t} {r['side'][0][i] - USE['same'][i]:+.1f} | {r['side'][1][i] - USE['opp'][i]:+.1f}" for i, t in enumerate(T)), f"; counted at our own matchups {r['raw']:.2f} %")
print('  use by role less MLB:', np.round(100 * r['use'] - [USE['SP'], USE['RP']], 1).tolist())
for k in ('use', 'relief', 'put', 'runners', 'times'): print(' ', k, np.round(L[k], 3))
f = lambda x, d=3: round(float(x), d); o = {}
for i, t in enumerate(T): o['CPU.pitch.use.' + t] = f(L['use'][i]); o['CPU.pitch.relief.' + t] = f(L['relief'][i]); o['CPU.pitch.mix.' + t] = [[f(x) for x in L['mix'][i][:12]], [f(x) for x in L['mix'][i][12:]]]
o['CPU.pitch.putAway'] = [1, f(L['put'], 2)]; o['CPU.pitch.runners'] = f(L['runners']); o['CPU.pitch.times'] = [f(x) for x in L['times']]
json.dump(o, open(out, 'w'))
