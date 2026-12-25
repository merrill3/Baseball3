# The swings at each count of two arms, side by side: what the arithmetic holds still and play moves. Then the parting taken apart: the same numbers on both arms' swings, with who bats, who throws, the type and the place each evened out.
#   SCR=.. ARM=P3 SEEDS=104,105,106,107 THIN=1 python3 who.py j1:104,105,106,107
import sys, os; HJ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HJ); import fitj; from fitj import *
n, s = sys.argv[1].split(':'); A = d; e = ours(n, [int(x) for x in s.split(',')]); e['pm'], e['pf'] = want9(e); p = read(json.load(open(f'{HJ}/arms/{n}.json')))
def pred(x, base):                                                     # n's numbers on arm x's swings
    global d
    import builtins; fitj.d = x; fitj.q0 = base; con = x['res'] > 1; fitj.CH = np.where(x['t'] == 1, x['ch'] / base['xSI'], np.where(x['t'] == 2, x['ch'] / base['xFC'], 1.)); x['ff'] = x['t'] < 3; x['line'] = np.zeros(len(x['t'])); fitj.SIO = np.clip((x['e'] + .3) / .6, 0, 1); fitj.L0 = 0; fitj.L0 = fitj.foul_ln(base); fitj.R0 = np.array([base['r' + t] for t in T]); fitj.S0 = np.array([base[k] for k in ('s0', 's1', 's2')]); return fitj.model(p)[0]
mA, mB = pred(A, q0), pred(e, p); mmA, mmB = A['mm'] ** (1 / q0['call']), e['mm'] ** (1 / p['call'])
Q = {'Contact (its multiplier at 1)': (mmA, mmB), 'the thrower and the rest (kk)': (A['kk'], e['kk']), 'effort': (A['eff'], e['eff']), 'late or early past reach, %': (100. * (A['r0'] <= 0), 100. * (e['r0'] <= 0)), 'feet off the zone': (A['e'], e['e']), 'MLB\'s chance there, %': (100 * A['pm'], 100 * e['pm']), 'fastballs, %': (100. * (A['t'] < 3), 100. * (e['t'] < 3))}
for k, (x, y) in Q.items(): print('%-32s' % k, '  '.join('%d strikes: %8.3f %8.3f (%+.3f, error %.3f)' % (s, x[A['s'] == s].mean(), y[e['s'] == s].mean(), y[e['s'] == s].mean() - x[A['s'] == s].mean(), (x[A['s'] == s].var() / (A['s'] == s).sum() + y[e['s'] == s].var() / (e['s'] == s).sum()) ** .5) for s in range(3)))
print(f"{n}'s numbers on {ARM}'s swings and on {n}'s own, misses %:", *['%d strikes %.2f %.2f (%+.2f);' % (s, 100 * mA[A['s'] == s].mean(), 100 * mB[e['s'] == s].mean(), 100 * (mB[e['s'] == s].mean() - mA[A['s'] == s].mean())) for s in range(3)], 'played', *['%.2f' % (100 * e['wh'][e['s'] == s].mean()) for s in range(3)])
def even(keyA, keyB):                                                  # n's swings weighted to ARM's mix of a key
    o = []
    for s in range(3):
        a, b = A['s'] == s, e['s'] == s; m = max(keyA.max(), keyB.max()) + 1; na, nb = np.bincount(keyA[a], minlength=m), np.bincount(keyB[b], minlength=m); w = (na / na.sum()) / np.maximum(nb / nb.sum(), 1e-12) * (nb > 0); w = w[keyB[b]]; o.append(100 * (mB[b] @ w / w.sum() - mA[a].mean()))
    return o
def cut(x, y, k=20): c = np.quantile(x, np.linspace(0, 1, k + 1)[1:-1]); return np.searchsorted(c, x), np.searchsorted(c, y)
pl = lambda x: (np.digitize(x['u'], np.arange(-1.6, 1.7, .2)) * 20 + np.digitize(np.where(x['up'], 1, -1) * (x['v'] + .95), np.arange(-1.6, 1.7, .2))).astype(int)
for k, (x, y) in {'Contact': cut(mmA, mmB), 'the thrower': cut(A['kk'], e['kk']), 'type': (A['t'], e['t']), 'place': (pl(A), pl(e)), 'type and place': (A['t'] * 500 + pl(A), e['t'] * 500 + pl(e)), 'balls': (A['c'] // 3, e['c'] // 3)}.items(): print('  left once %-16s is evened:' % k, ' '.join('%+.2f' % q for q in even(x, y)))
