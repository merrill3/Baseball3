# My own chances of a swing, a called strike, a miss and a foul at a place, count, type and side, learned the same way for MLB (by years) and for an engine's seasons (.rec), so either side's hitters, umpire or places can be put into the other's.
#   SCR=.. python3 fits.py mlb24-25 | mlb25 | mlb24 | PIT_DIR/ARM:SEEDS=NAME    -> $SCR/fit-NAME.pkl
import sys, os, pickle, numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier as G
S = os.environ['SCR']; RB, HW = 1.45 / 12, .83; PARTS = ['swing', 'call', 'miss', 'foul']
RT = np.dtype([('px','<f4'),('z','<f4'),('ev','<f4'),('la','<f4'),('sd','<f4'),('jl','<f4'),('pid','<u4'),('bid','<u4'),('gm','<u2'),('t','u1'),('b','u1'),('s','u1'),('sl','u1'),('tl','u1'),('sp','u1'),('f','u1'),('cs','u1'),('evt','u1'),('inn','u1')])
def place(d, bot, top): d['u'] = np.where(d['sl'], d['px'], -d['px']); d['a'] = abs(d['px']) - HW; d['up'] = d['z'] > (bot + top) / 2; d['v'] = np.maximum(bot - d['z'], d['z'] - top); d['e'] = np.maximum(d['a'], d['v']); d['c'] = 3 * d['b'].astype(int) + d['s']; d['same'] = d['sl'] == d['tl']; return d
def mlb(years):
    z = np.load(S + '/raw.npz'); R = {k: z[k] for k in z.files if k not in ('ab', 'hx', 'iz')}; n = {x: i for i, x in enumerate(R['dn'])}; o = R['d']; I = lambda *k: np.isin(o, [n[x] for x in k])
    ok = np.isin(R['y'], years) & ~R['bunt'] & (R['t'] < 8) & np.isfinite(R['px'] + R['z'] + R['top'] + R['bot']) & I('ball', 'blocked_ball', 'called_strike', 'swinging_strike', 'swinging_strike_blocked', 'foul_tip', 'foul', 'hit_into_play', 'hit_by_pitch') & (R['b'] < 4) & (R['s'] < 3)
    d = {k: R[k][ok] for k in 'px z b s t sl tl top bot y gm bid pid v'.split()}; J = lambda *k: I(*k)[ok]; d['wh'] = J('swinging_strike', 'swinging_strike_blocked', 'foul_tip'); d['foul'] = J('foul'); d['ip'] = J('hit_into_play'); d['cs'] = J('called_strike'); d['hb'] = J('hit_by_pitch'); d['sw'] = d['wh'] | d['foul'] | d['ip']; d['spd'] = d.pop('v'); d['t'] = d['t'].astype(int)
    return place(d, d['bot'] - RB, d['top'] + RB)
def eng(dir, arm, seeds):
    X = [np.fromfile(f'{dir}/{arm}-{s}.rec', RT) for s in seeds]; x = np.concatenate(X); f = x['f']; d = {k: x[k] for k in ('px', 'z', 'b', 's', 'pid', 'bid', 'sd')}; d['seed'] = np.repeat(seeds, [len(v) for v in X]); d['t'] = x['t'].astype(int); d['sl'] = x['sl'] == 1; d['tl'] = x['tl'] == 1
    d['sw'], d['wh'], d['ip'], d['hb'] = (f & 1) > 0, (f & 2) > 0, (f & 4) > 0, (f & 64) > 0; d['cs'] = x['cs'] == 1; d['foul'] = d['sw'] & ~d['wh'] & ~d['ip']; d['pa'] = (f & 8) > 0; return place(d, 1.6, 3.5)
def sub(d, m): return {k: v[m] for k, v in d.items()}
def X(d): return np.column_stack([d['u'], d['v'], d['up'], d['same'], d['c'], d['t']]).astype('f4')
def ask(d): return dict(swing=(np.ones(len(d['sw']), bool), d['sw']), call=(~d['sw'] & ~d['hb'], d['cs']), miss=(d['sw'], d['wh']), foul=(d['sw'] & ~d['wh'], d['foul']))
def fit(d):
    x = X(d); o = {}
    for k, (w, y) in ask(d).items(): o[k] = G(max_iter=130, learning_rate=.15, max_leaf_nodes=63, min_samples_leaf=150, l2_regularization=1, early_stopping=False, random_state=0, categorical_features=[4, 5]).fit(x[w], y[w])
    return o
def load(n): return pickle.load(open(f'{S}/fit-{n}.pkl', 'rb'))
if __name__ == '__main__':
    q = sys.argv[1]
    if q.startswith('mlb'): d = mlb([2000 + int(v) for v in q[3:].split('-')]); n = q
    else: p, n = q.split('='); f, s = p.rsplit(':', 1); a, b = map(int, s.split('-')); d = eng(os.path.dirname(f), os.path.basename(f), range(a, b + 1))
    pickle.dump(fit(d), open(f'{S}/fit-{n}.pkl', 'wb')); print(n, len(d['sw']))
