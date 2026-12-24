# The look, second half: pop-ups and the spread of launch by type; then two mends in the engine's own terms, by arithmetic on P3's balls (our own chance of a homer and worth at an exit speed, launch and depth, learned on P3's balls).
#   SCR=.. python3 look2.py P3:SEED,SEED ..
import sys, os, io, json, contextlib; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../r24-04b12', H]
from lib12 import *; from sklearn.ensemble import HistGradientBoostingRegressor as R
with contextlib.redirect_stdout(io.StringIO()): import look as K
d, M, by, W, row, ipr, use = K.d, K.M, K.by, K.W, K.row, K.ipr, K.use; NG = 4860 * len(K.J)
print('%-46s' % '' + ' '.join('%7s' % t for t in T))
for n, x in (('MLB', M), ('ours, ' + K.n, d)): row(n + ': over 50 degrees, %', 100 * by(x, x['la'] > 50)); row('   under -10, %', 100 * by(x, x['la'] < -10)); row('   10 to 25, %', 100 * by(x, (x['la'] >= 10) & (x['la'] < 25))); row('   launch, middle', [np.median(x['la'][x['t'] == t]) for t in range(8)]); row('   launch, spread (sd)', [x['la'][x['t'] == t].std() for t in range(8)])
row('ours: fair core, inches', by(d, d['core0']), '%7.2f'); row('   offset spread in play, inches', [d['offq'][d['t'] == t].std() for t in range(8)], '%7.2f'); row('   launch spread the offset gives', [d['lift0'][d['t'] == t].std() for t in range(8)])
X = lambda ev, la: np.column_stack([ev, la, d['dep']]); G = lambda y: R(max_iter=200, min_samples_leaf=150, early_stopping=False, random_state=0).fit(X(d['ev'], d['la']), y); GH, GV = G(d['hr'] * 1.), G(W(d)); h0, v0 = GH.predict(X(d['ev'], d['la'])), GV.predict(X(d['ev'], d['la']))
def tell(n, ev, la): h, v = GH.predict(X(ev, la)), GV.predict(X(ev, la)); f = K.FR[K.n]; print('\n' + n + ': exit speed %+.2f, front flies %.1f (MLB %.1f), front grounders %.1f (MLB %.1f)' % ((ev - d['ev']).mean(), ev[f & (la >= 25) & (la < 50)].mean(), M['ev'][K.FR['MLB'] & (M['la'] >= 25) & (M['la'] < 50)].mean(), ev[f & (la < 5)].mean(), M['ev'][K.FR['MLB'] & (M['la'] < 5)].mean())); row('   over 50 degrees, %', 100 * by(d, la > 50)); K.say('  ', ipr * by(d, v - v0), 100 * by(d, h - h0))
def speed(bar=True, time=True, top=0.):                                 # early swings: the bar's timing part off, the timing loss off; top: a loss for a bat over the ball, by inches past 30 in front
    e = d['tm'] < 0; b = 11 * d['ins'] + .18 * np.where(e & bar, 0, d['tm']) + d['nbar']; kB = 1 - np.minimum(.9, d['sq'] * .135 * np.abs(b / 10) ** 1.8 * np.where(b > 0, 1.35, 1)); kT = np.where(e & time, 1, d['kTime']); kX = 1 - top * np.clip(d['dep'] - 34, 0, 20) / 10 * np.clip(d['offq'], 0, 1.5); return np.maximum(20, (d['ev'] - d['nev']) / (d['kBar'] * d['kTime']) * kB * kT * kX + d['nev'])
tell('early swings lose nothing along the bat for their timing', speed(True, False), d['la']); tell('nor by the timing loss', speed(True, True), d['la']); tell('the same, and a bat over the ball loses more out front', speed(True, True, .12), d['la'])
ref = d['core0'][d['t'] == 0].mean()
for sh in (.5, 1.): f = (ref / d['core0']) ** sh; la = np.clip(d['la'] + d['lift0'] * (f - 1), -80, 89); la = np.clip(la - (by(d, la) - by(d, d['la']))[d['t']], -80, 89); tell('launch from the offset counted %d %% in shares of the core, each type\'s mean launch kept' % (100 * sh), d['ev'], la)
tell('that, and early swings lose nothing for their timing (both parts)', speed(True, True), la); LS = la
# the least each type's launch spread must narrow to reach MLB's, whatever the cause
s = np.array([M['la'][M['t'] == t].std() / d['la'][d['t'] == t].std() for t in range(8)]); m = by(d, d['la']); la = m[d['t']] + (d['la'] - m[d['t']]) * s[d['t']]; print('\nspread x', s.round(2)); tell('each type\'s launch spread at MLB\'s (a picture, not a mend)', d['ev'], la)
