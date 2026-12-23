# Every column's sign and unit: the engine's seasons beside MLB 2024-26, and the engine's own league numbers against its season report.
# python3 -I cols.py SEASONS_DIR ENGINE_WORK MLB_WORK
import sys, os, json, glob, numpy as np, pandas as pd
src, ew, mw = sys.argv[1:4]
T = ['FF','SI','FC','SL','ST','CU','CH','FS']
E = pd.concat([pd.read_pickle(f'{ew}/p{y}.pkl') for y in range(2021, 2027)], ignore_index=True)
M = pd.concat([pd.read_pickle(f'{mw}/p{y}.pkl') for y in (2024, 2025, 2026)], ignore_index=True)
def row(name, f, fmt='.3f'):
    a, b = f(E), f(M); print(f'{name:58s} engine {a:{fmt}}   MLB {b:{fmt}}')
print('n pitches: engine', len(E), ' MLB', len(M))
for d in (E, M):
    d['h'] = (d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot)
    d['inzone'] = d.zc.isin([0, 1]).astype(float)
row('share of pitches to opposite-hand batters', lambda d: d.side.mean())
row('share of pitches by left-handed pitchers', lambda d: d.hand.mean())
row('pitches per game', lambda d: len(d) / d.game_pk.nunique(), '.1f')
row('share on 0-0', lambda d: ((d.balls == 0) & (d.strikes == 0)).mean())
row('share with a runner in scoring position', lambda d: d.risp.mean())
row('share with any runner on', lambda d: d.on.mean())
row('share 3rd+ time through', lambda d: (d.tto == 3).mean())
row('share with a previous pitch in the plate appearance', lambda d: (d.prev >= 0).mean())
row('share starter outings', lambda d: d.start.mean())
row('plate_x, ft, mean |x|', lambda d: d.plate_x.abs().mean())
row('plate_z, ft, mean', lambda d: d.plate_z.mean())
row('sz_top, ft', lambda d: d.sz_top.mean())
row('sz_bot, ft', lambda d: d.sz_bot.mean())
row('height in zone h, mean (0 bottom, 1 top)', lambda d: d.h.mean())
for k, n in enumerate(['heart','shadow','chase','waste']): row(f'share {n}', lambda d: (d.zc == k).mean())
for i, t in enumerate(T):
    row(f'{t} release_speed, mph', lambda d: d[d.t == i].release_speed.mean(), '.1f')
print('arm-side x, inches (+ arm side), by hand of pitcher:')
for i, t in enumerate(T):
    for h, hn in enumerate('RL'):
        row(f'  {t} {hn}HP', lambda d: d[(d.t == i) & (d.hand == h)].x.mean(), '.2f')
# hit batters and called strikes: read the engine's own rows
def take(d, files, cols):
    return pd.concat([pd.read_csv(f, sep='\t', usecols=cols) for f in files], ignore_index=True)
COLS = ['events','description','stand','plate_x','zone','game_pk']
ef = [f for s in range(104, 110) for f in sorted(glob.glob(f'{src}/s{s}/pitches-*.tsv.gz'))]
mf = [f for y in (2024, 2025, 2026) for f in sorted(glob.glob(f'{mw}/../mlb/pitches-{y}-*.tsv.gz')) if os.path.getsize(f) > 1000]
e, m = take(None, ef, COLS), take(None, mf, COLS)
for st in 'RL':
    for name, d in (('engine', e), ('MLB', m)):
        x = d[(d.events == 'hit_by_pitch') & (d.stand == st)].plate_x
        print(f'hit batters, stand {st}: mean plate_x {name} {x.mean():+.2f} ft (n={len(x)})')
for z in ['heart','shadowIn','shadowOut','chase','waste']:
    r = [100 * (d[(d.zone == z) & d.description.isin(['ball','called_strike'])].description == 'called_strike').mean() for d in (e, m)]
    print(f'called strikes of takes, {z:9s}: engine {r[0]:5.1f}  MLB {r[1]:5.1f}')
# the engine against its own season report
print('league numbers, export rows against the season report (each seed):')
for s in range(104, 110):
    d = take(None, sorted(glob.glob(f'{src}/s{s}/pitches-*.tsv.gz')), COLS + ['post_bat_score', 'bat_score'])
    L = json.load(open(f'{src}/s{s}/manifest.json'))['seasons']['2027']; line = json.load(open(f'{src}/s{s}/line.json'))['line']
    pa = d.events.notna().sum(); g = d.game_pk.nunique(); R = (d.post_bat_score - d.bat_score).sum()
    k = d.events.fillna('').str.startswith('strikeout').sum(); bb = (d.events == 'walk').sum()
    print(f'  {s}: games {g}/{L["league"]["games"]}, R {R}/{L["league"]["R"]}, PA {pa}/{L["league"]["PA"]}, K {k}/{L["league"]["K"]}, BB {bb}/{L["league"]["BB"]}, pitches {len(d)}/{L["pitches"]}, checks {L["checks"]};'
          f' runs a team-game {R / g / 2:.4f} against line {line["league.runs"]:.4f}, K% {100 * k / pa:.3f} against {line["league.k_pct"]:.3f}')
