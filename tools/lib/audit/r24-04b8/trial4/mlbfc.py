# MLB's cutters by count, 2024-25: pitches, in the zone (r24-04b2/mlb.py's own definition, which gives the gate's 59.65 behind), hit batters.   python3 -I mlbfc.py CACHE OUT.json
import sys, glob, re, json, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
R = 1.45 / 12; HW = 17 / 24 + R
def load(f):
    d = pd.read_csv(f, sep='\t', usecols=['balls', 'strikes', 'pitch_type', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'description'], dtype={'pitch_type': str, 'description': str}); d = d[(d.pitch_type == 'FC') & (d.balls < 4) & (d.strikes < 3)].dropna(subset=['plate_x', 'plate_z', 'sz_top', 'sz_bot'])
    u = np.maximum(abs(d.plate_x) / HW, abs(d.plate_z - (d.sz_top + d.sz_bot) / 2) / ((d.sz_top - d.sz_bot) / 2 + R)); c = (3 * d.balls + d.strikes).astype(int).values; return np.array([np.bincount(c, v, 12) for v in (np.ones(len(d)), (u <= 1).values * 1., (d.description == 'hit_by_pitch').values * 1.)])
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as p: A = sum(p.map(load, sorted(glob.glob(sys.argv[1] + '/pitches-202[45]*.tsv.gz'))))
    json.dump({'seasons': '2024-2025', 'n, zone, hit by count': A.tolist()}, open(sys.argv[2], 'w')); b, s = np.divmod(np.arange(12), 3)
    for k, m in (('ahead', s > b), ('even', s == b), ('behind', b > s), ('all', s >= 0)): print(k, int(A[0, m].sum()), round(100 * A[1, m].sum() / A[0, m].sum(), 2), 'hit a 1,000', round(1000 * A[2, m].sum() / A[0, m].sum(), 2))
