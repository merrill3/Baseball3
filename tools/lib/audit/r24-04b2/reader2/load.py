# MLB's pitches to one table, hashes checked, from the caches v3 (2021-23) and v2 (2024-26).   python3 -I load.py CACHE_DIR OUT.pkl
import sys, glob, json, re, hashlib, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C, out = sys.argv[1:3]
COL = 'game_pk game_date at_bat_number pitch_number inning inning_topbot batter pitcher stand p_throws balls strikes outs_when_up on_1b on_2b on_3b pitch_type plate_x plate_z sz_top sz_bot pfx_x pfx_z release_speed description events swing whiff contact foul inplay bunt pc'.split()
def one(a):
    f, h = a
    if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h: raise SystemExit('hash differs: ' + f)
    d = pd.read_csv(f, sep='\t', usecols=COL, low_memory=False); d['y'] = int(re.search(r'pitches-(\d{4})', f).group(1)); return d
if __name__ == '__main__':
    J = [(C + '/' + m['file'], m['sha256']) for f in sorted(glob.glob(C + '/manifest-sc*.json')) for m in json.load(open(f))['months'].values()]
    with ProcessPoolExecutor(2) as p: d = pd.concat([x for x in p.map(one, J) if len(x)], ignore_index=True)
    for c in ('game_date', 'inning_topbot', 'stand', 'p_throws', 'pitch_type', 'description', 'events', 'pc'): d[c] = d[c].astype('category')
    d.to_pickle(out); print(len(J), 'files, every hash right;', len(d), 'pitches'); print(d.groupby('y').size().to_dict()); print(d.description.value_counts().to_string()); print(d.events.value_counts().to_string())
