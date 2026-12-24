# The reader's own load of MLB's raw pitches.   python3 -I load.py V2_DIR V3_DIR OUT.pkl
import sys, glob, re, pandas as pd
from concurrent.futures import ProcessPoolExecutor
C = ['pitcher','batter','stand','p_throws','balls','strikes','pitch_type','plate_x','plate_z','sz_top','sz_bot','description','bunt','launch_angle','launch_speed','swing','whiff','inplay','events']
def one(f):
    d = pd.read_csv(f, sep='\t', usecols=C, low_memory=False); d['y'] = int(re.search(r'(\d{4})-\d\d\.tsv', f)[1]); return d
if __name__ == '__main__':
    fs = sorted(glob.glob(sys.argv[1]+'/pitches*') + glob.glob(sys.argv[2]+'/pitches*'))
    with ProcessPoolExecutor(4) as p: d = pd.concat([x for x in p.map(one, fs) if len(x)], ignore_index=True)
    T = {'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'ST','CU':'CU','KC':'CU','SV':'CU','CH':'CH','FS':'FS','FO':'FS'}
    print(len(d), 'rows; types dropped:', d.pitch_type[~d.pitch_type.isin(T)].value_counts(dropna=False).to_dict()); d['t'] = d.pitch_type.map(T)
    for c in ('t','stand','p_throws','description','events'): d[c] = d[c].astype('category')
    d.drop(columns='pitch_type').to_pickle(sys.argv[3])
