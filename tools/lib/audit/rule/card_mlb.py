# MLB's side of the by-pitch card (r24/map.md rule 9b): r24arch/bytype/bt.py extended to every row, by batter's side and role, by season.
# python3 -I card_mlb.py CACHE_DIR[,CACHE_DIR] mlb-card.json    (releases audit-cache-v3 for 2021-23, audit-cache-v2 for 2024-26)
# Regular season; KC and SV are the curve and FO the splitter (r24-02/prep.py). Contact rows leave bunts out and need exit speed and angle.
# "rv100" is Statcast's run expectancy change; "rvt100" the same count-and-result table season.js reads the engine with (2025's), so like meets like.
import glob, json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']
C = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'inning_topbot', 'pitcher', 'stand', 'p_throws', 'count', 'pitch_type', 'zone', 'swing', 'whiff', 'inplay', 'bunt',
     'description', 'launch_speed', 'launch_angle', 'delta_run_exp', 'events', 'woba_value', 'woba_denom']
HIT = {'single': '1B', 'double': '2B', 'triple': '3B', 'home_run': 'HR'}
AB = list(HIT) + ['field_out', 'strikeout', 'grounded_into_double_play', 'force_out', 'double_play', 'fielders_choice', 'fielders_choice_out', 'field_error', 'strikeout_double_play', 'triple_play']
RV = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'r21f-targets.json')))['rv']['2025']

def month(p):
    d = pd.read_csv(p, sep='\t', usecols=C, low_memory=False)
    if not len(d): return None
    d = d.sort_values(['game_pk', 'at_bat_number', 'pitch_number'], kind='stable')
    first = d.groupby(['game_pk', 'inning_topbot'], sort=False).pitcher.transform('first')
    d['role'] = np.where(d.pitcher == first, 'SP', 'RP'); d['side'] = np.where(d.stand == d.p_throws, 'same', 'opp')
    d['t'] = d.pitch_type.replace({'KC': 'CU', 'SV': 'CU', 'FO': 'FS'}); d['y'] = d.game_date.str[:4]
    ev, desc = d.events.fillna(''), d.description
    live = d.bunt != 1; b = (d.inplay == 1) & live & d.launch_speed.notna() & d.launch_angle.notna(); la = d.launch_angle.where(b)
    inz = d.zone.isin(['heart', 'shadowIn']); out = d.zone.notna() & ~inz; sw, wh = (d.swing == 1) & live, (d.whiff == 1) & live
    res = np.select([d.inplay == 1, wh, d.swing == 1, desc == 'called_strike', desc == 'hit_by_pitch', desc.isin(['ball', 'blocked_ball', 'pitchout'])],
                    [ev.map(HIT).fillna(pd.Series(np.where(ev == 'field_error', 'E', 'O'), index=d.index)), 'S', 'F', 'C', 'H', 'B'], '')
    rv = pd.Series([RV.get(c, {}).get(r, np.nan) for c, r in zip(d['count'], res)], index=d.index, dtype=float)
    o = pd.DataFrame(dict(y=d.y, t=d.t, side=d.side, role=d.role, n=1, sw=sw, wh=wh, oz=out & live, ozsw=out & sw, bip=b, ev=d.launch_speed.where(b, 0), hard=b & (d.launch_speed >= 95),
        gb=la < 10, ld=(la >= 10) & (la <= 25), fb=(la > 25) & (la <= 50), pu=la > 50, ab=ev.isin(AB), h=ev.isin(list(HIT)), wv=d.woba_value.fillna(0), wd=d.woba_denom.fillna(0),
        rv=d.delta_run_exp.fillna(0), rt=rv.fillna(0), rn=rv.notna()))
    num = [c for c in o if c not in ('y', 't', 'side', 'role')]; o[num] = o[num].astype(float)
    w = d[d.woba_denom == 1].assign(e=ev).groupby(['y', 'e']).woba_value.agg(['sum', 'count'])
    return o.groupby(['y', 't', 'side', 'role'])[num].sum(), w

def rates(a, tot):
    p = lambda x, y, k=100: round(float(k * a[x] / a[y]), 4) if a[y] else None
    return dict(n=int(a.n), usage=round(float(100 * a.n / tot), 4), whiff=p('wh', 'sw'), chase=p('ozsw', 'oz'), ground=p('gb', 'bip'), liner=p('ld', 'bip'), fly=p('fb', 'bip'), popup=p('pu', 'bip'),
                ev=p('ev', 'bip', 1), hard=p('hard', 'bip'), avg=p('h', 'ab', 1), woba=p('wv', 'wd', 1), rv100=p('rv', 'n'), rvt100=p('rt', 'rn'))

if __name__ == '__main__':
    fs = sorted(f for c in sys.argv[1].split(',') for f in glob.glob(c + '/pitches-20*.tsv.gz'))
    with ProcessPoolExecutor(2) as e: P = [x for x in e.map(month, fs) if x]
    a = pd.concat([x[0] for x in P]).groupby(level=[0, 1, 2, 3]).sum(); w = pd.concat([x[1] for x in P]).groupby(level=[0, 1]).sum()
    out = {}
    for y in sorted(a.index.unique(0)):
        g = a.loc[y]; out[y] = {}
        for key, q in [('', slice(None))] + [('|' + s, s) for s in ('same', 'opp', 'SP', 'RP')]:
            lev = 'side' if q in ('same', 'opp') else 'role' if q in ('SP', 'RP') else None
            x = g if lev is None else g.xs(q, level=lev)
            tot = x.n.sum()
            for t in T: out[y][t + key] = rates(x.xs(t, level='t').sum(), tot)
    m = (w['sum'] / w['count']).unstack(); last = m.loc[['2024', '2025', '2026']].mean()
    wt = {k: round(float(last[k]), 3) for k in ('walk', 'hit_by_pitch', 'single', 'double', 'triple', 'home_run')}
    s = json.dumps(dict(schema='b3-card/1', source='audit-cache-v3 and v2, regular seasons', woba=wt, seasons='@'), indent=1).replace('"@"', '{\n' + ',\n'.join('  "%s": {\n' % y + ',\n'.join('   %s: %s' % (json.dumps(k), json.dumps(v)) for k, v in out[y].items()) + '\n  }' for y in out) + '\n }')
    open(sys.argv[2], 'w').write(s + '\n'); print(wt, int(a.n.sum()), 'pitches')
