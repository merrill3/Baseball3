# The same, one swing at a time: our engine's own squaring up turned up and down, the same swings; per point of squared-up balls, beside MLB's hitters (barrel21.py).   SCR=.. python3 barrel21b.py
from score21 import *
O, price, W = load('sq'); V = np.array([.7, .7, .7, .7 + .85]); top = lambda ev: ev / (1.23 * O['bs'] + .23 * O['spd'])
def R(q): b = (q['res'] == 2) & np.isfinite(q['la']); e = q['ev'][b]; P = price[cell(e, q['la'][b], q['sp'][b])]; h = P.sum(1); s = top(q['ev'])[b] >= .8; g = (q['la'][b] > 8) & (q['la'][b] < 32); return np.array([100 * s.mean(), e.mean(), *np.percentile(e, (10, 25, 50, 75, 90)), 100 * P[:, 3].mean(), 100 * h.mean(), 100 * (.7 * h + .85 * P[:, 3]).mean(), 100 * (s & g).mean(), e[~s].mean()])
b = R(O); S1 = O['sets']; N = ['squared-up share', 'exit speed', '10th', '25th', '50th', '75th', '90th', 'homers a 100 balls', 'hits a 100 balls', 'runs a 100 balls', 'squared up at 8 to 32 degrees', 'exit speed, not squared up']; d = {n: R(S1[n]) - b for n in S1}
print('%-32s' % 'change' + ' '.join('%8s' % n for n in d)); [print('%-32s' % N[i] + ' '.join('%+8.3f' % d[n][i] for n in d)) for i in range(len(N))]
print('\nper point of squared-up balls'); [print('%-32s' % N[i] + ' '.join('%+8.3f' % (d[n][i] / d[n][0]) for n in d)) for i in range(1, len(N))]
sq = O['sq0'][O['ip']]; hid = O['hs'][O['ip']]; _, i = np.unique(hid, return_index=True); print('\nbat.square between hitters: mean %.3f, SD %.3f, 10th %.3f, 90th %.3f' % (sq[i].mean(), sq[i].std(), *np.percentile(sq[i], (10, 90))))
