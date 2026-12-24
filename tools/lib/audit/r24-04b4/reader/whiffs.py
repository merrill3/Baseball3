# Question 5: what MLB's whiffs by place would do to strikeouts and walks, by arithmetic (my chain, chain2.py's run).   python3 whiffs.py PIT_DIR PACK.npz ARM
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib import *
D, pk, arm = sys.argv[1:4]; sys.argv = ['x', D, '104', arm]; src = open(H + '/chain2.py').read(); exec(src[src.index('def run'):src.index('def real')])
M = mlb(pk, (2024, 2025)); fs = [f'{D}/{arm}-{s}.pit' for s in range(104, 110)]; d = pit(fs); f = np.concatenate([np.fromfile(x, DT)['f'] for x in fs]); d['wh'], d['ip'] = (f & 2) > 0, (f & 4) > 0
def cell(x):                                                          # distance past each edge, corner or not, type group, two strikes
    a, b = x['a'], x['bb_']; e = np.maximum(a, b); lo = np.minimum(a, b); return ((np.searchsorted([-.4, -.2, 0, .15, .3, .6, 1], e) * 4 + np.searchsorted([-.3, 0, .3], lo)) * 3 + x['g']) * 2 + (x['s'] == 2)
N = 8 * 4 * 6; cm, co = cell(M), cell(d); r = lambda x, c, k: np.bincount(c[x['sw']], x[k][x['sw']], N) / np.maximum(1, np.bincount(c[x['sw']], minlength=N)); S = {n: {k: r(x, c, k) for k in ('wh', 'ip')} for n, x, c in (('ours', d, co), ('mlb', M, cm))}; two = (np.arange(N) // 6) % 4 >= 2; cor = (np.arange(N) // 6) % 4 >= 1
c = d['c']; n = np.bincount(c, minlength=12); sw = d['sw']; t = dict(s=np.bincount(c, sw, 12) / n, h=np.bincount(c, d['hb'], 12) / n); t['q'] = np.bincount(c, d['cs'], 12) / n / (1 - t['s'] - t['h'])
def go(w, i): return run({**t, 'w': np.bincount(c[sw], w[co[sw]], 12) / np.bincount(c[sw], minlength=12), 'i': np.bincount(c[sw], i[co[sw]], 12) / np.bincount(c[sw], minlength=12)}), 100 * w[co[sw]].mean()
b0, w0 = go(S['ours']['wh'], S['ours']['ip'])
def mix(m, k): return np.where(m, S['mlb'][k], S['ours'][k])
for nm, m in (('off two edges', two), ('off two edges and just inside or beside a corner', cor), ('everywhere', np.ones(N, bool))): 
    w = mix(m, 'wh'); i = S['ours']['ip'] * (1 - w) / np.maximum(1e-9, 1 - S['ours']['wh']); b, w1 = go(w, i); print(f"MLB's whiffs {nm:50s} whiffs {w1 - w0:+.2f} points; walks {b[0] - b0[0]:+.2f}, strikeouts {b[1] - b0[1]:+.2f}")
