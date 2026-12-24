# Question 2 again on the surface that keeps each count's level, with its own check: does it predict swings it never saw?   python3 -I swing3.py PIT_DIR MLB.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
D, P = sys.argv[1:3]; e = {a: engine(D, a, range(104, 110)) for a in ('today', 'point')}; M6 = mlb(P, range(2021, 2026)); sub = lambda d, m: {k: v[m] for k, v in d.items()}; M = sub(M6, M6['y'] >= 2024); C = {a: cell2(e[a]) for a in e}; o = {a: ~e[a]['zone'] for a in e}
f = lambda s, a, m: 100 * s[C[a]][m].mean(); act = lambda a, m: 100 * e[a]['sw'][m].mean(); both = {k: np.concatenate([e['today'][k], e['point'][k]]) for k in ('c', 't', 'same', 'u', 'v', 'sw')}
S = {'our hitters, both engines\' pitches': surface3(both), 'our hitters, today\'s pitches only': surface3(e['today']), 'MLB 2024-25': surface3(M), 'MLB 2021-25': surface3(M6)}
print('chase %: at today\'s pitches -> at the point\'s; zone swing % the same. As played:', *(f"{act(a, o[a]):.2f}" for a in e), '|', *(f"{act(a, ~o[a]):.2f}" for a in e))
for n, s in S.items(): print(f"  {n:36s} {f(s, 'today', o['today']):.2f} -> {f(s, 'point', o['point']):.2f} ({f(s, 'point', o['point']) - f(s, 'today', o['today']):+.2f}) | {f(s, 'today', ~o['today']):.2f} -> {f(s, 'point', ~o['point']):.2f} ({f(s, 'point', ~o['point']) - f(s, 'today', ~o['today']):+.2f})")
rng = np.random.default_rng(5); y = M['y']; d = [sub(M, M['pid'] % 2 == i) for i in (0, 1)]; s = surface3(d[0]); c = cell2(d[1]); z = d[1]['zone']; print(f"  check: the surface from half of MLB's pitchers says {100*s[c][~z].mean():.2f} chase, {100*s[c][z].mean():.2f} zone for the other half; they had {100*d[1]['sw'][~z].mean():.2f}, {100*d[1]['sw'][z].mean():.2f}")
p = np.unique(M['pid']); inv = np.searchsorted(p, M['pid']); B = []
for i in range(12): w = rng.multinomial(len(p), np.ones(len(p)) / len(p)); q = dict(M, w=w[inv]); s = surface3(q, on='w'); B.append([f(s, 'today', o['today']), f(s, 'point', o['point'])])
B = np.array(B); print(f"  MLB 2024-25's change, 95 % over pitchers: +-{1.96*(B[:,1]-B[:,0]).std(ddof=1):.2f}; its level at the point +-{1.96*B[:,1].std(ddof=1):.2f}")
sm = S['MLB 2024-25']; se = S['our hitters, both engines\' pitches']
for lab, a, m0 in (('chase', 'point', o['point']), ('zone swing', 'point', ~o['point'])):
    print(f"{lab} at the point, ours less MLB's (points; x share of those pitches = its part of the whole), by type and strikes")
    for t in range(8):
        r = []
        for k in range(3): m = m0 & (e[a]['t'] == t) & (e[a]['s'] == k); r.append(f"{act(a, m) - f(sm, a, m):+6.1f} ({100*m.sum()/m0.sum():.1f} %)")
        m = m0 & (e[a]['t'] == t); print(f"   {T[t]}  0 strikes {r[0]}  1 {r[1]}  2 {r[2]}  all {act(a, m) - f(sm, a, m):+.1f}")
print('by count at the point, ours less MLB\'s: chase, zone swing | the change today -> point: ours, MLB\'s, chase')
for i in range(12):
    m, z, t = (x & (e[n]['c'] == i) for x, n in ((o['point'], 'point'), (~o['point'], 'point'), (o['today'], 'today'))); print(f"   {CNT[i]} {act('point', m) - f(sm, 'point', m):+.1f} {act('point', z) - f(sm, 'point', z):+.1f} | {act('point', m) - act('today', t):+.1f} {f(sm, 'point', m) - f(sm, 'today', t):+.1f}")
