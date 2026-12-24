# Reads count.js's seasons beside MLB's.   python3 read.py DIR [SEEDS]
import json, sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; a, z = map(int, (sys.argv[2] if len(sys.argv) > 2 else '122-127').split('-')); SE = range(a, z + 1)
M = json.load(open(H + '/out/zones.json')); T = json.load(open(H + '/../out/mlb.json')); C = [f'{b}-{s}' for b in range(4) for s in range(3)]
tgt = np.array([t['value'] for t in T['target']]); W = np.array(T['weight']); R = {k: [json.load(open(f'{D}/{k}-{s}.json')) for s in SE] for k in ('head', 'build')}
f = lambda v: ' '.join(f'{x:7.2f}' for x in v); n6 = len(SE); tq = {5: 2.571, 1: 12.7, 2: 4.3, 3: 3.18, 4: 2.78, 11: 2.2}.get(n6 - 1, 2)
def cells(rs, suf=''): return np.array([sum((np.array(r['cells'].get(c + suf, [0] * 9), float) for r in rs), np.zeros(9)) for c in C])
def pair(g): h, b = [np.array([g(r) for r in R[k]]) for k in ('head', 'build')]; d = b - h; return f'{h.mean():.3f}  {b.mean():.3f}  {d.mean():+.3f} +- {tq * d.std(ddof=1) / n6 ** .5:.3f}'
print('odd, unlike:', [(r['odd'], r['unlike']) for k in R for r in R[k]]); print('counts            ', '     '.join(C)); print('MLB zone          ', f(tgt))
for k in R:
    x = cells(R[k]); zn = 100 * x[:, 1] / x[:, 0]; print(k, 'zone       ', f(zn), ' mean miss', round(float((W * abs(zn - tgt)).sum()), 3))
mr = M['rates_2024_25']; print("MLB strikes (not a ball)", f(mr['strike']))
for k in R:
    x = cells(R[k]); s = 100 * (1 - (x[:, 2] + x[:, 7]) / x[:, 0]); print(k, 'strikes          ', f(s), ' mean miss', round(float((W * abs(s - np.array(mr['strike']))).sum()), 3), 'signed', round(float((W * (s - np.array(mr['strike']))).sum()), 3))
for nm, key in (('swing', 'swing'), ('swing in', 'zswing'), ('chase', 'chase'), ('called', 'cstake')):
    print('MLB', nm.ljust(10), f(mr[key]))
    for k in R:
        x = cells(R[k]); sw = x[:, 4:7].sum(1); v = {'swing': sw / x[:, 0], 'zswing': x[:, 8] / x[:, 1], 'chase': (sw - x[:, 8]) / (x[:, 0] - x[:, 1]), 'cstake': x[:, 3] / (x[:, 2] + x[:, 3])}[key]; print(k.ljust(5), nm.ljust(8), f(100 * v))
# walks: a chain over the counts, each count's own chances; then one count at a time given the build's chances
def chain(x):   # x: 12 x (ball, strike, foul, in play, hit)
    p = np.zeros((4, 3)); p[0, 0] = 1; bb = k = 0.
    for b in range(4):
        for s in range(3):
            q = x[b * 3 + s]; m = p[b, s] / (1 - (q[2] if s == 2 else 0)); st = q[1] + (0 if s == 2 else q[2])
            if b == 3: bb += m * q[0]
            else: p[b + 1, s] += m * q[0]
            if s == 2: k += m * st
            else: p[b, s + 1] += m * st
    return 100 * bb, 100 * k
def tr(rs): x = cells(rs); return np.stack([x[:, 2], x[:, 3] + x[:, 4], x[:, 5], x[:, 6], x[:, 7]], 1) / x[:, :1]
h, b = tr(R['head']), tr(R['build']); print('walks and strikeouts by the chain: today', np.round(chain(h), 2), 'build', np.round(chain(b), 2))
one = []
for c in range(12): y = h.copy(); y[c] = b[c]; v = np.array(chain(y)) - chain(h); one.append(v); print('  only', C[c], 'as the build: walks %+.3f, strikeouts %+.3f' % tuple(v))
print('  sum', np.round(np.sum(one, 0), 3)); 
per = [[(lambda H_, B_: [chain(np.where(np.arange(12)[:, None] == c, B_, H_))[0] - chain(H_)[0] for c in range(12)])(tr([p]), tr([q]))] for p, q in zip(R['head'], R['build'])]; per = np.array(per)[:, 0]; print('  +-, six seasons', f(tq * per.std(0, ddof=1) / n6 ** .5))
print('\nby group: zone % today, build, change; strikes % the same')
for g in ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS', 'same', 'opp', 'sharp', 'mid', 'wild', 'nibbler', 'balanced', 'attacker']:
    u, v = [cells(R[k], '|' + g).sum(0) for k in R]; zz = [100 * x[1] / x[0] for x in (u, v)]; st = [100 * (1 - (x[2] + x[7]) / x[0]) for x in (u, v)]; print(g.ljust(9), 'n %6d' % u[0], ' zone %.2f %.2f %+.2f' % (*zz, zz[1] - zz[0]), '  strikes %.2f %.2f %+.2f' % (*st, st[1] - st[0]))
print('zone % by count for sharp, mid, wild: change'); [print('  ', g.ljust(9), f(100 * (cells(R['build'], '|' + g)[:, 1] / cells(R['build'], '|' + g)[:, 0] - cells(R['head'], '|' + g)[:, 1] / cells(R['head'], '|' + g)[:, 0]))) for g in ('sharp', 'mid', 'wild', 'nibbler', 'attacker')]
print('\nseasons, paired: today, build, change'); S = lambda r, k: sum(p[k] for p in r['pit'])
for nm, g in {'runs': lambda r: r['runs'], 'BB %': lambda r: 100 * S(r, 'bb') / S(r, 'bf'), 'K %': lambda r: 100 * S(r, 'k') / S(r, 'bf'), 'first-pitch strikes': lambda r: 100 * S(r, 'fs') / S(r, 'f'), 'HR %': lambda r: 100 * S(r, 'hr') / S(r, 'bf')}.items(): print(nm.ljust(24), pair(g))
def slope(y, x='cmd', d=1):
    def g(r): q = [p for p in r['pit'] if p['bf'] >= 100]; w = np.sqrt([p['bf'] for p in q]); X = np.stack([np.ones(len(q)), [p['cmd'] for p in q], [p['aim'] for p in q]], 1); return float(np.linalg.lstsq(X * w[:, None], np.array([y(p) for p in q]) * w, rcond=None)[0][1 if x == 'cmd' else 2]) * d
    return g
for nm, y in {'wOBA pts': lambda p: 1000 * p['w'] / p['bf'], 'BB %': lambda p: 100 * p['bb'] / p['bf'], 'K %': lambda p: 100 * p['k'] / p['bf'], 'zone %': lambda p: 100 * p['z'] / p['n'], 'first strike %': lambda p: 100 * p['fs'] / p['f']}.items(): print('per +10 Command,', nm.ljust(15), pair(slope(y, d=10)), '| per +1 aim', pair(slope(y, 'aim')))
hz = {k: {} for k in R}
def pct(rs, key, q):
    t = {}; [t.__setitem__(int(a), t.get(int(a), 0) + n) for r in rs for a, n in r[key].items()]; a = sorted(t); c = np.cumsum([t[i] for i in a]) / sum(t.values()); return [.05 * (a[int(np.searchsorted(c, x / 100))] + .5) for x in q]
print('\nheight 5,10,25,50,75,90,95: MLB', np.round(M['height']['z'], 2), 'today', np.round(pct(R['head'], 'hz', M['height']['q']), 2), 'build', np.round(pct(R['build'], 'hz', M['height']['q']), 2)); print('side: MLB', np.round(M['height']['x'], 2), 'today', np.round(pct(R['head'], 'hx', M['height']['q']), 2), 'build', np.round(pct(R['build'], 'hx', M['height']['q']), 2))
