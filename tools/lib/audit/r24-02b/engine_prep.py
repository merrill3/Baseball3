# The engine's seasons into the tables r24-02's scripts read. python3 -I engine_prep.py SEASONS_DIR WORK_DIR   (SEASONS_DIR/s104 .. s109)
# Each seed's season is prepared by r24-02/prep.py itself, then given the year 2021 + (seed - 104), so parts13.py, part4.py and part5.py run
# unchanged (the engine's tables are their 2021-26 column); ids are made distinct by seed.
import sys, os, subprocess, tempfile, numpy as np, pandas as pd
src, work = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(work, exist_ok=True)
for seed in range(104, 110):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, '-I', os.path.join(here, '..', 'r24-02', 'prep.py'), '2027', f'{src}/s{seed}', tmp], check=True, stdout=subprocess.DEVNULL)
        d = pd.read_pickle(f'{tmp}/p2027.pkl')
    year = 2021 + seed - 104
    d['y'] = np.int16(year)
    for c in ('pitcher', 'batter'): d[c] = d[c].astype(np.int64) + seed * 100000
    d['game_pk'] = d.game_pk.astype(np.int64) + seed * 10**9
    d.to_pickle(f'{work}/p{year}.pkl')
    print(seed, len(d))
