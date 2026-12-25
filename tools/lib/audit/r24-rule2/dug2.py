# The dugout's lines for rule 2.1 (state.md 501c): r24arch/dugout.py's own reading, with double plays, reached on errors and the home side's edge.
#   python3 dug2.py OUT.json CACHE            MLB, 2021 to 2026: each season whole, then without a tenth of its games (ten times)      python3 dug2.py OUT.json CACHE fault     MLB 2025 with one thing shuffled away (the reader's three faults)
#   python3 dug2.py OUT.json SEASONDIR ..     ours: one number a season folder (tools/audit.js engine-cache)
import sys, os, glob, json, numpy as np, pandas as pd; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../r24arch'); import dugout; from multiprocessing import Pool
load0 = dugout.load
N = {'  L hitters': 'platoon, left', '  R hitters': 'platoon, right', 'starter 2nd less 1st time, own quality out': 'starter, 2nd time', 'starter 3rd less 2nd time, own quality out': 'starter, 3rd time', 'four-seamers 98+ less under 92, misses': 'four-seamer speed', 'misses same less opposite, points': 'misses, same less opposite hand'}
def lines(d):
    dugout.load = lambda f: f; o = dugout.read(('', [d]))[1]; dugout.load = load0; r = {v: float(o[k]) for k, v in N.items()}; r['starter, 3rd less 1st'] = r['starter, 2nd time'] + r['starter, 3rd time']
    e = d.events.fillna('').astype(str); tg = 2 * d.game_pk.nunique(); p = d[~e.isin(dugout.NO) & (e != '')]; w = p.events.map(dugout.V).fillna(0.); home = p.inning_topbot.astype(str).str.lower().str.startswith('b')
    r['double plays'] = float(e.isin(['grounded_into_double_play', 'double_play']).sum() / tg); r['reached on errors'] = float((e == 'field_error').sum() / tg); r['home edge'] = 1000 * float(w[home].mean() - w[~home].mean()); return r
def year(a):
    C, y = a; d = pd.concat([load0(f) for f in sorted(glob.glob(f'{C}/pitches-{y}-*.tsv.gz'))], ignore_index=True); g = d.game_pk.unique(); b = dict(zip(g, np.random.default_rng(502).permutation(len(g)) % 10 + 1)); k = d.game_pk.map(b).values; return y, [lines(d if s == 0 else d[k != s]) for s in range(11)]
def fault(a):                                                          # outcomes (swing, miss, result) change places among pitches alike in type, count, height, side and role, and in all that isn't the thing taken away
    C, f = a; U = ['plate_x', 'plate_z', 'balls', 'strikes']; F = sorted(glob.glob(f'{C}/pitches-2025-*.tsv.gz')); d = pd.concat([pd.concat([load0(x), pd.read_csv(x, sep='\t', usecols=U)], axis=1) for x in F], ignore_index=True).sort_values(['game_pk', 'at_bat_number', 'pitch_number'], ignore_index=True)
    st = d.groupby(['game_pk', 'inning_topbot']).pitcher.transform('first') == d.pitcher; same = d.stand == d.p_throws; px, pz, sp = (pd.to_numeric(d[c], errors='coerce').fillna(0).to_numpy(float) for c in ('plate_x', 'plate_z', 'release_speed')); x = np.where((d.stand == 'R').to_numpy(bool), px, -px)
    pa = d.drop_duplicates(['game_pk', 'at_bat_number'])[['game_pk', 'at_bat_number', 'pitcher', 'batter']]; pa['t'] = pa.groupby(['game_pk', 'pitcher', 'batter']).cumcount().clip(0, 2); t = d.merge(pa[['game_pk', 'at_bat_number', 't']], on=['game_pk', 'at_bat_number'], how='left').t.values
    K = [d.pitch_type.astype(str), d.balls, d.strikes, np.floor(x / .5).clip(-4, 3), np.floor(pz / .5).clip(0, 9), st, (d.events.fillna('').astype(str) != '').to_numpy(bool)]
    if f != 'hand': K.append(same)
    if f != 'time': K.append(t)
    if f != 'speed': K.append(np.digitize(sp, [92, 95, 98]))
    g = pd.DataFrame({i: np.asarray(z) for i, z in enumerate(K)}).groupby(list(range(len(K))), sort=False, dropna=False).ngroup().values; r = np.random.default_rng(7); a0 = np.argsort(g, kind='stable'); a1 = np.lexsort((r.random(len(g)), g)); q = d.copy()
    for c in ('events', 'swing', 'whiff', 'bunt'): z = d[c].values.copy(); z[a0] = d[c].values[a1]; q[c] = z
    return f, lines(q)
def ours(p): return lines(pd.concat([load0(f) for f in sorted(glob.glob(p + '/pitches-*.tsv.gz'))], ignore_index=True))
if __name__ == '__main__':
    out, C = sys.argv[1:3]; mode = 'fault' if sys.argv[-1] == 'fault' else 'mlb' if glob.glob(C + '/pitches-2025-*') else 'ours'
    with Pool(4) as P:
        if mode == 'mlb': R = {f'M{y}': {k: [round(x[k], 4) for x in v] for k in v[0]} for y, v in P.imap_unordered(year, [(C, y) for y in range(2021, 2027)])}
        elif mode == 'fault': R = dict(P.map(fault, [(C, f) for f in ('hand', 'time', 'speed')], 1))
        else: v = P.map(ours, sys.argv[2:], 1); R = {k: [x[k] for x in v] for k in v[0]}
    json.dump(R, open(out, 'w'))
    if mode == 'mlb':
        for k in R['M2025']: j = [R[f'M{y}'][k] for y in range(2021, 2027)]; print('%-24s' % k, ' '.join('%8.3f' % v[0] for v in j), ' chance', ' '.join('%.3f' % (.9 * np.sum((np.array(v[1:]) - np.mean(v[1:]))**2))**.5 for v in j))
    elif mode == 'fault': [print('%-24s' % k, ' '.join('%s %8.2f' % (f, R[f][k]) for f in R)) for k in R['hand']]
