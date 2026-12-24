# MLB's swings at like places, types and counts, 2024-25: the chance of a miss, and of a foul once the bat meets the ball. Boosted trees (feet toward the batter, feet past the top or bottom, upper or lower half, count, type; each batter-season's own zone), stored as a table, so the judge needs no raw pitches.
#   SCR=SCRATCH python3 surf9.py test      MLB's unseen games by place, type and strikes; every year 2021 to 2026 less the model, for steadiness
#   SCR=SCRATCH python3 surf9.py table     -> surf9.npz (miss, foul: count, type, feet toward the batter, height), mlb9.json (MLB's own rates and swings by line)
from lib9 import *; from sklearn.ensemble import HistGradientBoostingClassifier as G
X = lambda d: np.column_stack([d['u'], d['v'], d['up'], d['c'], d['t']])
def trees(d, y, seed=0): return G(max_iter=130, learning_rate=.15, max_leaf_nodes=63, min_samples_leaf=120, l2_regularization=1, early_stopping=False, random_state=seed, categorical_features=[3, 4]).fit(X(d), y)
def pair(d): q = ~d['wh']; return trees(d, d['wh']), trees(sub(d, q), d['foul'][q])
def tell(d, m, f, ind='  '):
    q = ~d['wh']; w = d['wh'] - m.predict_proba(X(d))[:, 1]; k = d['foul'][q] - f.predict_proba(X(sub(d, q)))[:, 1]; P = places(d); g = lambda r, ms, fm='%+5.1f': ' '.join(fm % (100 * r[x].mean()) for x in ms); off = d['e'] > 0; A = [d['s'] == i for i in range(3)]; Y = [z & (d['t'] == t) for z in (~off, off) for t in range(8)]
    print(ind + 'misses: places', g(w, P.values()), '| strikes', g(w, A), '| types', g(w, [d['t'] == t for t in range(8)]), '| all %+.2f' % (100 * w.mean())); print(ind + 'fouls:  places', g(k, [x[q] for x in P.values()]), '| strikes', g(k, [x[q] for x in A]), '\n' + ind + '        types in the zone', g(k, [x[q] for x in Y[:8]]), '| off it', g(k, [x[q] for x in Y[8:]]), '| all %+.2f' % (100 * k.mean()))
if __name__ == '__main__':
    M = mlb([2024, 2025])
    if sys.argv[1] == 'test':
        print('places:', ', '.join(places(sub(M, np.arange(len(M['t'])) < 9)))); h = M['gm'] % 2 == 0; m, f = pair(sub(M, h)); print('unseen games, MLB less the model, points'); tell(sub(M, ~h), m, f); m, f = pair(M); print('each year less the model of 2024-25')
        for y in range(2021, 2027): print(' ', y); tell(mlb([y]), m, f, '    ')
    else:
        m, f = pair(M); u = np.round(np.arange(-3.5, 3.501, .05), 3); z = np.round(np.arange(-3, 3.001, .05), 3); U, Z, C, Y = [x.ravel() for x in np.meshgrid(u, z, np.arange(12), np.arange(8), indexing='ij')]; XX = np.column_stack([U, abs(Z) - .95, Z > 0, C, Y]); R = {}
        for n, k in (('miss', m), ('foul', f)): R[n] = np.round(1000 * np.concatenate([k.predict_proba(XX[i:i + 400000])[:, 1] for i in range(0, len(XX), 400000)]).reshape(len(u), len(z), 12, 8).transpose(2, 3, 0, 1)).astype('u2')
        np.savez_compressed(H + '/surf9.npz', **R); print(os.path.getsize(H + '/surf9.npz'), 'bytes')
