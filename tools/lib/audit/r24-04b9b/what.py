# What stands behind the type's name? Trees that know place (feet inside, height), strikes, the pitcher's side; then one more thing. Learned on MLB's even games, scored on the odd ones: the share of the type's own gain in log-loss that each gives. A bat over or under a fouled ball the same way.
from lib9b import *; from sklearn.ensemble import HistGradientBoostingClassifier as G; from sklearn.metrics import log_loss
d = mlb(); d = sub(d, np.isfinite(d['ivb'] + d['vaa'] + d['spd'] + d['hb'])); A = np.column_stack([np.ones(len(d['t'])), d['z'], d['px'], abs(d['px'])]); d['dv'] = d['vaa'] - A @ np.linalg.lstsq(A, d['vaa'], rcond=None)[0]; same = d['sl'] == d['tl']; hb = np.where(d['tl'], -d['hb'], d['hb']); tr = d['gm'] % 2 == 0
# the hitter's guess: the pitcher's own fastball (four-seamer or sinker, whichever more), so rise and speed against it
key = d['pid'] * 10 + d['y'] - 2020; _, i = np.unique(key, return_inverse=True); f = np.isin(d['t'], (0, 1)); n = np.bincount(i, f); own = lambda v: np.where(n[i] > 30, (np.bincount(i, np.where(f, v, 0)) / np.maximum(n, 1))[i], np.nan)
base = [d['u'], d['h'], d['s'], same]; S_ = {'nothing more': [], 'type': [d['t']], 'rise': [d['ivb']], 'speed': [d['spd']], 'approach angle': [d['dv']], 'rise, speed': [d['ivb'], d['spd']], 'approach angle, speed': [d['dv'], d['spd']], 'rise, speed, run': [d['ivb'], d['spd'], hb], 'rise, speed less his own fastball': [d['ivb'] - own(d['ivb']), d['spd'] - own(d['spd'])], 'type, rise, speed': [d['t'], d['ivb'], d['spd']]}
Y = {'misses': (np.ones(len(d['t']), bool), d['wh']), 'fouls of contact': (~d['wh'], d['foul']), 'fouls: under or over': (d['foul'] & ((d['la'] > 30) | (d['la'] < 0)), d['la'] > 30)}
print('%-36s' % 'share of the type\'s gain, %' + ' '.join('%22s' % y for y in Y)); O = {}
for k, X in S_.items():
    M = np.column_stack(base + X)
    for y, (m, v) in Y.items(): a, b = m & tr, m & ~tr; O[k, y] = log_loss(v[b], G(max_iter=100, learning_rate=.15, max_leaf_nodes=31, min_samples_leaf=200, early_stopping=False, random_state=0).fit(M[a], v[a]).predict_proba(M[b])[:, 1])
    if k != 'nothing more' and ('type', 'misses') in O: [print('%-36s' % q + ' '.join('%22.0f' % (100 * (O['nothing more', y] - O[q, y]) / (O['nothing more', y] - O['type', y])) for y in Y), flush=True) for q in [k]]
