# Part 5: where pitches are aimed, by type x batter's side x count group. python3 -I part5.py WORK_DIR
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
d = load(sys.argv[1], ['y','pitcher','batter','t','side','balls','strikes','x','plate_x','plate_z','sz_top','sz_bot','zc'])
d = d.dropna(subset=['x','plate_z','sz_top','sz_bot']); d = d[d.zc >= 0].reset_index(drop=True)
GR = ['ahead','even','behind','two strikes','3-0']; ZS = ['heart','shadow','chase','waste']
b, s = d.balls.values, d.strikes.values
grp = np.select([s == 2, (b == 3) & (s == 0), s > b, s == b], [3, 4, 0, 1], 2)

def zone_of(x, z, top, bot):                       # tools/lib/audit/zones.js attack()
    r = 1.45 / 12; hw = 17 / 24 + r; zt = top + r; zb = bot - r; hh = (zt - zb) / 2
    u = np.maximum(np.abs(x) / hw, np.abs(z - (zt + zb) / 2) / hh)
    return np.select([u <= 0.67, u <= 1.33, u <= 2], [0, 1, 2], 3)

# each batter's own 2021-25 mean zone, for every season (batters seen only in 2026 keep their own)
base = d[d.y <= 2025].groupby('batter')[['sz_top','sz_bot']].mean()
j = base.reindex(d.batter.values)
top2 = np.where(j.sz_top.notna(), j.sz_top, d.sz_top); bot2 = np.where(j.sz_bot.notna(), j.sz_bot, d.sz_bot)
agree = float((zone_of(d.plate_x.values, d.plate_z.values, d.sz_top.values, d.sz_bot.values) == d.zc.values).mean())
Z = {'recorded': (d.sz_top.values, d.sz_bot.values, d.zc.values),
     'fixed zone': (top2, bot2, zone_of(d.plate_x.values, d.plate_z.values, top2, bot2))}

units = d[['y','pitcher']].drop_duplicates().reset_index(drop=True); U = len(units)
uid = pd.Series(np.arange(U), index=pd.MultiIndex.from_frame(units))
u = uid.reindex(pd.MultiIndex.from_frame(d[['y','pitcher']])).values
ys = units.y.values; ps = units.pitcher.values; B = Boot(ps)
cid = (d.t.values.astype(np.int64) * 2 + d.side.values) * 5 + grp                  # 80 cells
yr = d.y.values

def stats(zname):
    top, bot, zc = Z[zname]
    h = (d.plate_z.values - bot) / (top - bot); x = d.x.values
    vals = [np.ones(len(d)), x, x * x, h, h * h] + [(zc == k).astype(float) for k in range(4)]
    V = np.zeros((U, 80 * len(vals)))
    for i, v in enumerate(vals):
        V[:, i * 80:(i + 1) * 80] = np.bincount(u * 80 + cid, weights=v, minlength=U * 80).reshape(U, 80)
    zh = {k: float((top - bot)[np.isin(yr, y)].mean()) * 12 for k, y in SETS.items()}     # zone height in inches
    return V, zh

# additive: a level, a side term and a count-group term for one type; cells of 500+ pitches carry the fit
X = np.array([[1, s_, *[int(g == i) for i in range(1, 5)]] for s_ in (0, 1) for g in range(5)], float)   # 10 x 6
def added(cells, n):
    """cells, n: (draws, 10). Weighted least squares on the cell values, weights n."""
    w = np.where(n >= 500, n, 0.0)
    A = np.einsum('dc,ci,cj->dij', w, X, X); rhs = np.einsum('dc,ci,dc->di', w, X, np.nan_to_num(cells))
    beta = np.einsum('dij,dj->di', np.linalg.pinv(A, rcond=1e-12), rhs)
    return beta @ X.T

MEAS = ['x_mean','x_sd','h_mean','h_sd'] + ZS
UNIT = {'x_mean': 'in', 'x_sd': 'in', 'h_mean': 'in', 'h_sd': 'in'}
res = {'zone_formula_agrees_with_cache': round(agree, 5), 'cells': {}, 'fork': {}}
for zname in Z:
    V, zh = stats(zname)
    M = {}
    for k, years in SETS.items():
        S = B.sums(ps, ys, V, years).reshape(DRAWS + 1, 9, 80).reshape(DRAWS + 1, 9, 8, 10)
        n = S[:, 0]
        with np.errstate(all='ignore'):
            m = {'x_mean': S[:, 1] / n, 'x_sd': np.sqrt(np.maximum(S[:, 2] / n - (S[:, 1] / n) ** 2, 0)),
                 'h_mean': S[:, 3] / n, 'h_sd': np.sqrt(np.maximum(S[:, 4] / n - (S[:, 3] / n) ** 2, 0))}
            for i, z in enumerate(ZS): m[z] = 100 * S[:, 5 + i] / n
        M[k] = (n, m, zh[k])
    # the fork
    for k in ('2024-26', '2021-26', '2021-23', '2025', '2026'):
        n, m, h_in = M[k]
        out = {}
        for name in MEAS:
            scale = h_in if name.startswith('h_') else 1.0
            miss = np.stack([added(m[name][:, t], n[:, t]) - m[name][:, t] for t in range(8)], axis=1) * scale
            am = np.abs(np.where(n[0:1] >= 500, miss, np.nan))
            flat = am.reshape(DRAWS + 1, -1)
            big = np.nanmax(flat, axis=1); mean = np.nanmean(flat, axis=1); lim = 1.0 if name in UNIT else 2.0
            t_, c_ = np.unravel_index(np.nanargmax(am[0]), (8, 10))
            over = [(T[t], ('same','opp')[c // 5], GR[c % 5], round(float(miss[0, t, c]), 2), int(n[0, t, c])) for t, c in zip(*np.nonzero(np.nan_to_num(am[0]) > lim))]
            over.sort(key=lambda r: -abs(r[3]))
            out[name] = {'largest': cell(big, int((n[0] >= 500).sum()), 1, 2), 'mean': cell(mean, int((n[0] >= 500).sum()), 1, 3), 'limit': lim,
                         'worst': [T[t_], ('same','opp')[c_ // 5], GR[c_ % 5]], 'cells_over': len(over), 'cells': int((n[0] >= 500).sum()), 'over': over}
        res['fork'][f'{zname}|{k}'] = out
    # every cell, with its sorting
    for t, tn in enumerate(T):
        for c in range(10):
            key = f"{zname}|{tn}|{('same','opp')[c // 5]}|{GR[c % 5]}"
            e = {}
            for name in MEAS:
                vals = {k: M[k][1][name][:, t, c] * (M['2021-26'][2] if name.startswith('h_') else 1.0) for k in SETS}
                e[name] = {k: cell(M[k][1][name][:, t, c], int(M[k][0][0, t, c]), 1, 3) for k in SETS}
                e[name]['sort'] = steady(vals, UNIT.get(name))
            e['h_in_per_zone'] = round(M['2021-26'][2], 3)
            e['thin'] = {k: True for k in SETS if M[k][0][0, t, c] < 500}
            res['cells'][key] = e

def txt():
    L = [f'Part 5: aim. x = inches toward the pitcher\'s arm side; h = height in the batter\'s zone (0 bottom, 1 top). Zone formula agrees with the cache on {100*agree:.2f} % of pitches.',
         '\nThe fork: type + side + count group (added, fitted type by type) against the full table, cells with 500+ pitches. Limits: 1.0 in (mean and spread), 2 points (zone shares).']
    for key, o in res['fork'].items():
        L.append(f'  {key}')
        for name, v in o.items():
            L.append(f"     {name:7s} largest {fmt(v['largest'], 2)} ({' '.join(v['worst'])}); mean {fmt(v['mean'], 3)}; {v['cells_over']} of {v['cells']} over {v['limit']}")
            if key in ('recorded|2024-26', 'recorded|2021-26', 'fixed zone|2021-26') and v['over']:
                L.append('             ' + '; '.join(f'{r[0]} {r[1]} {r[2]} {r[3]:+}' for r in v['over'][:12]) + (f' (+{len(v["over"])-12} more)' if len(v['over']) > 12 else ''))
    for zname in Z:
        L.append(f'\nHow many of the 80 cells are steady / moving / step at 2023, {zname}:')
        for name in MEAS:
            cs = [res['cells'][f"{zname}|{t}|{s_}|{g}"][name]['sort']['class'] for t in T for s_ in ('same','opp') for g in GR]
            L.append(f"   {name}: " + ', '.join(f"{c} {cs.count(c)}" for c in ('steady','moving','step at 2023','too thin')))
    for k in ('2024-26','2021-26'):
        L.append(f'\nThe table, {k} (recorded zone): x mean/sd in, h mean/sd (zone units), heart/shadow/chase/waste %  [n]')
        for t in T:
            for s_ in ('same','opp'):
                L.append(f'  {t} {s_}')
                for g in GR:
                    e = res['cells'][f'recorded|{t}|{s_}|{g}']; v = {nm: e[nm][k]['est'] for nm in MEAS}; n = e['x_mean'][k]['n']
                    L.append(f"     {g:11s} x {v['x_mean']:6.2f}/{v['x_sd']:.2f}  h {v['h_mean']:.3f}/{v['h_sd']:.3f}  zones {v['heart']:.1f}/{v['shadow']:.1f}/{v['chase']:.1f}/{v['waste']:.1f}  [{n}]" + ('  THIN' if n < 500 else ''))
    return '\n'.join(L) + '\n'
save('part5', res, txt())
