# Why arithmetic and play part at two strikes. 1: on an arm's own recorded swings and its own numbers, the arithmetic's chance of a miss against what was played, by strikes. 2: the change from arm A to arm B by strikes: the arithmetic on A's swings with B's numbers, and what B played.
#   SCR=.. ARM=j1 SEEDS=104,105,106,107 THIN=1 python3 two.py j2:108,109,110,111
import sys, os; HJ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HJ); import fitj; from fitj import *
F = lambda v: ' '.join('%7.2f' % x for x in v); st = lambda d, y: np.array([100 * y[d['s'] == s].mean() for s in range(3)])
def own(d, m, n):
    print('%s: misses %% with 0, 1, 2 strikes: played %s   arithmetic %s   played less arithmetic %s   (noise %s)' % (n, F(st(d, d['wh'])), F(st(d, m)), F(st(d, d['wh'] - m)), F([100 * (d['wh'][d['s'] == s].mean() * (1 - d['wh'][d['s'] == s].mean()) / (d['s'] == s).sum()) ** .5 for s in range(3)])))
m0, f0, *_ = model(q0); own(d, m0, ARM); A = d; mA = m0; keepA = st(d, d['wh']); keepG = st(d, d['wh'] - d['pm']); pmA = st(d, d['pm']); D0 = {k: np.array([st(sub(d, d['grp'] == g), v[d['grp'] == g]) for g in np.unique(d['grp'])]) for k, v in (('miss', d['wh']), ('want', d['pm']))}
for q in sys.argv[1:]:
    n, s = q.split(':'); p = read(json.load(open(f'{HJ}/arms/{n}.json'))); m1 = model(p)[0]; e = ours(n, [int(x) for x in s.split(',')]); e['pm'], e['pf'] = want9(e)
    ch = st(A, m1 - m0); pl = st(e, e['wh']) - keepA; g = st(e, e['wh'] - e['pm']) - keepG
    print(f'{ARM} to {n}: change of misses: arithmetic {F(ch)}   played {F(pl)}   played against MLB at like places {F(g)}   MLB-expected at our places {F(st(e, e["pm"]) - pmA)}')
    # who swings with two strikes: thirds of Contact's multiplier
    for lab, x, w in ((ARM, A, None), (n, e, None)): print('   %-4s Contact\'s multiplier, mean by strikes %s; share of swings by strikes %s' % (lab, F([x['mm'][x['s'] == k].mean() for k in range(3)]), F([100 * (x['s'] == k).mean() for k in range(3)])))
