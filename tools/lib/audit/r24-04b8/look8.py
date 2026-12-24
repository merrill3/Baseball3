# Strikeouts looking: what is left once swings by type are MLB's? Two-strike pitches by distance from the edge and by type: how many, how many taken, how many of those called; ours as played, ours with new levers (worked out), MLB 2024-25.   python3 look8.py MLB.npz PIT_DIR ARM SEEDS LEVERS.json
from lib8 import *; import json, importlib.util
s_ = importlib.util.spec_from_file_location('L5', H + '/../r24-04b5/reader/lib.py'); L5 = importlib.util.module_from_spec(s_); s_.loader.exec_module(L5)
M = L5.mlb(sys.argv[1], [2024, 2025]); d = rec(sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(',')], True); L = json.load(open(sys.argv[5])); l1, t1, W = np.ravel(L['CPU.swing.line']), np.ravel(L['CPU.swing.take']), L['CPU.swing.type']
a = np.clip(t1[d['c']], 1e-9, .99); tk = np.array([W[k]['take'] for k in T])[d['t']]; q = 1 / (1 + (1 - a) / a / tk); l0 = np.ravel([[-0.0904, 0.0113, 0.1343], [-0.0578, 0.0252, 0.1936], [-0.082, 0.0228, 0.215], [-0.2967, -0.0465, 0.1977]]); le = np.array([W[k]['lean'] + W[k]['two'] for k in T])[d['t']]
p = (1 - q) * Phi((l1[d['c']] + le + d['line'] - l0[d['c']] - edge(d['sx'], d['sz']) - d['o'] + .097) / d['nsd'])
m2, d2 = M['s'] == 2, d['s'] == 2; tm = ~M['sw'] & ~M['hb']; td = 1. * (~d['sw'] & ~d['hb']); B = [-9, -.4, -.2, -.1, 0, .1, .2, .4, 9]
uc = np.searchsorted(np.arange(-.4, .45, .05), d['e']) * 12 + d['c']; ok = td > 0; cs = ((np.bincount(uc[ok], d['cs'][ok], 240)) / np.maximum(1, np.bincount(uc[ok], minlength=240)))[uc]
def line(n, f):
    x, y = f(M) & m2, f(d) & d2; look = lambda: None; s = lambda v, k, n_: 1000 * v[k].sum() / n_
    print(f'{n:12s} share % {100 * y.sum() / d2.sum():5.1f} / {100 * x.sum() / m2.sum():5.1f}   taken % {100 * td[y].mean():5.1f} {100 * (1 - p[y]).mean():5.1f} / {100 * tm[x].mean():5.1f}   called % of takes {100 * d["cs"][y & (td > 0)].mean():5.1f} / {100 * M["cs"][x & tm].mean():5.1f}   looking a 1,000: {s(d["cs"], y, d2.sum()):5.1f} {s((1 - p) * cs, y, d2.sum()):5.1f} / {s(M["cs"] & tm, x, m2.sum()):5.1f}')
print('two-strike pitches: ours as played, (with the new levers) / MLB 2024-25')
for i in range(8): line('%+.1f to %+.1f' % (B[i], B[i + 1]), lambda x, i=i: (x['e'] > B[i]) & (x['e'] <= B[i + 1]))
for t in range(8): line(T[t], lambda x, t=t: x['t'] == t)
line('all', lambda x: x['e'] > -99)
for y in (2024, 2025): Y = L5.mlb(sys.argv[1], [y]); k = Y['s'] == 2; print(y, 'MLB looking a 1,000 two-strike pitches %.1f; called %% of takes in the zone %.1f' % (1000 * (Y['cs'] & k).sum() / k.sum(), 100 * Y['cs'][k & Y['zone'] & ~Y['sw']].mean()))
