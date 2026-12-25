# Step 4b16 (state.md 499), step 1: one season of pitches (MLB's cache or ours) into a small table with each pitch's cell and what
# the pitch alone says about it (chance of a miss on a swing, of a swing off the plate, worth of a ball in play). Same code for both.
# SKL=folder with scikit-learn, pyarrow  python3 -I prep.py OUTDIR NAME GLOB [YEAR]     prints totals only; ids stay in OUTDIR
import sys, os; sys.path.insert(0, os.environ['SKL'])
import numpy as np, pandas as pd, glob, json, time
from sklearn.ensemble import HistGradientBoostingClassifier as HC
out, name, pat = sys.argv[1:4]; t0 = time.time(); os.makedirs(out, exist_ok=True)
num = ('game_pk batter pitcher balls strikes release_speed release_extension release_pos_z plate_x plate_z sz_top sz_bot ivb hb vaa launch_speed launch_angle '
       'delta_run_exp woba_value woba_denom bat_speed swing_length attack_angle attack_direction swing_path_tilt miss_distance swing whiff contact foul inplay bunt').split()
use = num + 'pitch_type stand p_throws events game_date'.split()
d = pd.concat([pd.read_csv(f, sep='\t', usecols=use, low_memory=False) for f in sorted(glob.glob(pat))], ignore_index=True)
for c in num: d[c] = pd.to_numeric(d[c], errors='coerce').astype('float32' if c != 'game_pk' else 'float64')
FB, BR, OS = ['FF', 'SI', 'FC'], ['SL', 'ST', 'CU', 'KC', 'SV', 'CS'], ['CH', 'FS', 'FO', 'SC']
pa = d.events.fillna('').astype(str); nall = len(d)
d['pa'] = (pa.ne('') & ~pa.isin(['truncated_pa', 'caught_stealing_2b', 'pickoff_1b', 'pickoff_2b'])).astype('int8')
npa = d.pa.sum(); PA = d.groupby('batter').pa.sum(); BF = d.groupby('pitcher').pa.sum()
d = d[d.pitch_type.isin(FB + BR + OS) & d.plate_x.notna() & d.plate_z.notna() & d.release_speed.notna() & (d.sz_top > d.sz_bot) & (d.bunt != 1)].copy()
d['ty'] = d.pitch_type.replace({'KC': 'CU', 'CS': 'CU', 'SV': 'ST', 'FO': 'FS', 'SC': 'CH'})
d['fam'] = np.where(d.ty.isin(FB), 0, np.where(d.ty.isin(BR), 1, 2)).astype('int8')     # 0 fastballs, 1 breaking, 2 off-speed
d['h'] = ((d.plate_z - d.sz_bot) / (d.sz_top - d.sz_bot)).astype('float32')
d['s'] = (np.where(d.stand == 'R', -1, 1) * d.plate_x).astype('float32')                  # feet, above 0: inside
d['hbi'] = (np.where(d.p_throws == 'R', 1, -1) * d.hb).astype('float32')
d['same'] = (d.stand == d.p_throws).astype('int8'); d['lhb'] = (d.stand == 'L').astype('int8')
hz = np.where(d.h > .66, 0, np.where(d.h >= .33, 1, 2)); sd = np.where(d.s > 0, 0, 1); slow = (d.fam > 0).astype(int)
d['A'] = (slow * 6 + hz * 2 + sd).astype('int8')                                          # 12 cells: type x height (high, middle, low) x side (in, out)
sp = np.where(d.fam == 0, np.where(d.release_speed >= 95, 0, 1), d.fam + 1); d['B'] = (sp * 3 + hz).astype('int8')
ox = d.plate_x.abs() - .83; up, dn = d.h - 1.07, -.07 - d.h; d['zone'] = ((ox <= 0) & (up <= 0) & (dn <= 0)).astype('int8')
ht = d.sz_top - d.sz_bot; far = np.stack([up * ht, dn * ht, np.where(d.s > 0, ox, -9), np.where(d.s > 0, -9, ox)]); d['C'] = np.where(d.zone == 1, -1, slow * 4 + far.argmax(0)).astype('int8') # off the plate: over, under, inside, outside
code = {t: i for i, t in enumerate(['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'])}; d['tc'] = d.ty.map(code).astype('int8')
d['half'] = (d.game_pk % 2).astype('int8')
base = ['tc', 'release_speed', 'h', 's', 'plate_z', 'same', 'lhb', 'balls', 'strikes']; more = base + ['ivb', 'hbi']
fold = (d.batter * 7 + 3).astype(int) % 5
def rest(k, y, F, tag):
    """chance from the pitch alone, each hitter scored by a model that never saw the hitter"""
    p = np.full(len(d), np.nan, 'float32'); X = d[F].values.astype('float32'); y = np.asarray(y, float)
    for f in range(5):
        tr = np.where(k & (fold != f).values)[0]; te = np.where(k & (fold == f).values)[0]
        m = HC(max_iter=160, learning_rate=.09, max_leaf_nodes=24, min_samples_leaf=150, l2_regularization=5, categorical_features=[0], early_stopping=False, random_state=1).fit(X[tr], y[tr])
        p[te] = m.predict_proba(X[te])[:, 1]
    d[tag] = p
sw = (d.swing == 1).values
hasb = d.ivb.notna().mean() > .5
rest(sw, d.whiff == 1, more if hasb else base, 'pm')
rest((d.C >= 0).values, d.swing == 1, more if hasb else base, 'pc')
keep = ['game_pk', 'batter', 'pitcher', 'half', 'tc', 'fam', 'A', 'B', 'C', 'zone', 'h', 's', 'release_speed', 'ivb', 'hbi', 'same', 'lhb', 'balls', 'strikes', 'swing', 'whiff', 'foul', 'inplay', 'pm', 'pc', 'launch_speed', 'launch_angle',
        'delta_run_exp', 'bat_speed', 'swing_length', 'attack_angle', 'attack_direction', 'swing_path_tilt', 'miss_distance', 'sz_top', 'sz_bot', 'woba_value', 'woba_denom', 'pa']
d['mon'] = pd.to_datetime(d.game_date).dt.month.astype('int8')
d[keep + ['mon']].to_parquet(f'{out}/{name}.parquet')
pd.concat([PA.rename('pa').rename_axis('id').reset_index().assign(who='b'), BF.rename('pa').rename_axis('id').reset_index().assign(who='p')]).to_parquet(f'{out}/{name}.pa.parquet')
s = d[sw]; q = s.pm.clip(1e-4, 1 - 1e-4); y = (s.whiff == 1)
ll = -(np.log(q) * y + np.log(1 - q) * (1 - y)).mean(); m = y.mean(); l0 = -(m * np.log(m) + (1 - m) * np.log(1 - m))
print(f'{name}: pitches {nall}, kept {len(d)}, plate appearances {npa}, swings {sw.sum()}, misses {100*m:.2f}, model {100*s.pm.mean():.2f}, told by the pitch {100*(1-ll/l0):.1f} %, break used {hasb}, {time.time()-t0:.0f} s', flush=True)
