# 7b2w, written after out/read.txt was seen: the same grid at 1 on MLB's own pitches, by kind and count, beside what happened.
#   python3 -I -W ignore kinds638.py > out/kinds.txt
import pandas as pd, numpy as np
exec(open(__file__.replace('kinds638', 'part1')).read().split("P = pd.read_pickle")[0])
P = pd.read_pickle('/root/w/m638.pkl'); P['g'] = grid(P.plate_x.values.astype(float), P.plate_z.values.astype(float)); P['h'] = P.wp | P.pb
P['kind'] = P.pitch_type.replace(dict(KC='CU', SV='CU', CS='CU', FO='FS', SC='FS')); P['count'] = P.balls.astype(int).astype(str) + '-' + P.strikes.astype(int).astype(str)
for k in ('kind', 'count'):
    g = P.groupby(k).agg(pitches=('h', 'size'), happened=('h', 'mean'), grid=('g', 'mean')); g = g[g.pitches > 5000]; g[['happened', 'grid']] *= 1000; g['ratio'] = g.happened / g.grid
    print('MLB 2024-26, per 1,000 rule pitches\n' + g.round(2).to_string() + '\n')
