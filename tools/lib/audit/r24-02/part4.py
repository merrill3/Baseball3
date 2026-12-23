# Part 4: pitch choice by side and count, then runners, time through the order and the pitch before. python3 -I part4.py WORK_DIR
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
d = load(sys.argv[1], ['y','pitcher','t','side','balls','strikes','start','hand','risp','tto','prev'])
q = qualified(d); B = Boot(d.pitcher.unique())
ys = q.index.get_level_values(0).values; ps = q.index.get_level_values(1).values
U = len(q); S8 = q[T].values; OWN = S8 >= 0.03
uid = pd.Series(np.arange(U), index=q.index)
d = d.join(uid.rename('u'), on=['y','pitcher']); d = d[d.u.notna()].copy(); d['u'] = d.u.astype(np.int64)
d['cell'] = (d.side * 12 + d.balls * 3 + d.strikes).astype(np.int64)     # 24 cells: side x count
CNT = [f'{b}-{s}' for b in range(4) for s in range(3)]
C = np.zeros((U, 24, 8)); np.add.at(C, (d.u.values, d.cell.values, d.t.values), 1)
N = C.sum(axis=2)
# per unit: observed, expected and denominator for every type and cell, owners only
Ou = C * OWN[:, None, :]; Eu = N[:, :, None] * (S8 * OWN)[:, None, :]; Du = N[:, :, None] * OWN[:, None, :]
V = np.concatenate([Ou.reshape(U, -1), Eu.reshape(U, -1), Du.reshape(U, -1)], axis=1)

def ipf(O, E):
    """O, E: (draws, 2 sides, 12 counts). m = E*a(side)*b(count) with the observed side and count totals."""
    a = np.ones(O.shape[:2]); b = np.ones((O.shape[0], 12))
    for _ in range(60):
        with np.errstate(all='ignore'):
            a = np.nan_to_num(O.sum(axis=2) / (E * b[:, None, :]).sum(axis=2))
            b = np.nan_to_num(O.sum(axis=1) / (E * a[:, :, None]).sum(axis=1))
    g = np.exp(np.nanmean(np.log(np.where(b > 0, b, np.nan)), axis=1))   # count effects centred; the level goes to the side
    b = b / g[:, None]; a = a * g[:, None]
    return a, b

R = {}
for k, years in SETS.items():
    S = B.sums(ps, ys, V, years).reshape(DRAWS + 1, 3, 24, 8)
    O, E, D = S[:, 0].transpose(0, 2, 1), S[:, 1].transpose(0, 2, 1), S[:, 2].transpose(0, 2, 1)   # (draws, type, cell)
    O, E, D = (x.reshape(DRAWS + 1, 8, 2, 12) for x in (O, E, D))
    a = np.zeros((DRAWS + 1, 8, 2)); b = np.zeros((DRAWS + 1, 8, 12))
    for t in range(8):
        a[:, t], b[:, t] = ipf(O[:, t], E[:, t])
    R[k] = dict(O=O, E=E, D=D, a=a, b=b)

with np.errstate(all='ignore'):
    for k, r in R.items():
        r['full'] = r['O'] / r['E']                                             # ratio, table
        r['add'] = r['a'][:, :, :, None] * r['b'][:, :, None, :]                # ratio, side + count added
        r['miss'] = 100 * (r['add'] * r['E'] - r['O']) / r['D']                 # points of use, as fitted

# the same miss with shares re-summed to 1 over each pitcher's arsenal (both the rule and the table)
def renorm(k, key, draws):
    m = np.isin(ys, SETS[k]); idx = np.nonzero(m)[0]; pid = np.searchsorted(B.ids, ps[idx])
    s, n, own = S8[idx], N[idx], OWN[idx]
    out = np.zeros((len(draws), 8, 24))
    den = R[k]['D'].reshape(DRAWS + 1, 8, 24)
    for j, i in enumerate(draws):
        rr = np.nan_to_num(R[k][key][i].reshape(8, 24))
        p = s[:, None, :] * rr.T[None, :, :]
        tot = p.sum(axis=2, keepdims=True); p = np.divide(p, tot, out=np.zeros_like(p), where=tot > 0)
        w = B.W[i][pid]
        out[j] = np.einsum('u,uc,uct,ut->tc', w, n, p, own, optimize=True) / den[i]
    return out

res = {'ratio': {}, 'side': {}, 'count': {}, 'use': {}, 'fork': {}, 'conditions': {}}
def dn(k, t, c): return int(R[k]['D'][0, t].reshape(24)[c])
base = {k: np.nan_to_num(R[k]['E'] / R[k]['D']) for k in SETS}     # expected share
for t, tn in enumerate(T):
    for s, sn in enumerate(('same','opp')):
        for c, cn in enumerate(CNT):
            with np.errstate(all='ignore'):
                lr = {k: np.log(R[k]['full'][:, t, s, c]) for k in SETS}
                use = {k: R[k]['O'][:, t, s, c] / R[k]['D'][:, t, s, c] for k in SETS}
            e = {}
            for k in SETS:
                e[k] = {'use': cell(use[k], dn(k, t, s * 12 + c), 100, 2), 'logratio': cell(lr[k], dn(k, t, s * 12 + c)),
                        'type_pitches': int(R[k]['O'][0, t, s, c])}
                if dn(k, t, s * 12 + c) < 500: e[k]['thin'] = True
            st = steady({k: lr[k] for k in SETS})
            gap = st.get('diff_old_less_new')
            if st['class'] != 'steady' and gap is not None and abs(gap) * base['2021-26'][0, t, s, c] * 100 < 0.5: st['class'] = 'steady'
            e['sort'] = st
            res['ratio'][f'{tn}|{sn}|{cn}'] = e
    # the added rule's numbers, and whether they hold still
    with np.errstate(all='ignore'):
        sidev = {k: np.log(R[k]['a'][:, t, 1] / R[k]['a'][:, t, 0]) for k in SETS}
        cv = {cn: {k: np.log(R[k]['b'][:, t, c]) for k in SETS} for c, cn in enumerate(CNT)}
    for name, obj, vals in [('side', res['side'], sidev)] + [('count', res['count'], cv[cn]) for cn in CNT]:
        pass
    e = {k: cell(sidev[k], int(R[k]['D'][0, t].sum())) for k in SETS}
    e['factor'] = {k: {sn: cell(R[k]['a'][:, t, i], int(R[k]['D'][0, t, i].sum())) for i, sn in enumerate(('same','opp'))} for k in SETS}
    st = steady(sidev)
    gap = st.get('diff_old_less_new')
    if st['class'] != 'steady' and gap is not None and abs(gap) * 100 * R['2021-26']['O'][0, t].sum() / R['2021-26']['D'][0, t].sum() < 0.5: st['class'] = 'steady'
    e['sort'] = st; res['side'][tn] = e
    for c, cn in enumerate(CNT):
        e = {k: cell(R[k]['b'][:, t, c], int(R[k]['D'][0, t, :, c].sum())) for k in SETS}
        st = steady(cv[cn]); gap = st.get('diff_old_less_new')
        if st['class'] != 'steady' and gap is not None and abs(gap) * 100 * R['2021-26']['O'][0, t].sum() / R['2021-26']['D'][0, t].sum() < 0.5: st['class'] = 'steady'
        e['sort'] = st; res['count'][f'{tn}|{cn}'] = e

# the fork
for k in ('2024-26', '2021-26', '2021-23', '2025', '2026'):
    ok = R[k]['D'][0].reshape(8, 24) >= 500
    m1 = R[k]['miss'].reshape(DRAWS + 1, 8, 24)
    m2 = 100 * (renorm(k, 'add', range(DRAWS + 1)) - renorm(k, 'full', range(DRAWS + 1)))
    out = {}
    for name, m in (('as fitted', m1), ('re-summed', m2)):
        am = np.abs(np.where(ok[None], m, np.nan))
        big = np.nanmax(am.reshape(DRAWS + 1, -1), axis=1); mean = np.nanmean(am.reshape(DRAWS + 1, -1), axis=1)
        wt, wc = np.unravel_index(np.nanargmax(am[0]), (8, 24))
        over = [(T[t], ('same','opp')[c // 12], CNT[c % 12], round(float(m[0, t, c]), 2), int(R[k]['D'][0, t].reshape(24)[c]))
                for t, c in zip(*np.nonzero(np.nan_to_num(am[0]) > 1.0))]
        over.sort(key=lambda r: -abs(r[3]))
        out[name] = {'largest': cell(big, int(ok.sum()), 1, 2), 'mean': cell(mean, int(ok.sum()), 1, 3), 'worst': [T[wt], ('same','opp')[wc // 12], CNT[wc % 12]],
                     'cells_over_1': len(over), 'cells': int(ok.sum()), 'over': over,
                     'by_type_largest': {T[t]: round(float(np.nanmax(am[0, t])), 2) for t in range(8)}}
    res['fork'][k] = out

# conditions, side and count held: observed less expected, expected = own season share x the season's side-by-count ratio, re-summed to 1
P = np.zeros((len(d), 8))
for y in YEARS:
    m = d.y.values == y; rr = np.nan_to_num(R[str(y)]['full'][0].reshape(8, 24))
    p = S8[d.u.values[m]] * rr.T[d.cell.values[m]]
    P[m] = p / p.sum(axis=1, keepdims=True)
obs = np.zeros((len(d), 8), np.int8); obs[np.arange(len(d)), d.t.values] = 1
resid = obs - P
own = OWN[d.u.values]
u = d.u.values
def contrast(cond, base, types, rows=None):
    """mean residual under cond less under base, points, owners of the type; returns the number() of it and the ratio obs/exp under cond."""
    r = resid[:, types].sum(axis=1); o = obs[:, types].sum(axis=1).astype(float); p = P[:, types].sum(axis=1)
    keep = own[:, types].any(axis=1)
    if rows is not None: keep = keep & rows
    cols = []
    for m in (cond & keep, base & keep):
        for val in (r, np.ones(len(d))):
            cols.append(np.bincount(u[m], weights=val[m], minlength=U))
    for val in (o, p):
        m = cond & keep; cols.append(np.bincount(u[m], weights=val[m], minlength=U))
    V = np.column_stack(cols)
    cache = {}
    def sums(years):
        k = tuple(years)
        if k not in cache: cache[k] = B.sums(ps, ys, V, years)
        return cache[k]
    def diff(years):
        S = sums(years); return ratio(S, 0, 1) - ratio(S, 2, 3)
    n = lambda years: int(V[np.isin(ys, years), 1].sum())
    out = number(diff, n, 'use', scale=100)
    out['ratio'] = {k: cell(ratio(sums(y), 4, 5), n(y)) for k, y in SETS.items()}
    for k in SETS:
        if out[k]['n'] < 500: out[k]['thin'] = True
    return out

risp = d.risp.values == 1; tto = d.tto.values; prev = d.prev.values; start = d.start.values == 1
FB = [0, 1, 2]
for tn, types in [(t, [i]) for i, t in enumerate(T)] + [('fastballs (FF SI FC)', FB)]:
    res['conditions'][f'risp|{tn}'] = contrast(risp, ~risp, types)
    res['conditions'][f'tto2|{tn}'] = contrast(tto == 2, tto == 1, types, start)
    res['conditions'][f'tto3|{tn}'] = contrast(tto == 3, tto == 1, types, start)
for i, tn in enumerate(T):
    res['conditions'][f'again|{tn}'] = contrast(prev == i, (prev >= 0) & (prev != i), [i])

def txt():
    L = ['Part 4: pitch choice. Owners of a type (3 %+) only. Ratio = use in the cell / own season use, pooled.',
         '\nThe fork: side + count (added) against the full side x count table, cells with 500+ pitches. Miss in points of use.']
    for k, v in res['fork'].items():
        for name, o in v.items():
            L.append(f"  {k:8s} {name:10s} largest {fmt(o['largest'], 2)} ({' '.join(o['worst'])}); mean {fmt(o['mean'], 3)}; {o['cells_over_1']} of {o['cells']} cells over 1.0")
            if k in ('2024-26','2021-26'):
                L.append('       largest by type: ' + ', '.join(f'{t} {x}' for t, x in o['by_type_largest'].items()))
                L.append('       over 1.0: ' + '; '.join(f'{r[0]} {r[1]} {r[2]} {r[3]:+}' for r in o['over']))
    L.append('\nSide: opposite over same, the added rule\'s factor (1 = no difference); log in brackets sorted')
    for t in T:
        e = res['side'][t]
        L.append(f"  {t}: " + ' | '.join(f"{k} same x{e['factor'][k]['same']['est']:.3f}, opp x{e['factor'][k]['opp']['est']:.3f}" for k in ('2021-26','2024-26'))
                 + f" | log(opp/same) 2021-23 {fmt(e['2021-23'], 2)}, 2024-26 {fmt(e['2024-26'], 2)} -> {e['sort']['class']}")
    L.append('\nCount factors of the added rule (x own use), 2021-26 / 2024-26, and the sort')
    for t in T:
        L.append(f"  {t}: " + ', '.join(f"{c} {res['count'][f'{t}|{c}']['2021-26']['est']:.2f}/{res['count'][f'{t}|{c}']['2024-26']['est']:.2f} {res['count'][f'{t}|{c}']['sort']['class'][:4]}" for c in CNT))
    L.append('\nThe full table: use (%) by side and count, 2024-26 (n = owners\' pitches in the cell in part4.json)')
    for t in T:
        for s in ('same','opp'):
            L.append(f"  {t} {s:4s}: " + ', '.join(f"{c} {res['ratio'][f'{t}|{s}|{c}']['2024-26']['use']['est']:.1f}" for c in CNT))
    L.append('\nHow many of the 192 type x side x count ratios are steady / moving / step at 2023: '
             + ', '.join(f"{n} {sum(v['sort']['class']==n for v in res['ratio'].values())}" for n in ('steady','moving','step at 2023','too thin')))
    L.append('\nWith side and count held: points of use, condition less its base; [95 % over pitchers]; ratio = observed / expected under the condition')
    names = {'risp': 'runner in scoring position less none', 'tto2': '2nd time through less 1st (start outings)', 'tto3': '3rd+ time less 1st (start outings)', 'again': 'same type again (pitch before was it) less after another'}
    for key, label in names.items():
        L.append(f'  {label}')
        for k2, v in res['conditions'].items():
            if k2.split('|')[0] != key: continue
            L.append(f"    {k2.split('|')[1]}: 2024-26 {fmt(v['2024-26'], 2)} (ratio {v['ratio']['2024-26']['est']:.3f}) | 2021-23 {fmt(v['2021-23'], 2)} | 2021-26 {v['2021-26']['est']:.2f} -> {v['sort']['class']}")
    return '\n'.join(L) + '\n'
save('part4', res, txt())
