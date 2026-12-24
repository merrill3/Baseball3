# The second reader's own count of MLB's zone by count (state.md 476b). Uses only the raw columns: plate_x, plate_z, sz_top, sz_bot, balls, strikes,
# description, events. It never reads the cache's own "zone" column, except to compare.   python3 -I zones.py CACHE OUT.json
import sys, glob, json, re, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
R = 1.45 / 12; C = [f'{b}-{s}' for b in range(4) for s in range(3)]
COL = ['game_pk', 'at_bat_number', 'pitch_number', 'batter', 'pitcher', 'balls', 'strikes', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'description', 'events']
def load(f):
    d = pd.read_csv(f, sep='\t', usecols=COL, dtype={'zone': str, 'description': str, 'events': str}); d['y'] = int(re.search(r'(\d{4})-\d\d\.tsv', f).group(1)); return d
if __name__ == '__main__':
    fs = sorted(glob.glob(sys.argv[1] + '/pitches-20*.tsv.gz'))
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(load, fs) if len(x)], ignore_index=True)
    dup = int(d.duplicated(['game_pk', 'at_bat_number', 'pitch_number']).sum()); out = {'duplicates': dup, 'rows': len(d)}
    de, ev = d.description.fillna(''), d.events.fillna('')
    out['descriptions'] = de.value_counts().to_dict(); out['events'] = ev.value_counts().to_dict()
    # plate appearances: the last row of each at bat that carries a finished event
    NOT = {'', 'game_advisory', 'truncated_pa', 'wild_pitch', 'passed_ball', 'other_advance', 'runner_double_play', 'ejection', 'other_out'}
    pa = ~ev.isin(NOT) & ~ev.str.contains('caught_stealing|pickoff|stolen_base'); q = d[pa]; e = ev[pa]
    out['line'] = {int(y): dict(pa=int(len(g)), bb_all=100 * float(e[g.index].isin(['walk', 'intent_walk']).mean()), bb_unint=100 * float((e[g.index] == 'walk').mean()), ibb=int((e[g.index] == 'intent_walk').sum()), k=100 * float(e[g.index].isin(['strikeout', 'strikeout_double_play']).mean()), pitches=int((d.y == y).sum())) for y, g in q.groupby('y')}
    d['c'] = d.balls * 3 + d.strikes; ok = (d.balls < 4) & (d.strikes < 3); out['odd_counts'] = int((~ok).sum()); d, de = d[ok], de[ok]
    auto = de.str.contains('automatic|intent|pitchout'); out['automatic_etc'] = int(auto.sum())
    take = de.isin(['ball', 'blocked_ball', 'called_strike']); d['take'], d['cs'] = take, de == 'called_strike'; d['swing'] = de.str.contains('swinging|foul|hit_into|missed_bunt'); d['notball'] = ~de.str.contains(r'ball|pitchout|hit_by')
    d['auto'] = auto; out['fps'] = {int(y): 100 * float(g.notball.mean()) for y, g in d[d.c == 0].groupby('y')}; out['fps_no_auto'] = {int(y): 100 * float(g.notball.mean()) for y, g in d[(d.c == 0) & ~d.auto].groupby('y')}
    m = d.plate_x.notna() & d.plate_z.notna() & d.sz_top.notna() & d.sz_bot.notna(); out['no_place'] = int((~m).sum()); d = d[m].copy()
    x, z, t, b = d.plate_x.abs(), d.plate_z, d.sz_top, d.sz_bot
    D = {'padded': (x <= 17 / 24 + R) & (z <= t + R) & (z >= b - R),               # the ball touches the batter's recorded zone
         'height_not_padded': (x <= 17 / 24 + R) & (z <= t) & (z >= b),             # the ball only counted across the plate
         'centre_only': (x <= 17 / 24) & (z <= t) & (z >= b),
         'box_1.6_3.5': (x <= .83) & (z <= 3.5) & (z >= 1.6),                       # the engine's own box laid on MLB's pitches
         'cache': d.zone.isin(['heart', 'shadowIn'])}
    for k, v in D.items(): d[k] = v
    out['agree_with_cache'] = float((d.padded == d.cache).mean())
    out['zone'] = {k: {**{int(y): (100 * g[k].groupby(g.c).mean()).tolist() for y, g in d.groupby('y')}, '2024-25': (100 * d[d.y.isin([2024, 2025])].groupby('c')[k].mean()).tolist(), '2021-25': (100 * d[d.y < 2026].groupby('c')[k].mean()).tolist()} for k in D}
    out['all'] = {k: {**{int(y): 100 * float(g[k].mean()) for y, g in d.groupby('y')}, '2024-25': 100 * float(d[d.y.isin([2024, 2025])][k].mean())} for k in D}
    out['n'] = {int(y): d[d.y == y].groupby('c').size().tolist() for y in range(2021, 2027)}
    out['sz'] = {int(y): [float(g.sz_top.mean()), float(g.sz_bot.mean()), float(g.sz_top.std()), float(g.sz_bot.std())] for y, g in d.groupby('y')}
    l = d[d.y.isin([2024, 2025])]; g = l.groupby('c')
    out['rates_2024_25'] = {'swing': (100 * g.swing.mean()).tolist(), 'zswing': (100 * l[l.padded].groupby('c').swing.mean()).tolist(), 'chase': (100 * l[~l.padded].groupby('c').swing.mean()).tolist(), 'cstake': (100 * l[l['take']].groupby('c').cs.mean()).tolist(), 'called_in': (100 * l[l['take'] & l.padded].groupby('c').cs.mean()).tolist(), 'called_out': (100 * l[l['take'] & ~l.padded].groupby('c').cs.mean()).tolist(), 'strike': (100 * g.notball.mean()).tolist()}
    # where the pitches cross, for the engine's comparison: height in feet, and distance above the bottom as a share of the padded zone
    out['height'] = {'q': [5, 10, 25, 50, 75, 90, 95], 'z': np.percentile(l.plate_z, [5, 10, 25, 50, 75, 90, 95]).tolist(), 'x': np.percentile(l.plate_x.abs(), [5, 10, 25, 50, 75, 90, 95]).tolist()}
    # called-strike chance by height on taken pitches over the middle of the plate: the height where the umpire calls half
    tk = l[l['take'] & (l.plate_x.abs() < .5)]; h = np.arange(1, 4.3, .05); out['call_by_height'] = {f'{a:.2f}': [int(len(s)), float(s.cs.mean())] for a in h for s in [tk[(tk.plate_z >= a) & (tk.plate_z < a + .05)]] if len(s) > 100}
    tw = l[l['take'] & (l.plate_z > 2) & (l.plate_z < 3)]; out['call_by_side'] = {f'{a:.2f}': [int(len(s)), float(s.cs.mean())] for a in np.arange(.4, 1.5, .05) for s in [tw[(tw.plate_x.abs() >= a) & (tw.plate_x.abs() < a + .05)]] if len(s) > 100}
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
