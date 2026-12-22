# R2.4a, try 2's judge (fork4.md): every band as a number, once, from round 2's fitting seasons 104-124, as fork3.md defines them for six seasons.
# python3 bands.py MLB.json DIR HEAD BUILD SEED,... bands.json   Never run on judged seasons.
import json, math, os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chance as C
G, R, F = C.G, C.R, C.F
if __name__ == '__main__':
    M, d, hn, bn, seeds, out = json.load(open(sys.argv[1])), *sys.argv[2:5], sys.argv[5].split(','), sys.argv[6]
    assert all(104 <= int(s) <= 124 for s in seeds) and len(seeds) == 21
    J = {s: [json.load(open(f'{d}/{n}-{q}.json')) for q in seeds] for s, n in (('H', hn), ('B', bn))}
    U, k6 = {s: [u for j in J[s] for u in j['units']] for s in J}, math.sqrt(21 / 6)
    G.D = 1000
    job = [((s, 'sp', t), ('sp', (U[s], t, 1000))) for s in 'HB' for t in R.TYPES] + [((s, k, t), ('sh', (U[s], t, k, 1000))) for s in 'HB' for t in R.TYPES for k in ('ivb', 'hb')] + [(('3c', '', t), ('th', (J['H'], J['B'], t))) for t in R.TYPES]
    with Pool(4) as p:
        e = dict(zip([x[0] for x in job], p.map(C._se, [x[1] for x in job])))
    B, X = {}, {}
    for k, (_, _, _, lo, hi, _) in C.SLOPES.items():
        if 'printed' not in k: B[k] = [lo, hi]
    for t in R.TYPES:
        m = M[t]['spread']; w = [F * max(.15 * m['sd'], 2 * math.hypot(e[s, 'sp', t] * k6, m['se'])) for s in 'BH']
        B[f'2 spread {t}'] = [round(m['sd'] - w[0], 3), round(m['sd'] + w[0], 3)]; X[t] = dict(mlb=round(m['sd'], 3), head_half=round(w[1], 3))
        for i, k in enumerate(('ivb', 'hb')):
            y = R.shape(U['H'], t, k, 1)['sd']
            w = round(max(5 * F, 100 * 2 * F * math.hypot(e['B', k, t], e['H', k, t]) * k6 / y), 2); B[f'3 SD {t} {k}'] = [-w, w]
            for q in ('3a', '3b'): B[f'{q} {t} {k}'] = [-C.B3[t, i], C.B3[t, i]]
            B[f'3b rest {t} {k}'] = [-.05, .05]
            w = round(max(.30, 2 * e['3c', '', t][i] * k6), 3); B[f'3c {t} {k}'] = [-w, w]
        B[f'3 mix {t}'] = [-.5, .5]
    for t, (lo, hi) in G.HANG.items(): B[f'6 hanger {t}'] = [lo, hi]
    B['6 hanger CH'] = [None, 2.51]
    for k, lo, hi in G.ABS: w = (hi - lo) / 2 * (F - 1); B['6 ' + k] = [round(lo - w, 4), round(hi + w, 4)]
    for k, w in G.DRIFT.items(): B['6 ' + k] = [-round(F * w, 5), round(F * w, 5)]
    json.dump(dict(lines=B, gate2_head=X), open(out, 'w'), indent=1); print(len(B), 'lines')
