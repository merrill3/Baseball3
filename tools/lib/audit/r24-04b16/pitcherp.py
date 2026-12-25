# Step 4b16: for pitchers, the pitch's own chance of a miss by a stricter model: release height and side, extension, the speed gap to the pitcher's
# own fastball added (where the season has them), and each PITCHER scored by a model that never saw the pitcher. SKL=.. python3 -I pitcherp.py mlb2024 GLOB
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib16 import *
import glob
from sklearn.ensemble import HistGradientBoostingClassifier as HC
name, pat = sys.argv[1:3]; d = pd.read_parquet(f'{T}/{name}.parquet'); F = ['tc', 'release_speed', 'h', 's', 'same', 'lhb', 'balls', 'strikes', 'ivb', 'hbi', 'gap', 'rz', 'rx', 'ext', 'arm']
use = 'release_pos_x release_pos_z release_extension arm_angle p_throws pitch_type plate_x plate_z release_speed sz_top sz_bot bunt'.split()
e = pd.concat([pd.read_csv(f, sep='\t', usecols=use, low_memory=False) for f in sorted(glob.glob(pat))], ignore_index=True).loc[d.index] # prep.py kept the rows' places
assert np.allclose(e.release_speed.values, d.release_speed.values, atol=.01)
d['rz'], d['rx'], d['ext'], d['arm'] = e.release_pos_z, np.where(e.p_throws == 'R', 1, -1) * e.release_pos_x, e.release_extension, e.arm_angle
d['gap'] = d.pitcher.map(d[d.tc < 2].groupby('pitcher').release_speed.mean()) - d.release_speed
s = d[d.swing == 1]; X = s[F].values.astype('float32'); y = (s.whiff == 1).values; fo = (s.pitcher.values.astype(int) * 7 + 3) % 5; p = np.zeros(len(s), 'float32')
for f in range(5): m = HC(max_iter=160, learning_rate=.09, max_leaf_nodes=24, min_samples_leaf=150, l2_regularization=5, categorical_features=[0], early_stopping=False, random_state=1).fit(X[fo != f], y[fo != f]); p[fo == f] = m.predict_proba(X[fo == f])[:, 1]
d['pp'] = np.nan; d.loc[d.swing == 1, 'pp'] = p; d[['pp']].to_parquet(f'{T}/pp-{name}.parquet'); print(name, 'told', round(100 * (1 - (-(np.log(p) * y + np.log(1 - p) * (1 - y)).mean()) / (-(y.mean() * np.log(y.mean()) + (1 - y.mean()) * np.log(1 - y.mean())))), 1), flush=True)
