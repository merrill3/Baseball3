# R2.4b: the season-read lines of fork.md section 4. Every line is a function of means over seasons, so sets of seasons are exact.
# bands(H, B) writes every band as a number (from the 45 fitting seasons, never from judged ones); judge(...) reads only those.
import json, math
import numpy as np
TYPES = ('FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'); SIX = ('FF', 'SI', 'FC', 'CU', 'CH', 'FS')
MLB = dict(FF=32.0, SI=15.6, FC=7.5, CU=9.0, CH=10.4, FS=3.4)
RV = dict(SL=[-.27, .04], ST=[-.28, .15])
LINE = dict(runs='league.runs', hr='league.hr', k='league.k_pct', bb='league.bb_pct', whiff='whiff', babip='babip')
NOLEVER = ['1 ST speed', '1 ST ride', '1 ST side', 'g runs', 'g HR', 'g K%', 'g BB%', 'g whiff', 'g BABIP'] + [f'g whiff {t}' for t in SIX if t != 'CU'] + ['g rv SL', 'g rv ST']

def load(d, arm, seeds):
    js = [json.load(open(f'{d}/{arm}-{s}.json')) for s in seeds]
    assert [str(j['seed']) for j in js] == [str(s) for s in seeds] and all(j['align'] == 0 for j in js), 'a season is missing or misaligned'
    z = dict(usage=0., whiff=0., rv100=0.); rows = []
    for j in js:
        t = j['types']; g = lambda k: t.get(k, z)
        r = {k: j['line'][v] for k, v in LINE.items()}
        for y in TYPES: r['use ' + y], r['wh ' + y], r['rv ' + y] = g(y)['usage'], g(y)['whiff'], g(y)['rv100']
        m = j['move'].get('ST', dict(v=0., ivb=0., hb=0.)); r.update(v=m['v'], ivb=m['ivb'], hb=m['hb'])
        r['gap'] = g('ST|same')['whiff'] - g('ST|opp')['whiff']; r['gap SL'] = g('SL|same')['whiff'] - g('SL|opp')['whiff']; rows.append(r)
    return {k: np.array([r[k] for r in rows], float) for k in rows[0]}

def bands(H, B):
    se2 = lambda d: 2 * float(np.std(d, ddof=1)) / math.sqrt(6)
    b = dict(inside={'1 ST speed': ['v', 81.49, 83.55], '1 ST ride': ['ivb', .15, 1.60], '1 ST side': ['hb', -16.32, -11.30], '2 ST whiff': ['wh ST', 30.46, 32.86], '3 SL whiff': ['wh SL', 32.05, 34.12],
        '4 use ST': ['use ST', 6.8, 8.7], '4 use SL': ['use SL', 13.3, 15.6], '6 ST platoon': ['gap', 4.61, 8.35], 'g runs': ['runs', 4.285, 4.615], 'g HR': ['hr', 1.0399, 1.2401], 'g K%': ['k', 21.785, 23.215]},
        drift={'g BB%': ['bb', .3025], 'g whiff': ['whiff', .98483], 'g BABIP': ['babip', .00572]}, use={f'5 use {t}': ['use ' + t, MLB[t], .5] for t in SIX}, rv={})
    for t in SIX: b['drift'][f'g whiff {t}'] = ['wh ' + t, round(max(.5, se2(B['wh ' + t] - H['wh ' + t])), 3)]
    for t in RV: b['rv'][f'g rv {t}'] = ['rv ' + t, RV[t], RV['SL'], round(se2(B['rv ' + t] - H['rv SL']), 4)]
    return b

def judge(K, h, b):
    """h, b: means (numbers or arrays over sets). line -> (ok, build, head, low edge, high edge)"""
    o = {}; far = lambda x, i: np.maximum(0, np.maximum(i[0] - x, x - i[1]))
    for k, (c, lo, hi) in K['inside'].items(): o[k] = ((b[c] >= lo) & (b[c] <= hi), b[c], h[c], lo, hi)
    for k, (c, w) in K['drift'].items(): o[k] = (abs(b[c] - h[c]) <= w, b[c], h[c], h[c] - w, h[c] + w)
    for k, (c, m, p) in K['use'].items(): w = abs(h[c] - m) + p; o[k] = (abs(b[c] - m) <= w, b[c], h[c], m - w, m + w)
    for k, (c, i, isl, e) in K['rv'].items(): w = far(h['rv SL'], isl) + e; o[k] = (far(b[c], i) <= w, b[c], h['rv SL'], i[0] - w, i[1] + w)
    return o
