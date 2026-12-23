# Part 2: does owning a type, and its use, follow the pitcher's own shape? Fit 2024-25, read 2026. python3 -I part2.py WORK_DIR
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
d = load(sys.argv[1], ['y','pitcher','t','start','hand','release_speed','release_spin_rate','arm_angle','ivb'])
q = qualified(d); B = Boot(d.pitcher.unique())
for c in ('release_speed','release_spin_rate','arm_angle','ivb'): d[c] = d[c].astype(float)
g = d[d.t.isin([0, 1, 2])].groupby(['y','pitcher','t'])[['release_speed','release_spin_rate','ivb']].agg(['mean','count'])
def fb(col, t):
    x = g[col].xs(t, level='t'); x = x.reindex(q.index); return x['mean'].where(x['count'] >= 20), x['count']
arm = d.groupby(['y','pitcher']).arm_angle.mean().reindex(q.index)
ff_ivb = fb('ivb', 0)[0]
ys = q.index.get_level_values(0).values; ps = q.index.get_level_values(1).values; pid = np.searchsorted(B.ids, ps)
S8 = q[T].values; role = q.role.values.astype(float); hand = q.hand.values.astype(float)
NAMES = ['speed','arm','spin','ride']

def features(fit_years):
    """speed, arm angle, spin and four-seam ride for the arm angle; gaps and the ride line come from the fit seasons only."""
    fit = np.isin(ys, fit_years); out = {}
    for name, col in (('speed','release_speed'), ('spin','release_spin_rate')):
        a = [fb(col, t)[0].values for t in range(3)]
        v = a[0].copy()
        for t in (1, 2):
            gap = np.nanmean((a[0] - a[t])[fit])
            v = np.where(np.isnan(v), a[t] + gap, v)
        out[name] = v
    out['arm'] = arm.values
    r = ff_ivb.values; ok = fit & np.isfinite(r) & np.isfinite(out['arm'])
    slope, icpt = np.polyfit(out['arm'][ok], r[ok], 1)
    res = r - (icpt + slope * out['arm'])
    out['ride'] = np.where(np.isfinite(res), res, 0.0)
    F = np.column_stack([out[n] for n in NAMES])
    ok = np.isfinite(F).all(axis=1)
    mu = F[fit & ok].mean(axis=0); sd = F[fit & ok].std(axis=0)
    return (F - mu) / sd, ok, {'mean': mu.round(3).tolist(), 'sd': sd.round(3).tolist(), 'ride_line': {'slope_in_per_deg': round(float(slope), 5), 'intercept_in': round(float(icpt), 3)},
                              'no_four_seam_ride_set_0_pct': round(float(100 * (~np.isfinite(res))[fit & ok].mean()), 1), 'left_out_no_shape': int((fit & ~ok).sum())}

BASE = np.column_stack([np.ones(len(q)), role, hand, role * hand])

def solve(A, b):
    return np.linalg.solve(A + 1e-8 * np.eye(A.shape[-1]), b[..., None])[..., 0]

def logistic(X, y, W, steps=12):
    """X (n, k), W (draws, n): Newton steps, one fit a draw."""
    beta = np.zeros((len(W), X.shape[1]))
    for _ in range(steps):
        p = 1 / (1 + np.exp(-np.clip(beta @ X.T, -30, 30)))
        A = np.einsum('dn,ni,nj->dij', W * p * (1 - p), X, X, optimize=True)
        beta = beta + solve(A + 1e-4 * np.eye(X.shape[1]), (W * (y - p)) @ X - 1e-4 * beta)
    return beta

def linear(X, y, W):
    return solve(np.einsum('dn,ni,nj->dij', W, X, X, optimize=True) + 1e-6 * np.eye(X.shape[1]), (W * y) @ X)

def auc(score, y):
    r = pd.Series(score).rank().values; n1 = y.sum(); n0 = len(y) - n1
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else np.nan

W0 = B.W
res = {'oos': {}, 'coef': {}, 'features': {}}
SPLITS = {'fit 2024-25, read 2026': ([2024, 2025], [2026]), 'fit 2021-22, read 2023': ([2021, 2022], [2023])}
for split, (fy, ty) in SPLITS.items():
    Z, ok, info = features(fy); res['features'][split] = info
    for cut in (3, 5):
        for t, tn in enumerate(T):
            has = S8[:, t] >= cut / 100
            cols = [0, 1, 2] if tn == 'FF' else [0, 1, 2, 3]
            for kind in ('own', 'use'):
                m = ok if kind == 'own' else ok & has
                tr = m & np.isin(ys, fy); te = m & np.isin(ys, ty)
                y = has.astype(float) if kind == 'own' else np.log(np.where(has, S8[:, t], 1))
                loss = {}; extra = {}
                for name, X in (('base', BASE), ('shape', np.column_stack([BASE, Z[:, cols]]))):
                    Xf = np.nan_to_num(X)
                    beta = (logistic if kind == 'own' else linear)(Xf[tr], y[tr], W0[:, pid[tr]])
                    pred = beta @ Xf[te].T
                    if kind == 'own':
                        p = 1 / (1 + np.exp(-np.clip(pred, -30, 30))); p = np.clip(p, 1e-6, 1 - 1e-6)
                        ll = -(y[te] * np.log(p) + (1 - y[te]) * np.log(1 - p))
                        extra[f'auc_{name}'] = round(auc(pred[0], y[te]), 3)
                    else:
                        ll = (pred - y[te]) ** 2
                        extra[f'r2_{name}'] = round(float(1 - ll[0].mean() / np.var(y[te])), 3)
                    wt = W0[:, pid[te]]
                    loss[name] = (ll * wt).sum(axis=1) / wt.sum(axis=1)
                gain = loss['base'] - loss['shape']
                c = cell(gain, int(te.sum()), 1, 5)
                c.update(extra); c['n_fit'] = int(tr.sum())
                c['pct_of_base_loss'] = round(float(100 * gain[0] / loss['base'][0]), 2)
                c['better'] = bool(c['lo'] > 0)
                res['oos'][f'{split}|{tn}|{kind}|{cut}'] = c

# the coefficients a step would use, per 1 SD of each feature, and whether they hold still (one scale: 2021-26)
Z, ok, info = features(YEARS); res['features']['all six (coefficient scale)'] = info
for t, tn in enumerate(T):
    cols = [0, 1, 2] if tn == 'FF' else [0, 1, 2, 3]
    X = np.nan_to_num(np.column_stack([BASE, Z[:, cols]]))
    for kind in ('own', 'use'):
        has = S8[:, t] >= 0.03
        m = ok if kind == 'own' else ok & has
        y = has.astype(float) if kind == 'own' else np.log(np.where(has, S8[:, t], 1))
        betas = {}; ns = {}
        for k, years in SETS.items():
            mm = m & np.isin(ys, years)
            betas[k] = (logistic if kind == 'own' else linear)(X[mm], y[mm], W0[:, pid[mm]]); ns[k] = int(mm.sum())
        for j, name in enumerate(['level','reliever','left','left reliever'] + [NAMES[i] for i in cols]):
            e = {k: cell(betas[k][:, j], ns[k], 1, 4) for k in SETS}
            e['sort'] = steady({k: betas[k][:, j] for k in SETS})
            res['coef'][f'{tn}|{kind}|{name}'] = e

def txt():
    L = ['Part 2: shape and choice. Baseline = role and hand; shape adds fastball speed, arm angle, fastball spin, four-seam ride for the arm angle.',
         'Gain = fall in out-of-sample loss (log loss for owning; squared error of log use for use among owners), [95 % over pitchers]. better = the interval is above 0.']
    for split in SPLITS:
        L.append(f'\n{split}   ({res["features"][split]})')
        for cut in (3, 5):
            L.append(f' owns at {cut} %')
            for t in T:
                for kind in ('own', 'use'):
                    c = res['oos'][f'{split}|{t}|{kind}|{cut}']
                    q_ = f"AUC {c['auc_base']:.3f} -> {c['auc_shape']:.3f}" if kind == 'own' else f"R2 {c['r2_base']:.3f} -> {c['r2_shape']:.3f}"
                    L.append(f"   {t} {kind}: gain {fmt(c, 4)} = {c['pct_of_base_loss']:+.1f} % of the baseline's loss; {q_}; {'BETTER' if c['better'] else 'not better'}")
    L.append('\nCoefficients per 1 SD (own: log odds; use: log of use), 2024-26 and 2021-23, and the sort')
    L.append(f"  scale and ride line: {res['features']['all six (coefficient scale)']}")
    for t in T:
        for kind in ('own', 'use'):
            L.append(f'  {t} {kind}')
            for key, e in res['coef'].items():
                tt, kk, name = key.split('|')
                if (tt, kk) != (t, kind): continue
                L.append(f"     {name:13s} 2024-26 {fmt(e['2024-26'], 2)} | 2021-23 {fmt(e['2021-23'], 2)} -> {e['sort']['class']}")
    return '\n'.join(L) + '\n'
save('part2', res, txt())
