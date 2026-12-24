# MLB's place, height and zone bands by type x side x count group (fork.md 1 to 3).   python3 -I mlb.py CACHE OUT_DIR WORK_DIR
# From the raw columns only (the cache's own "zone" is read once, to compare). OUT_DIR/mlb.json, WORK_DIR/land.npz (landing maps for aim.py).
import sys, glob, json, re, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
cache, out, work = sys.argv[1:4]
R = 1.45 / 12; HW = 17 / 24 + R; Y = list(range(2021, 2027))
T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; NAME = {t: i for i, t in enumerate(T)} | {'KC': 5, 'SV': 5, 'FO': 7}
G = ['ahead', 'even', 'behind', 'two strikes', '3-0']; CELL = [f'{t}|{s}|{g}' for t in T for s in ('same', 'opp') for g in G]
COL = ['game_pk', 'at_bat_number', 'pitch_number', 'batter', 'pitcher', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone']
def load(f):
    d = pd.read_csv(f, sep='\t', usecols=COL, dtype={'zone': str, 'pitch_type': str, 'stand': str, 'p_throws': str}); d['y'] = int(re.search(r'pitches-(\d{4})', f).group(1)); return d
def group(b, s): return np.where(s == 2, 3, np.where((b == 3) & (s == 0), 4, np.where(s > b, 0, np.where(s == b, 1, 2))))
def bands(px, pz, top, bot):
    m, half = (top + bot) / 2, (top - bot) / 2 + R; return np.maximum(np.abs(px) / HW, np.abs(pz - m) / half)
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(load, sorted(glob.glob(cache + '/pitches-20*.tsv.gz'))) if len(x)], ignore_index=True)
    res = {'rows': len(d), 'doubles': int(d.duplicated(['game_pk', 'at_bat_number', 'pitch_number']).sum())}
    d['t'] = d.pitch_type.map(NAME); d = d[d.t.notna() & (d.balls < 4) & (d.strikes < 3)].dropna(subset=['plate_x', 'plate_z', 'sz_top', 'sz_bot']).reset_index(drop=True)
    res['used'] = len(d); b, s = d.balls.values, d.strikes.values; g = group(b, s); side = (d.stand.values != d.p_throws.values).astype(int)
    cell = d.t.values.astype(int) * 10 + side * 5 + g; beh = (b > s).astype(int)
    x = 12 * d.plate_x.values * np.where(d.p_throws.values == 'L', 1, -1)
    own = d[d.y < 2026].groupby('batter')[['sz_top', 'sz_bot']].mean().reindex(d.batter.values); known = own.sz_top.notna().values
    ZN = {'recorded': (d.sz_top.values, d.sz_bot.values), 'own 2021-25': (np.where(known, own.sz_top.values, d.sz_top.values), np.where(known, own.sz_bot.values, d.sz_bot.values))}
    P, pi = np.unique(d.pitcher.values, return_inverse=True); yi = d.y.values - 2021
    rng = np.random.default_rng(4242); W = np.vstack([np.ones(len(P)), rng.multinomial(len(P), np.ones(len(P)) / len(P), 1000)]).astype(float)
    res['zone height, in'] = {str(y): 12 * float((d.sz_top - d.sz_bot)[d.y == y].mean()) for y in Y}
    MEAS = ['x', 'h', 'heart', 'shIn', 'shOut', 'chase', 'waste', 'zone', 'cw']; S = {}
    for zn, (top, bot) in ZN.items():
        u = bands(d.plate_x.values, d.plate_z.values, top, bot); h = (d.plate_z.values - bot) / (top - bot)
        if zn == 'recorded': res['agrees with the cache, %'] = 100 * float((np.select([u <= .67, u <= 1, u <= 1.33, u <= 2], ['heart', 'shadowIn', 'shadowOut', 'chase'], 'waste') == d.zone.values).mean())
        V = [np.ones(len(d)), x, h, u <= .67, (u > .67) & (u <= 1), (u > 1) & (u <= 1.33), (u > 1.33) & (u <= 2), u > 2, u <= 1, u > 1.33, x * x, h * h]
        def total(idx, k): return np.stack([np.bincount((pi * 6 + yi) * k + idx, weights=np.asarray(v, float), minlength=len(P) * 6 * k).reshape(len(P), 6, k) for v in V])
        S[zn] = {k: np.einsum('dp,mpyc->mydc', W, total(i, n)) for k, i, n in (('cells', cell, 80), ('behind', np.where(beh, d.t.values.astype(int), 8), 9))}
    HIN = 12 * float((d.sz_top - d.sz_bot)[d.y < 2026].mean()); res['height unit, in'] = HIN
    UN = {m: (1. if m == 'x' else HIN if m == 'h' else 100.) for m in MEAS}
    def rate(zn, k, m, ys):
        A = S[zn][k]; i = [y - 2021 for y in ys]
        with np.errstate(all='ignore'): return UN[m] * A[1 + MEAS.index(m)][i].sum(0) / A[0][i].sum(0)
    N = S['recorded']['cells'][0][:, 0]                                                  # pitches, season x cell
    # 2026 against 2024-25
    w = N[[3, 4, 5]].sum(0) / N[[3, 4, 5]].sum(); res['2026'] = {}
    for zn in ZN:
        for m in ['x', 'h', 'zone', 'cw', 'heart', 'chase', 'waste']:
            z = rate(zn, 'cells', m, [2026])[0] - rate(zn, 'cells', m, [2024, 2025])[0]; ok = np.isfinite(z); q = w[ok] / w[ok].sum(); sg, pl = float((q * z[ok]).sum()), float((q * abs(z[ok])).sum()); L = (.25, .5) if m in 'xh' else (.5, 1.)
            res['2026'][f'{zn}|{m}'] = {'signed': sg, 'plain': pl, 'agrees': bool(abs(sg) <= L[0] and pl <= L[1])}
    def number(k, m, c, leave26):
        late = [2024, 2025] + ([] if leave26 else [2026]); every = [2021, 2022, 2023] + late; a, bb = (rate('recorded', k, m, q)[:, c] for q in (every[:3], late))
        yr = np.array([rate('recorded', k, m, [y])[:, c] for y in every]); xx = np.array(every) - np.mean(every); sl = (xx[:, None] * yr).sum(0) / (xx ** 2).sum()
        df, se = bb[0] - a[0], np.nanstd((bb - a)[1:]); climb = sl[0] * (len(every) - 1); tt = abs(sl[0]) / np.nanstd(sl[1:]) if np.isfinite(sl[0]) else 0
        st = bool(k == 'cells' and N[[y - 2021 for y in late], c].sum() < 500 or (abs(df) <= 2 * se or abs(df) <= .5) and not (abs(climb) > 1 and tt > 2)); ys = every if st else late; e = rate('recorded', k, m, ys)[:, c]
        ok = np.isfinite(yr[:, 0]); r = yr[ok, 0] - np.polyval(np.polyfit(xx[ok], yr[ok, 0], 1), xx[ok]) if ok.sum() > 2 else np.zeros(1)
        return dict(value=float(e[0]), lo=float(np.nanpercentile(e[1:], 2.5)), hi=float(np.nanpercentile(e[1:], 97.5)), se=float(np.nanstd(e[1:])), steady=st, seasons=f'{ys[0]}-{ys[-1]}', early=float(a[0]), late=float(bb[0]), climb=float(climb), wobble=float(np.sqrt((r ** 2).sum() / max(1, ok.sum() - 2))), by_season=[None if not np.isfinite(v) else float(v) for v in yr[:, 0]])
    drop = {m: not res['2026'][f"recorded|{m if m in ('x', 'h') else 'zone'}"]['agrees'] for m in MEAS}; res['2026 left out'] = drop
    res['cells'] = {n: {'n': N[:, c].astype(int).tolist(), **{m: number('cells', m, c, drop[m]) for m in MEAS}} for c, n in enumerate(CELL)}
    # each cell's spread, for the report (2024-25)
    A = S['recorded']['cells'][:, [3, 4], 0].sum(1); sd = lambda i, j, un: un * np.sqrt(A[j] / A[0] - (A[i] / A[0]) ** 2)
    for c, n in enumerate(CELL): res['cells'][n]['sd_x'], res['cells'][n]['sd_h'] = float(sd(1, 10, 1)[c]), float(sd(2, 11, HIN)[c])
    res['behind'] = {t: number('behind', 'zone', i, drop['zone']) for i, t in enumerate(T)}; B = S['recorded']['behind'][:, :, 0]
    for y in Y: res['behind'][f'all {y}'] = 100 * float(B[8, y - 2021, :8].sum() / B[0, y - 2021, :8].sum())
    res['behind']['n'] = {t: B[0, [3, 4], i].sum() for i, t in enumerate(T)}
    res['weight'] = {'2024-26': N[3:].sum(0).astype(int).tolist(), '2024-25': N[3:5].sum(0).astype(int).tolist()}
    # beside 454
    p5 = json.load(open(re.sub(r'r24-04b2.*', '', out + '/') + 'r24-02/out/part5.json')) if 'r24-04b2' in out else None
    if p5:
        q = {}
        for m, nm, u in (('x', 'x_mean', 1), ('h', 'h_mean', HIN), ('chase', 'chase', 1), ('waste', 'waste', 1)):
            for zs, ys in (('2024-26', [2024, 2025, 2026]), ('2021-26', Y)):
                mine = rate('recorded', 'cells', m, ys)[0]; th = np.array([(p5['cells'][f'recorded|{n}'][nm][zs]['est'] or np.nan) * u for n in CELL]); q[f'{m}|{zs}'] = float(np.nanmax(abs(mine - th)))
        q['pitches'] = int(max(abs(N[3:, c].sum() - p5['cells'][f'recorded|{n}']['x_mean']['2024-26']['n']) for c, n in enumerate(CELL))); res['largest gap to 454'] = q
    json.dump(res, open(out + '/mlb.json', 'w'), indent=1)
    # landing maps on 2024-25, in the engine's box: x to the arm side in half widths, height as a share of the padded zone (-1 bottom, 1 top); 0.05 a step to 4
    late = d.y.isin([2024, 2025]).values; m = (d.sz_top + d.sz_bot).values / 2; hh = (d.sz_top - d.sz_bot).values / 2 + R; E = np.linspace(-4, 4, 81)
    H = np.stack([np.histogram2d(np.clip(x[q] / 12 / HW, -3.999, 3.999), np.clip(((d.plate_z.values - m) / hh)[q], -3.999, 3.999), bins=[E, E])[0] for c in range(80) for q in [late & (cell == c)]]); np.savez_compressed(work + '/land.npz', H=H, E=E)
    print(json.dumps({k: res[k] for k in res if k not in ('cells', 'weight')}, indent=0)[:6500])
