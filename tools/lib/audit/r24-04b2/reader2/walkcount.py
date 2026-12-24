# Question 4: MLB's walks counted each way, by season, from the pitches (one row a plate appearance: its last).   python3 -I walkcount.py MLB.pkl
import sys, pandas as pd, numpy as np
q = pd.read_pickle(sys.argv[1]); e = q[q.events.notna()].copy(); e['ev'] = e.events.astype(str); e = e[~e.ev.isin(['truncated_pa'])].sort_values('pitch_number').drop_duplicates(['game_pk','at_bat_number'], keep='last'); print('every event:', sorted(e.ev.unique()))
auto = q[q.description.astype(str) == 'automatic_ball'].groupby(['game_pk','at_bat_number']).size(); e['auto'] = [auto.get(k, 0) for k in zip(e.game_pk, e.at_bat_number)]
rows = []
for y, d in list(e.groupby('y')) + [('2024-25', e[e.y.isin([2024, 2025])]), ('2024-26', e[e.y >= 2024]), ('2021-25', e[e.y < 2026]), ('2021-26', e)]:
    n = len(d); w = (d.ev == 'walk').sum(); i = (d.ev == 'intent_walk').sum(); aw = ((d.ev == 'walk') & (d.auto > 0)).sum(); last = 100 * ((d.ev == 'walk') & (d.auto == 0)).sum() / (d.auto == 0).sum(); x = d.inning >= 10
    rows.append([y, n, 100 * (w + i) / n, 100 * i / n, 100 * w / n, 100 * w / (n - i), last, 100 * ((d.ev == 'walk') & ~x).sum() / ((d.ev != 'intent_walk') & ~x).sum(), 100 * d.ev.str.startswith('strikeout').sum() / n, 100 * (d.ev == 'hit_by_pitch').sum() / n])
print(pd.DataFrame(rows, columns=['', 'PA', 'all walks', 'intentional', 'unint / all PA', 'unint / PA without the intentional', '... and without PAs with an automatic ball', '... first nine innings', 'K', 'HBP']).round(2).to_string(index=False))
m = e[(e.ev != 'intent_walk')].groupby(['y', 'pitcher']).ev.agg(n='size', w=lambda v: (v == 'walk').sum()).reset_index()
rng = np.random.default_rng(3); g = {y: d for y, d in e[e.ev != 'intent_walk'].groupby('y')}; 
for y, d in g.items(): p = d.groupby('pitcher').ev.agg(n='size', w=lambda v: (v == 'walk').sum()).values; b = [100 * (lambda z: z[:, 1].sum() / z[:, 0].sum())(p[rng.integers(0, len(p), len(p))]) for _ in range(1000)]; print(y, 'standard error over pitchers', round(float(np.std(b)), 2))
