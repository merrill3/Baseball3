# R2.4bm question 2: active spin and its link to the break, and Mastery's tightening k, for SL and ST with intervals
# (tools/breakscatter.js's definitions; the engine's SL numbers are its 2025 rows). python3 -I eff.py CACHE > eff.txt
import sys, glob, json, numpy as np, pandas as pd
C = sys.argv[1]; REPS = 1000; rng = np.random.default_rng(20261223)
cols = ['game_pk', 'game_date', 'pitcher', 'pitch_type', 'release_speed', 'release_extension', 'arm_angle', 'release_spin_rate', 'ivb', 'hb']
d = pd.concat([pd.read_csv(f, sep='\t', usecols=cols, low_memory=False) for f in sorted(glob.glob(C + '/pitches-20*.tsv.gz'))])
d = d[d.pitch_type.isin(['SL', 'ST'])]
for c in cols[4:]: d[c] = pd.to_numeric(d[c], errors='coerce').astype(float)
d = d[d.ivb.notna() & d.hb.notna()]; d['y'] = d.game_date.str[:4].astype(int)
q = lambda a: (float(np.quantile(a, .025)), float(np.quantile(a, .975)))
def ols(y, X): X = np.column_stack([np.ones(len(y)), X]); return np.linalg.lstsq(X, y, rcond=None)[0]
for y in (2024, 2025, 2026):
    L = pd.read_csv('%s/activespin_%d.csv' % (C, y), encoding='utf-8-sig')
    for t, col in (('SL', 'active_spin_slider'), ('ST', 'active_spin_sweeper')):
        v = L[col].dropna(); v = v[(v > 0) & (v <= 100)].to_numpy()
        meds = [np.median(v[rng.integers(0, len(v), len(v))]) for _ in range(REPS)]
        print('%s %d active spin %%: n %d  p5/25/50/75/95 %s  median CI [%.2f, %.2f]  mean %.2f sd %.2f' % (t, y, len(v), ' / '.join('%.2f' % x for x in np.percentile(v, [5, 25, 50, 75, 95])), *q(meds), v.mean(), v.std(ddof=1)))
        # the link: pitcher-season mean break less P2's model (fitted here, 2025's form, on that season), on active spin and rpm residual
        g = d[(d.pitch_type == t) & (d.y == y)].groupby('pitcher')
        u = g[cols[4:]].mean(); u['n'] = g.size(); u = u[u.n >= 100].dropna()
        X = np.column_stack([u.release_speed, u.arm_angle, (u.arm_angle - 35) ** 2, u.release_extension]).astype(float)
        res = {f: u[f].to_numpy() - np.column_stack([np.ones(len(u)), X]) @ ols(u[f].to_numpy(), X) for f in ('ivb', 'hb', 'release_spin_rate')}
        ids = dict(zip(L.entity_id.astype(int), L[col]))
        a = np.array([ids.get(int(i), np.nan) for i in u.index], dtype=float); k = np.isfinite(a) & (a > 0)
        Z = np.column_stack([a[k] - np.percentile(v, 50), res['release_spin_rate'][k]])
        for f, name in (('ivb', 'ivb'), ('hb', 'arm-side hb')):
            yv = res[f][k]; b = ols(yv, Z)[1]
            bs = []
            for _ in range(REPS):
                ix = rng.integers(0, len(yv), len(yv)); bs.append(ols(yv[ix], Z[ix])[1])
            print('   link %-11s %.4f [%.4f, %.4f] in per point of active spin, n %d' % (name, b, *q(bs), k.sum()))
# halves: split a pitcher-season's games odd / even, log of the 2-D scatter in each half, partial out break size, arm-angle SD, speed SD
for y in (2024, 2025, 2026):
    for t in ('SL', 'ST'):
        rows = []
        for p, g in d[(d.pitch_type == t) & (d.y == y)].groupby('pitcher'):
            if len(g) < 200: continue
            games = np.sort(g.game_pk.unique()); half = dict(zip(games, np.arange(len(games)) % 2))
            h = g.game_pk.map(half).to_numpy()
            sc = []
            for hh in (0, 1):
                s = g[h == hh]
                if len(s) < 50: break
                sc.append(np.log(np.hypot(s.ivb.std(ddof=1), s.hb.std(ddof=1))))
            if len(sc) < 2: continue
            rows.append((sc[0], sc[1], np.hypot(g.ivb.mean(), g.hb.mean()), g.arm_angle.std(ddof=1), g.release_speed.std(ddof=1)))
        R = np.array(rows, dtype=float); R = R[np.isfinite(R).all(1)]
        def stat(ix):
            s = R[ix]; a, b, Z = s[:, 0], s[:, 1], s[:, 2:]
            ra = a - np.column_stack([np.ones(len(a)), Z]) @ ols(a, Z); rb = b - np.column_stack([np.ones(len(b)), Z]) @ ols(b, Z)
            r = np.corrcoef(ra, rb)[0, 1]; sd = np.concatenate([a, b]).std(ddof=1)
            return sd * np.sqrt(max(r, 0)), r
        k, r = stat(np.arange(len(R)))
        bs = [stat(rng.integers(0, len(R), len(R)))[0] for _ in range(REPS)]
        print('%s %d Mastery\'s k (sdLog x sqrt(partial r)) %.4f [%.4f, %.4f]  partial r %.3f  (%d pitcher-seasons, 200+)' % (t, y, k, *q(bs), r, len(R)))
