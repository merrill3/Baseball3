# With two strikes, does our umpire call fewer strikes than MLB's at the same places, or are the taken pitches elsewhere? MLB's called strikes on takes learned (trees) from place, count and type; read on MLB's unseen games and on ours.
#   python3 -I calls8.py AUDIT_DIR SITE_PACKAGES MLB.npz PIT_DIR ARM SEEDS
import sys; A = sys.argv[1]; sys.path[:0] = [A + '/r24-04b5/reader']; sys.path.append(sys.argv[2]); from lib import *; from sklearn.ensemble import HistGradientBoostingClassifier as H
E = eng(sys.argv[4], sys.argv[5], [int(x) for x in sys.argv[6].split(',')]); E = sub(E, E['tk']); X = lambda d: np.column_stack([d['u'], d['v'], d['h'] > .5, d['c'], d['t']]); two = E['s'] == 2
fit = lambda M: H(max_iter=130, learning_rate=.12, max_leaf_nodes=48, min_samples_leaf=100, early_stopping=False, random_state=0, categorical_features=[3, 4]).fit(X(M), M['cs'])
B = [-9, -.2, -.1, 0, .1, .2, 9]
for ys in ([2024], [2025], [2024, 2025]):
    M = mlb(sys.argv[3], ys); M = sub(M, M['tk'] & (M['e'] < 1.5)); m = fit(M); p = m.predict_proba(X(E))[:, 1]; r = lambda q: '%5.1f %5.1f (%+.1f)' % (100 * E['cs'][q].mean(), 100 * p[q].mean(), 100 * (E['cs'][q].mean() - p[q].mean())); L = lambda q: 1000 * q
    print(ys, 'called %% of takes at our places, ours, MLB: all %s; before two strikes %s; two strikes %s' % (r(two | ~two), r(~two), r(two))); print('   two strikes by distance:', '  '.join('%+.1f..%+.1f %s' % (B[i], B[i + 1], r(two & (E['e'] > B[i]) & (E['e'] <= B[i + 1]))) for i in range(6))); print('   two strikes by type:    ', '  '.join('%s %s' % (T[t], r(two & (E['t'] == t))) for t in range(8)))
    print('   strikeouts looking a batter if our umpire were theirs: x %.3f' % (p[two].sum() / E['cs'][two].sum()))
