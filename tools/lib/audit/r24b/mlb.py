# R2.4bm question 2 (and 5's MLB side): MLB's numbers for sweepers (ST) and sliders alone (SL), from cache v2. See fork.md.
# python3 -I mlb.py CACHE OUT.json > mlb.txt     Every interval: 95 %, 1,000 bootstrap draws of pitchers, seed 20261223.
import sys, glob, json, numpy as np, pandas as pd
CACHE, OUT = sys.argv[1], sys.argv[2]
REPS, SEED = 1000, 20261223
YEARS = ['2024', '2025', '2026']
TYPES = ['SL', 'ST', 'SL+ST+SV']
COLS = ['game_date', 'pitcher', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'release_extension', 'arm_angle',
        'release_spin_rate', 'ivb', 'hb', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'swing', 'whiff', 'bunt', 'description', 'type',
        'launch_speed', 'launch_angle', 'delta_run_exp']
d = pd.concat([pd.read_csv(f, sep='\t', usecols=COLS, low_memory=False) for f in sorted(glob.glob(CACHE + '/pitches-20*.tsv.gz'))], ignore_index=True)
d['y'] = d.game_date.str[:4]
d = d[d.pitch_type.notna()].copy()
for c in ['release_speed', 'release_extension', 'arm_angle', 'release_spin_rate', 'ivb', 'hb', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'launch_speed', 'launch_angle', 'delta_run_exp', 'swing', 'whiff', 'bunt', 'balls', 'strikes']:
    d[c] = pd.to_numeric(d[c], errors='coerce').astype(float)
d.loc[d.pitch_type == 'KC', 'pitch_type'] = 'CU'
IN = d.zone.isin(['heart', 'shadowIn']); HAS = d.zone.notna()
live = d.bunt != 1
d['one'] = 1.0
flip = np.where(d.p_throws == 'R', 1.0, -1.0)
mid = (d.sz_top + d.sz_bot) / 2
bip = (d.type == 'X') & live & d.launch_speed.notna() & d.launch_angle.notna()
# name: (numerator, denominator) per pitch; the rate is sum(num) / sum(den) x scale
def col(mask_den, mask_num): return (np.where(mask_den & mask_num, 1.0, 0.0), np.where(mask_den, 1.0, 0.0))
M = {
    'whiff_per_swing_%': col(live & (d.swing == 1), d.whiff == 1),
    'swing_%': col(live, d.swing == 1),
    'chase_%': col(live & HAS & ~IN, d.swing == 1),
    'zone_swing_%': col(live & IN, d.swing == 1),
    'zone_%': col(HAS, IN),
    'heart_%': col(HAS, d.zone == 'heart'), 'shadow_%': col(HAS, d.zone.isin(['shadowIn', 'shadowOut'])),
    'chase_zone_%': col(HAS, d.zone == 'chase'), 'waste_%': col(HAS, d.zone == 'waste'),
    'below_middle_%': col(d.plate_z.notna() & mid.notna(), d.plate_z < mid),
    'glove_side_%': col(d.plate_x.notna(), d.plate_x * flip > 0),
    'called_strike_of_takes_%': col(live & (d.swing != 1), d.description == 'called_strike'),
    'called_strike_shadow_takes_%': col(live & (d.swing != 1) & d.zone.isin(['shadowIn', 'shadowOut']), d.description == 'called_strike'),
    'hard_95_%': col(bip, d.launch_speed >= 95), 'ground_%': col(bip, d.launch_angle < 10),
    'exit_mph': (np.where(bip, d.launch_speed, 0.0), np.where(bip, 1.0, 0.0)),
    'launch_deg': (np.where(bip, d.launch_angle, 0.0), np.where(bip, 1.0, 0.0)),
    'run_value_per_100': (np.where(d.delta_run_exp.notna(), d.delta_run_exp, 0.0), np.where(d.delta_run_exp.notna(), 1.0, 0.0)),
}
SCALE = {k: (1 if k in ('exit_mph', 'launch_deg') else 100) for k in M}
M = {k: (pd.Series(a, index=d.index), pd.Series(b, index=d.index)) for k, (a, b) in M.items()}
rng = np.random.default_rng(SEED)

def is_type(t): return d.pitch_type.isin(['SL', 'ST', 'SV']) if t == 'SL+ST+SV' else d.pitch_type == t

def weights(n): return rng.multinomial(n, np.full(n, 1.0 / n), size=REPS).astype(float)

def ratio(num, den, who, scale):
    g = pd.DataFrame({'p': who, 'a': num, 'b': den}).groupby('p')[['a', 'b']].sum()
    g = g[g.b > 0]
    if len(g) == 0: return None
    a, b = g.a.to_numpy(), g.b.to_numpy()
    w = weights(len(g))
    bs = (w @ a) / np.maximum(w @ b, 1e-9)
    return {'v': float(a.sum() / b.sum() * scale), 'ci': [float(np.quantile(bs, .025) * scale), float(np.quantile(bs, .975) * scale)], 'n': int(b.sum()), 'pitchers': int(len(g))}

out = {'rates': {}, 'count': {}, 'side': {}, 'model': {}, 'dist': {}, 'gap': {}, 'within': {}, 'scatter': {}, 'platoon': {}}
for t in TYPES:
    m = is_type(t)
    for y in YEARS:
        mm = m & (d.y == y)
        for k, (a, b) in M.items():
            out['rates'].setdefault(t, {}).setdefault(y, {})[k] = ratio(a[mm], b[mm], d.pitcher[mm], SCALE[k])
        # usage: the type's share of all pitches, by count and by batter side (den is every pitch in the cell)
        yr = d.y == y
        sub = d[yr]; isT = mm[yr].astype(float)
        cells = [('all', yr[yr])] + [('%d-%d' % (b, s), (sub.balls == b) & (sub.strikes == s)) for b in range(4) for s in range(3)]
        for name, c in cells:
            out['count'].setdefault(t, {}).setdefault(y, {})[name] = ratio(isT[c], pd.Series(1.0, index=isT[c].index), sub.pitcher[c], 100)
        for side, c in (('same', sub.stand == sub.p_throws), ('opposite', sub.stand != sub.p_throws)):
            out['side'].setdefault(t, {}).setdefault(y, {})['usage_' + side] = ratio(isT[c], pd.Series(1.0, index=isT[c].index), sub.pitcher[c], 100)
        # platoon: whiff and run value by batter side, and the difference (same less opposite)
        for k in ('whiff_per_swing_%', 'run_value_per_100'):
            a, b = M[k]
            res = {}
            g = pd.DataFrame({'p': d.pitcher[mm], 'same': (d.stand == d.p_throws)[mm], 'a': a[mm], 'b': b[mm]}).groupby(['p', 'same'])[['a', 'b']].sum().unstack(fill_value=0)
            A, B = g['a'].reindex(columns=[True, False], fill_value=0).to_numpy(), g['b'].reindex(columns=[True, False], fill_value=0).to_numpy()
            W = weights(len(g))
            r = (W @ A) / np.maximum(W @ B, 1e-9); pt = A.sum(0) / B.sum(0)
            sc = SCALE[k]
            for i, side in enumerate(('same', 'opposite')):
                res[side] = {'v': float(pt[i] * sc), 'ci': [float(np.quantile(r[:, i], .025) * sc), float(np.quantile(r[:, i], .975) * sc)], 'n': int(B[:, i].sum())}
            diff = r[:, 0] - r[:, 1]
            res['same_less_opposite'] = {'v': float((pt[0] - pt[1]) * sc), 'ci': [float(np.quantile(diff, .025) * sc), float(np.quantile(diff, .975) * sc)]}
            out['platoon'].setdefault(t, {}).setdefault(y, {})[k] = res

# pitcher-season means per type, 100+ pitches
FLD = ['release_speed', 'release_extension', 'arm_angle', 'release_spin_rate', 'ivb', 'hb']
def units(mm):
    s = d[mm]
    g = s.groupby(['y', 'pitcher'])
    u = g[FLD].mean(); u['n'] = g.size()
    for f in FLD: u[f] = u[f].where(g[f].count() >= 50)
    return u[u.n >= 100].reset_index()
def x_of(u): return np.column_stack([np.ones(len(u)), u.release_speed, u.arm_angle, (u.arm_angle - 35) ** 2, u.release_extension]).astype(float)
FF = units(d.pitch_type == 'FF')[['y', 'pitcher', 'release_speed']].rename(columns={'release_speed': 'ff'})
for t in ['SL', 'ST', 'SL+ST+SV']:
    u = units(is_type(t))
    for y in YEARS:
        uy = u[u.y == y]
        # distributions across pitcher-seasons: percentiles, mean, SD
        di = {}
        for f in FLD:
            v = uy[f].dropna().to_numpy()
            W = weights(len(v))
            srt = np.sort(v); idx = np.argsort(v)
            boot_med = [np.median(v[rng.integers(0, len(v), len(v))]) for _ in range(REPS)]
            boot_sd = [np.std(v[rng.integers(0, len(v), len(v))], ddof=1) for _ in range(REPS)]
            di[f] = {'n': len(v), 'mean': float(v.mean()), 'sd': float(v.std(ddof=1)), 'sd_ci': [float(np.quantile(boot_sd, .025)), float(np.quantile(boot_sd, .975))],
                     'p': [float(q) for q in np.percentile(v, [5, 25, 50, 75, 95])], 'median_ci': [float(np.quantile(boot_med, .025)), float(np.quantile(boot_med, .975))]}
        out['dist'].setdefault(t, {})[y] = di
        # the movement model, P2's form
        q = uy.dropna(subset=['release_speed', 'arm_angle', 'release_extension'])
        for c, f in (('v', 'ivb'), ('h', 'hb'), ('s', 'release_spin_rate')):
            r = q.dropna(subset=[f])
            X, Y = x_of(r), r[f].to_numpy(dtype=float)
            b = np.linalg.lstsq(X, Y, rcond=None)[0]
            res = Y - X @ b
            bs, sds = [], []
            for _ in range(REPS):
                ix = rng.integers(0, len(r), len(r))
                bb = np.linalg.lstsq(X[ix], Y[ix], rcond=None)[0]; bs.append(bb); sds.append(np.std(Y[ix] - X[ix] @ bb, ddof=1))
            bs = np.array(bs)
            out['model'].setdefault(t, {}).setdefault(y, {})[c] = {'b': [float(x) for x in b], 'ci': [[float(np.quantile(bs[:, i], .025)), float(np.quantile(bs[:, i], .975))] for i in range(5)],
                'sd_res': float(res.std(ddof=1)), 'sd_ci': [float(np.quantile(sds, .025)), float(np.quantile(sds, .975))], 'r2': float(1 - res.var() / Y.var()), 'n': len(r)}
        # speed off the pitcher's own four-seamer
        j = uy.merge(FF, on=['y', 'pitcher'])
        gap = (j.ff - j.release_speed).to_numpy(); rat = (j.release_speed / j.ff).to_numpy()
        boot = [rng.integers(0, len(gap), len(gap)) for _ in range(REPS)]
        def ci(a, f): v = [f(a[ix]) for ix in boot]; return [float(np.quantile(v, .025)), float(np.quantile(v, .975))]
        out['gap'].setdefault(t, {})[y] = {'n': len(gap), 'mph': float(gap.mean()), 'mph_ci': ci(gap, np.mean), 'sd': float(gap.std(ddof=1)), 'sd_ci': ci(gap, lambda a: a.std(ddof=1)),
                                          'ratio_median': float(np.median(rat)), 'ratio_ci': ci(rat, np.median)}
        # pitch-to-pitch speed spread inside a pitcher-season (pooled)
        s = d[is_type(t) & (d.y == y) & d.release_speed.notna()]
        g = s.groupby('pitcher').release_speed
        ss = (g.var(ddof=1) * (g.count() - 1)).fillna(0).to_numpy(); df = (g.count() - 1).to_numpy().astype(float)
        W = weights(len(ss)); bs = np.sqrt((W @ ss) / (W @ df))
        out['within'].setdefault(t, {})[y] = {'speed_sd': float(np.sqrt(ss.sum() / df.sum())), 'ci': [float(np.quantile(bs, .025)), float(np.quantile(bs, .975))], 'pitchers': len(ss)}
        # break scatter inside a pitcher-season (50+ of the type), as breakscatter.js
        s = d[is_type(t) & (d.y == y) & d.ivb.notna() & d.hb.notna()]
        s = s[s.groupby('pitcher').ivb.transform('size') >= 50]
        a = s.ivb - s.groupby('pitcher').ivb.transform('mean'); b = s.hb - s.groupby('pitcher').hb.transform('mean')
        g = pd.DataFrame({'p': s.pitcher, 'vv': a * a, 'hh': b * b, 'vh': a * b, 'df': 1.0}).groupby('p').sum(); g.df -= 1
        arr = g[['vv', 'hh', 'vh', 'df']].to_numpy(); W = weights(len(arr)); B = W @ arr
        def stats(x): return (np.sqrt(x[..., 0] / x[..., 3]), np.sqrt(x[..., 1] / x[..., 3]), x[..., 2] / np.sqrt(x[..., 0] * x[..., 1]))
        pt, bt = stats(arr.sum(0)), stats(B)
        out['scatter'].setdefault(t, {})[y] = {k: {'v': float(pt[i]), 'ci': [float(np.quantile(bt[i], .025)), float(np.quantile(bt[i], .975))]} for i, k in enumerate(('sdV', 'sdH', 'r'))} | {'pitchers': len(arr), 'n': int(len(s))}

json.dump(out, open(OUT, 'w'), indent=1)

def f(r, k=2): return '-' if r is None else '%.*f [%.*f, %.*f]' % (k, r['v'], k, r['ci'][0], k, r['ci'][1])
print('# MLB, cache v2: SL alone, ST, and pooled SL+ST+SV (which the engine\'s pooled tables used). 95 % over pitchers. n: pitches in the rate\'s denominator, 2025')
print('\n## Rates on the pitch (2024 | 2025 | 2026), then 2025 n and pitchers')
for k in M:
    print('\n' + k)
    for t in TYPES:
        r = out['rates'][t]
        print('  %-9s %-24s | %-24s | %-24s n %d, %d pitchers' % (t, f(r['2024'][k]), f(r['2025'][k]), f(r['2026'][k]), r['2025'][k]['n'], r['2025'][k]['pitchers']))
print('\n## Usage: the type\'s share of all pitches, %')
for cell in ['all'] + ['%d-%d' % (b, s) for b in range(4) for s in range(3)]:
    print(' %-4s ' % cell + ' || '.join('%s %s | %s | %s' % (t, f(out['count'][t]['2024'][cell], 1), f(out['count'][t]['2025'][cell], 1), f(out['count'][t]['2026'][cell], 1)) for t in ('SL', 'ST')))
print('\n## Usage by batter side, %')
for t in TYPES:
    for side in ('usage_same', 'usage_opposite'):
        print(' %-9s %-15s ' % (t, side) + ' | '.join(f(out['side'][t][y][side], 1) for y in YEARS))
print('\n## Speed off the own four-seamer (pitcher-seasons with 100+ of both), mph, mean and SD; median speed ratio')
for t in TYPES:
    for y in YEARS:
        g = out['gap'][t][y]
        print(' %-9s %s n %d  gap %.2f [%.2f, %.2f]  SD %.2f [%.2f, %.2f]  ratio %.4f [%.4f, %.4f]' % (t, y, g['n'], g['mph'], *g['mph_ci'], g['sd'], *g['sd_ci'], g['ratio_median'], *g['ratio_ci']))
print('\n## Pitch-to-pitch speed SD inside a pitcher-season, mph')
for t in TYPES: print(' %-9s ' % t + ' | '.join('%.3f [%.3f, %.3f]' % (out['within'][t][y]['speed_sd'], *out['within'][t][y]['ci']) for y in YEARS))
print('\n## Break scatter inside a pitcher-season (50+), inches: sdV, sdH, r')
for t in TYPES:
    for y in YEARS:
        s = out['scatter'][t][y]
        print(' %-9s %s sdV %s  sdH %s  r %s  (%d pitchers, %d pitches)' % (t, y, f(s['sdV'], 3), f(s['sdH'], 3), f(s['r'], 3), s['pitchers'], s['n']))
print('\n## Pitcher-season means (100+): p5 / p25 / p50 / p75 / p95; median interval; SD interval')
for t in TYPES:
    for y in YEARS:
        for fld in FLD:
            x = out['dist'][t][y][fld]
            print(' %-9s %s %-18s n %d  %s  median [%.3f, %.3f]  SD %.2f [%.2f, %.2f]' % (t, y, fld, x['n'], ' / '.join('%.2f' % q for q in x['p']), *x['median_ci'], x['sd'], *x['sd_ci']))
print('\n## Movement model (P2\'s form): intercept, speed, arm, (arm-35)^2, extension; residual SD')
for t in TYPES:
    for y in YEARS:
        for c in 'vhs':
            m = out['model'][t][y][c]
            print(' %-9s %s %s n %d r2 %.3f sd %.3f [%.3f, %.3f]  ' % (t, y, c, m['n'], m['r2'], m['sd_res'], *m['sd_ci']) + '  '.join('%.3f [%.3f, %.3f]' % (m['b'][i], *m['ci'][i]) for i in range(5)))
print('\n## Platoon: same-side and opposite-side, and same less opposite')
for t in TYPES:
    for y in YEARS:
        for k in ('whiff_per_swing_%', 'run_value_per_100'):
            p = out['platoon'][t][y][k]
            print(' %-9s %s %-20s same %s (n %d)  opposite %s (n %d)  diff %s' % (t, y, k, f(p['same']), p['same']['n'], f(p['opposite']), p['opposite']['n'], f(p['same_less_opposite'])))
