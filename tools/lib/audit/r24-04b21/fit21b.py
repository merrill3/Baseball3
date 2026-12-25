# The same arithmetic with the bat's middle its own line for each type: how steep each must be, and what the width does then.   SCR=.. python3 fit21b.py MODE [OUT.json]   MODE: line (a middle and a slope by type, one width rule fast, one slow), width (that, and the low edge by type), start slope from argv
import fit21 as f, sys, json; from fit21 import *
mode, s0 = sys.argv[1], float(sys.argv[2]); B8 = f.BASE; B8.update(at=[-1.235, -.94, -.94, -.68, -.64, -.27, -.86, -.71], ht=[s0] * 8, low=[-.36] * 8, side=.7); f2 = lambda v: np.array(v)[t] if len(v) == 8 else np.where(F, v[0], v[1])
B0 = {k: v for k, v in B8.items() if k != 'side'}; f.f2 = f2; rows = np.random.default_rng(9).random(len(t)) < 1
f.me = lambda p: f2(p['at']) - f2(p['ht']) * f.h; G = f.loss
ZN = f.d['e'] <= 0; TZ = [(t == i) & z for z in (ZN, ~ZN) for i in range(8)]
def gates(p, r): ms, fo, con = r; return np.array([100 * (ms - f.W0)[m].mean() for m in TZ]), np.array([100 * (fo - con * f.W1)[m].sum() / con[m].sum() for m in TZ])
def loss(p): T1, T2, T3, pm, pf, *r_ = f.tables(p); gm, gf = gates(p, r_); return np.concatenate([.25 * gm, .25 * gf, (T1 * (f.wt + .02 * f.good)).ravel(), .7 * (T2 * (f.wt + .02 * f.good)).ravel(), .6 * np.where(f.ok3, np.nan_to_num(T3), 0).ravel() * f.wt.ravel(), (pm * (f.wp + .03)).ravel(), .4 * (pf * (f.wp + .03)).ravel()])
f.M0 = -.9385 - 1.1792 * f.h - .0374 * (f.d['ivb'] - 8)
names = ['at', 'ht', 'up', 'out', 'inn', 'chase', 'csd', 'sur', 'reach', 'core'] + (['low'] if mode == 'width' else [])
if mode == 'build': names = ['at', 'ht', 'up', 'low', 'inn', 'out', 'chase', 'reach', 'core']   # the calm spread and how far an unread pitch fools stay u1's; only levers that need no new meaning
q = json.loads(json.dumps(B0)); q0 = q
if mode == 'line': q['low'] = [-.36, -.36]; f.BASE['low'] = [-.36, -.36]; names.append('low')
q['up'] = [-.5, -1.4]
if mode == 'build': q['chase'] = [1.] * 8; f.BASE['chase'] = [1.] * 8; q['ht'] = [1.18, 1.4, 1.5, 1.4, 1.3, 1.4, 1., 1.2]; q['low'][0] = -.8
if os.environ.get('START'): q.update(json.load(open(os.environ['START']))); q.pop('none', 0); q['inn'], q['out'] = [np.mean(q['inn'][:3]), np.mean(q['inn'][-1:])] if len(q['inn']) > 2 else q['inn'], q['out']
PW = np.concatenate([np.full(8 if isinstance(q[k], list) and len(q[k]) == 8 else 2 if isinstance(q[k], list) else 1, float(os.environ.get('HOLD', 1)) if k in ('at', 'ht', 'reach') else 1.) for k in names])   # HOLD: how hard the middle, its slope and the reach are held near where they start
x0 = start(names, q); r = least_squares(lambda x: np.concatenate([loss(f.put(names, x)), .1 * PW * (x - x0) / np.maximum(.3, abs(x0))]), x0, diff_step=1e-3, max_nfev=9); q = f.put(names, r.x); f.BASE['none'] = 0; q['none'] = 0
g_ = gates(q, f.tables(q)[5:]); print('the gates by arithmetic: misses by type %.2f, fouls by type %.2f' % (abs(g_[0]).mean(), abs(g_[1]).mean()))
X = show(f'{mode}, started from a slope of {s0}', q)
for lab, Tt in zip(('misses', 'fouls', 'side fouled'), X[:3]): print(f'\nours less MLB, {lab}'); print(' ' * 13 + ' '.join('%11s' % b for b in BN)); [print('%-13s' % NAME[i] + ' '.join('%11.1f' % (Tt[i, k] if good[i, k] else np.nan) for k in range(8))) for i in range(8)]
print('\nby place: misses fast, slow; fouls fast, slow'); [print('  %-22s %+5.1f %+5.1f  | %+5.1f %+5.1f' % (k, X[3][0][i], X[3][1][i], X[4][0][i], X[4][1][i])) for i, k in enumerate(PK)]
if len(sys.argv) > 3: json.dump(q, open(sys.argv[3], 'w'), indent=1)
