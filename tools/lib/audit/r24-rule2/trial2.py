# The two trials of rule2.json on made-up engines, 48 seasons each.   python3 trial2.py RULE.json VALDIR NOISE.txt [DRAWS]
#   Season-to-season noise, lines tied as they are: whole seasons of k4 (seeds 116 to 127) less their mean, 48 drawn with replacement. NOISE.txt: r24-04b13/out/noise.txt, hits by kind of ball of the same seasons.
#   A: MLB's numbers exactly.   B: MLB's numbers as one more season would have them (2024 to 2026 less their mean, mixed at random, so the lines move together as MLB's do).   Faults: A and B with the fault put in.
import sys, re, json, numpy as np; from judge2 import judge
R = json.load(open(sys.argv[1])); D = sys.argv[2]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 2000; r = np.random.default_rng(501); W = {a: json.load(open(f'{D}/{a}.json')) for a in ('M2024', 'M2025', 'M2026', 'k4', 'today')}
h = {}; q = [l for l in open(sys.argv[3])]; i = [k for k, l in enumerate(q) if l.strip().startswith('today-')]; names = {'hits grounders': 'n grounders', 'hits liners': 'n liners', 'hits flies': 'n flies', 'hits pop-ups': 'n popups', 'choppers under -20': 'n choppers'}
cols = q[i[0]].split(); rows = {}
for l in q[i[0] + 1:]:
    m = re.match(r'(\D+?(?:-20)?)\s+((?:[\d.]+\s*)+)$', l.strip())
    if not m: break
    rows.setdefault(m[1], m[2].split())
for a in ('today', 'k4'):
    for k, v in names.items(): W[a][v] = [float(x) for c, x in zip(cols, rows[k]) if c.startswith(a)]
print('hits by kind read for', cols)
keys = sorted({k for x in R['lines'] if x['kind'] != 'recorded' for k in x['keys']}); g = lambda a, k, s=0: float(W[a][k][s]) + (.08 if k == 'n runs' else 0)
M = np.array([[g(y, k) for k in keys] for y in ('M2024', 'M2025', 'M2026')]); mu = M.mean(0); ns = len(W['k4']['g HR']); Q = np.array([[W['k4'][k][s] if s < len(W['k4'][k]) else np.nan for k in keys] for s in range(ns)], float); Q = np.where(np.isfinite(Q), Q, np.nanmean(Q, 0)); Q = (Q - Q.mean(0)) * (ns / (ns - 1))**.5
mean = lambda a, k: float(np.mean([x for x in W[a][k] if x is not None])); at = {k: i for i, k in enumerate(keys)}
hgt = [k for k in keys if k.startswith('r 1 miss') and ('high' in k or 'low' in k)] + ['j FF bottom in', 'j misses']
def put(v, f):
    v = v.copy()
    if f == 'grounders of today':
        for k in ('n grounders', 'n choppers'): v[:, at[k]] += mean('today', k) - mu[at[k]]
    if f == "k4's flies": v[:, at['n flies']] += mean('k4', 'n flies') - mu[at['n flies']]
    if f == 'misses by height of today':
        for k in hgt: v[:, at[k]] += mean('today', k) - mu[at[k]]
    if f == 'strikeouts +1 point': v[:, at['g K%']] += 1
    if f == 'homers +8 %': v[:, at['g HR']] *= 1.08
    if f == 'walks +1 point': v[:, at['g BB%']] += 1
    if f == 'runs +5 %': v[:, at['n runs']] *= 1.05
    return v
noise = np.array([Q[r.integers(0, ns, 48)].mean(0) for _ in range(n)]); c = r.normal(size=(n, 3)); drift = (c @ (M - mu)) / 2**.5
def run(v):
    ok = gs = us = ws = 0; hit = {}
    for x in v:
        o = judge(R, dict(zip(keys, x))); a = [q for q in o if abs(q[0]) > 1]; G = [q[2] for q in a if q[1] == 'gate']; u = [abs(q[0]) for q in a if q[1] == 'guard']; k1, k2, k3 = not G, len(u) <= R['guards_out'], max(u, default=0) <= R['guard_size']; ok += k1 and k2 and k3; gs += k1; us += k2; ws += k3
        for q in G: hit[q] = hit.get(q, 0) + 1
    return ok / n, gs / n, us / n, ws / n, dict(sorted(((k, round(z / n, 2)) for k, z in hit.items()), key=lambda z: -z[1])[:5])
for nm, base in (("A, MLB's numbers", mu + noise), ('B, drifting as a season does', mu + noise + drift)):
    for f in ('', 'grounders of today', "k4's flies", 'misses by height of today', 'strikeouts +1 point', 'homers +8 %', 'walks +1 point', 'runs +5 %'): print('%-30s %-28s passes %.3f  (gates %.2f, guards out %.2f, widest %.2f)  %s' % ((nm, f or 'no fault') + run(put(base, f))), flush=True)
