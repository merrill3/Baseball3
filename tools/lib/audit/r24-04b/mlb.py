# MLB's zone % by count (fork.md 2).   python3 -I mlb.py CACHE OUT.json   CACHE: pitches-YYYY-MM.tsv.gz of 2021-26
# Zone: the cache's attack zone at most 1 (heart, shadowIn): the batter's recorded zone and a 17-inch plate padded by the ball's radius.
import sys, glob, json, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
cache, out = sys.argv[1:3]; Y = range(2021, 2027); C = [f'{b}-{s}' for b in range(4) for s in range(3)]; R = 1.45 / 12
NOPA = 'caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa'
def load(f):
    d = pd.read_csv(f, sep='\t', usecols=['batter', 'pitcher', 'balls', 'strikes', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'swing', 'description', 'events', 'pitch_type'], dtype={'zone': str, 'description': str, 'events': str, 'pitch_type': str}); d['y'] = int(f.split('pitches-')[1][:4]); return d
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(load, sorted(glob.glob(cache + '/pitches-20*.tsv.gz'))) if len(x)], ignore_index=True)
    d = d[(d.balls < 4) & (d.strikes < 3)]; allp = d.groupby('y').size(); d['c'] = (d.balls * 3 + d.strikes).astype(int); ev = d.events.fillna('')
    d['pa'] = (ev != '') & ~ev.str.contains(NOPA); d['bb'] = ev.isin(['walk', 'intent_walk']); d['k'] = ev.str.startswith('strikeout')
    d['fps'] = np.where(d.c == 0, ~d.description.fillna('').str.contains('ball|pitchout|hit_by'), False)
    res = {'counts': C, 'pitches': {int(y): int(n) for y, n in allp.items()}}
    # walk and strikeout rates, first-pitch strikes, and the walk spread between pitchers (100+ batters, chance taken out), arsenal.js's way
    res['line'] = {}
    for y, g in d.groupby('y'):
        u = g.groupby('pitcher').agg(pa=('pa', 'sum'), bb=('bb', 'sum')); u = u[u.pa >= 100]; q = u.bb / u.pa; n = g.pa.sum()
        res['line'][int(y)] = dict(bb=100 * g.bb.sum() / n, k=100 * g.k.sum() / n, fps=100 * g.fps.sum() / (g.c == 0).sum(), bb_sd=100 * float(np.sqrt(max(0, q.var(ddof=1) - (q * (1 - q) / u.pa).mean()))))
    d = d[d.zone.notna() & (d.zone != '')].copy(); d['z'] = d.zone.isin(['heart', 'shadowIn']).astype(int)
    own = d[d.y < 2026].groupby('batter')[['sz_top', 'sz_bot']].mean(); m = d.y == 2026; q = d[m].join(own, on='batter', rsuffix='_o')
    zt, zb = q.sz_top_o + R, q.sz_bot_o - R; ok = zt.notna(); z2 = ((q.plate_x.abs() <= 17 / 24 + R) & (q.plate_z <= zt) & (q.plate_z >= zb)).astype(int)
    res['zone2026_own'] = {'share_known': float(ok.mean()), 'zone': [100 * float(z2[ok & (q.c == c)].mean()) for c in range(12)], 'recorded_same_pitches': [100 * float(q.z[ok & (q.c == c)].mean()) for c in range(12)]}
    res['sz'] = {int(y): [float(g.sz_top.mean()), float(g.sz_bot.mean())] for y, g in d.groupby('y')}
    P, pi = np.unique(d.pitcher, return_inverse=True); n = np.zeros((len(P), 6, 12)); k = n.copy(); yi = d.y.values - 2021
    np.add.at(n, (pi, yi, d.c.values), 1); np.add.at(k, (pi, yi, d.c.values), d.z.values)
    rng = np.random.default_rng(7); W = rng.multinomial(len(P), np.ones(len(P)) / len(P), 1000).astype(float); BN, BK = (np.tensordot(W, a, 1) for a in (n, k)); SN, SK = n.sum(0), k.sum(0)
    def est(ys): i = [y - 2021 for y in ys]; e = 100 * SK[i].sum(0) / SN[i].sum(0); b = 100 * BK[:, i].sum(1) / BN[:, i].sum(1); return e, b
    res['season'] = {y: {'zone': est([y])[0].tolist(), 'se': est([y])[1].std(0).tolist(), 'n': SN[y - 2021].tolist(), 'all': 100 * float(SK[y - 2021].sum() / SN[y - 2021].sum())} for y in Y}
    e6, _ = est([2026]); e45, _ = est([2024, 2025]); w = SN[[3, 4]].sum(0) / SN[[3, 4]].sum(); dif = e6 - e45
    signed, plain = float((w * dif).sum()), float((w * abs(dif)).sum()); agree = abs(signed) <= .5 and plain <= .7
    res['test2026'] = {'less_2024_25': dif.tolist(), 'signed': signed, 'plain': plain, 'agrees': bool(agree)}
    late = [2024, 2025] + ([2026] if agree else []); early = [2021, 2022, 2023]; every = early + late
    a, A = est(early); b, B = est(late); diff, se = b - a, (B - A).std(0); x = np.array(every) - np.mean(every)
    S = np.array([est([y])[0] for y in every]); BS = np.stack([est([y])[1] for y in every], 1); sl = (x[:, None] * S).sum(0) / (x ** 2).sum(); sb = (x[None, :, None] * BS).sum(1) / (x ** 2).sum(); climb = sl * (len(every) - 1)
    steady = ((abs(diff) <= 2 * se) | (abs(diff) <= .5)) & ~((abs(climb) > 1) & (abs(sl) > 2 * sb.std(0))); T = []; res['late'], res['every'] = late, every
    for c in range(12):
        ys = every if steady[c] else late; e, q = est(ys); T.append(dict(count=C[c], value=float(e[c]), interval=np.percentile(q[:, c], [2.5, 97.5]).tolist(), se=float(q[:, c].std()), seasons=ys, steady=bool(steady[c]), early=float(a[c]), late=float(b[c]), diff=float(diff[c]), diff_se=float(se[c]), climb=float(climb[c]), slope_t=float(sl[c] / sb.std(0)[c])))
    i = [y - 2021 for y in late]; res['weight'] = (SN[i].sum(0) / SN[i].sum()).tolist(); res['target'] = T
    json.dump(res, open(out, 'w'), indent=1)
    note = [54.4, 45.5, 32.4, 55.7, 50.5, 38.2, 59.5, 56.8, 47.1, 63.2, 62.2, 58.9]
    f = lambda v: ' '.join(f'{x:6.2f}' for x in v)
    print('count          ', '    '.join(C)); [print(y, f(res['season'][y]['zone']), ' all', round(res['season'][y]['all'], 2), ' sz_top, sz_bot', np.round(res['sz'][y], 2)) for y in Y]
    print('se of a season ', f(res['season'][2025]['se'])); print('2026 less 24-25', f(dif), f' signed {signed:.2f}, without signs {plain:.2f}: agrees {agree}'); print("2026, own zone ", f(res['zone2026_own']['zone'])); print('24-25          ', f(e45)); print("tune.js's note ", f(note), ' largest gap', round(float(abs(e45 - note).max()), 2))
    for t in T: print(t['count'], f"{t['value']:.2f} [{t['interval'][0]:.2f}, {t['interval'][1]:.2f}]", 'steady' if t['steady'] else 'MOVING', f"seasons {t['seasons'][0]}-{t['seasons'][-1]}; early {t['early']:.2f}, late {t['late']:.2f}, less {t['diff']:+.2f} (se {t['diff_se']:.2f}), climb {t['climb']:+.2f} (t {t['slope_t']:.1f}); share of pitches {100 * res['weight'][C.index(t['count'])]:.2f} %")
    for y in Y: print(y, {k: round(v, 2) for k, v in res['line'][y].items()})
