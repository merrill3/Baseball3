# Part 3: the trial beside the head and MLB: platoon edges (wOBA), league line, whiffs by type, use by side. Times from timing lines.
# python3 -I effects.py HEAD_SEASONS MIX_SEASONS RISP_SEASONS MLB_CACHE     (writes out/effects.txt and .json)
import sys, os, json, glob, numpy as np, pandas as pd
srcs = dict(zip(('head', 'mix', 'mix+risp'), sys.argv[1:4])); mlb = sys.argv[4]
here = os.path.dirname(os.path.abspath(__file__))
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; SEEDS = range(104, 110)
MAP = {'KC': 'CU', 'SV': 'CU', 'FO': 'FS'}
W = {'walk': .69, 'hit_by_pitch': .72, 'single': .88, 'double': 1.25, 'triple': 1.58, 'home_run': 2.03}
AB_OUT = ['field_out','strikeout','force_out','grounded_into_double_play','double_play','field_error','fielders_choice','fielders_choice_out','strikeout_double_play','triple_play']
DEN = set(W) | set(AB_OUT) | {'sac_fly'}
COLS = ['batter','pitcher','stand','p_throws','events','pitch_type','description','game_date']
def read(files):
    d = pd.concat([pd.read_csv(f, sep='\t', usecols=COLS) for f in files if os.path.getsize(f) > 1000], ignore_index=True)
    d['t'] = d.pitch_type.replace(MAP)
    d['swing'] = d.description.str.contains('swinging_strike|foul|hit_into_play', regex=True)
    d['whiff'] = d.description.str.contains('swinging_strike', regex=True) | (d.description == 'foul_tip')
    return d
def edges(d, boot=0, seed=1):
    pa = d[d.events.isin(DEN)].copy(); pa['v'] = pa.events.map(W).fillna(0.0)
    pa['opp'] = pa.stand != pa.p_throws
    key = ['y','batter'] if 'y' in pa else ['batter']
    switch = d.groupby(key).stand.nunique(); pa = pa.join(switch.rename('ns'), on=key)
    out = {}
    for who, unit, hand, sub in (('hitters', 'batter', 'stand', pa[pa.ns == 1]), ('pitchers', 'pitcher', 'p_throws', pa)):
        g = sub.groupby([unit, hand, 'opp']).v.agg(['sum','count']).unstack(['opp']).fillna(0)
        units = g.index.get_level_values(0); uniq = np.unique(units)
        W_ = np.ones((1, len(uniq)))
        if boot: W_ = np.vstack([W_, np.random.default_rng(seed).multinomial(len(uniq), np.full(len(uniq), 1 / len(uniq)), size=boot)])
        idx = np.searchsorted(uniq, units)
        res = {}
        for h in 'LR':
            m = (g.index.get_level_values(1) == h)
            cols = np.column_stack([g[('sum', False)], g[('count', False)], g[('sum', True)], g[('count', True)]])[m]
            M = np.zeros((len(uniq), 4)); np.add.at(M, idx[m], cols); S = W_ @ M
            same, opp = S[:, 0] / S[:, 1], S[:, 2] / S[:, 3]
            sign = (opp - same) if who == 'hitters' else (opp - same)   # both: opposite less same (positive = the platoon edge)
            res[h] = (sign, S[:, 1] + S[:, 3], same, opp)
        wsum = res['L'][1] + res['R'][1]
        res['all'] = ((res['L'][0] * res['L'][1] + res['R'][0] * res['R'][1]) / wsum, wsum, None, None)
        for h, (v, n, same, opp) in res.items():
            e = {'est': float(v[0]), 'n_pa': int(n[0])}
            if boot: e['lo'], e['hi'] = [float(x) for x in np.percentile(v[1:], [2.5, 97.5])]
            if same is not None: e['same'], e['opp'] = float(same[0]), float(opp[0])
            out[f'{who}|{h}'] = e
    return out
def per_type(d):
    g = d[d.t.isin(T)]
    r = {t: 100 * g[g.t == t].whiff.sum() / g[g.t == t].swing.sum() for t in T}
    r['all'] = 100 * g.whiff.sum() / g.swing.sum()
    for side, m in (('same', g.stand == g.p_throws), ('opp', g.stand != g.p_throws)):
        for t in T: r[f'use|{t}|{side}'] = 100 * (g[m].t == t).mean()
    return r
J = {}
M = read([f for y in (2024, 2025, 2026) for f in sorted(glob.glob(f'{mlb}/pitches-{y}-*.tsv.gz'))])
M['y'] = M.game_date.str[:4]
J['mlb'] = dict(edge=edges(M, boot=400), types=per_type(M))
for name, src in srcs.items():
    per = {}
    for s in SEEDS:
        d = read(sorted(glob.glob(f'{src}/s{s}/pitches-*.tsv.gz')))
        line = json.load(open(f'{src}/s{s}/line.json'))['line']
        per[s] = dict(edge=edges(d), types=per_type(d), line=line)
    J[name] = per
json.dump(J, open(f'{here}/out/effects.json', 'w'), separators=(',', ':'))
L = []
def stats(name, f):
    v = np.array([f(J[name][s]) for s in SEEDS]); return v
def show(label, f, mlbv=None, fmt='.3f', mlbci=None):
    h = stats('head', f); cells = [f'head {h.mean():{fmt}} (sd {h.std(ddof=1):{fmt}})']
    for name in ('mix','mix+risp'):
        v = stats(name, f); diff = v - h; se = diff.std(ddof=1) / np.sqrt(len(diff))
        cells.append(f'{name} {v.mean():{fmt}}, less head {diff.mean():+{fmt}} +- {2.57*se:{fmt}}')
    m = '' if mlbv is None else f'  | MLB {mlbv:{fmt}}' + (f' [{mlbci[0]:{fmt}}, {mlbci[1]:{fmt}}]' if mlbci else '')
    L.append(f'  {label:34s} ' + '; '.join(cells) + m)
L.append('Six seasons a side (seeds 104-109, salted). "less head" = mean of the per-seed paired differences +- its 95 % half-width (t, 5 df).')
L.append(f'n: MLB {len(M)} pitches (2024-26); engine about {len(read(sorted(glob.glob(srcs["head"] + "/s104/pitches-*.tsv.gz"))))} pitches a season, six seasons a side.')
L.append('PLATOON edge, wOBA: opposite hand less same hand (hitters: switch hitters left out; positive = the batter gains; pitchers: wOBA allowed)')
for who in ('hitters','pitchers'):
    for h in ('all','L','R'):
        e = J['mlb']['edge'][f'{who}|{h}']
        show(f'{who} {h} (n MLB PA {e["n_pa"]}, engine PA/season {int(np.mean([J["head"][s]["edge"][f"{who}|{h}"]["n_pa"] for s in SEEDS]))})',
             lambda x, who=who, h=h: x['edge'][f'{who}|{h}']['est'], e['est'], mlbci=(e['lo'], e['hi']))
    for h in 'LR':
        e = J['mlb']['edge'][f'{who}|{h}']
        show(f'  {who} {h} wOBA same', lambda x, who=who, h=h: x['edge'][f'{who}|{h}']['same'], e['same'])
        show(f'  {who} {h} wOBA opposite', lambda x, who=who, h=h: x['edge'][f'{who}|{h}']['opp'], e['opp'])
L.append('LEAGUE line (runs = a team-game; HR = a team-game)')
for k, lab in (('league.runs','runs'), ('league.k_pct','K %'), ('league.bb_pct','BB %'), ('league.hr','HR'), ('league.avg','AVG'), ('league.obp','OBP'), ('league.slg','SLG'), ('babip','BABIP'), ('league.pitches','pitches a team-game'), ('league.hbp_pct','HBP %'), ('league.pitches_per_pa','pitches a PA')):
    if k in J['head'][104]['line']: show(lab, lambda x, k=k: x['line'][k], fmt='.3f')
L.append('WHIFF per swing, %')
for t in T + ['all']: show(t, lambda x, t=t: x['types'][t], J['mlb']['types'][t], fmt='.2f')
L.append('USE by side, % (same | opposite hand); MLB 2024-26')
for t in T:
    for s in ('same','opp'):
        show(f'{t} {s}', lambda x, t=t, s=s: x['types'][f'use|{t}|{s}'], J['mlb']['types'][f'use|{t}|{s}'], fmt='.1f')
open(f'{here}/out/effects.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
