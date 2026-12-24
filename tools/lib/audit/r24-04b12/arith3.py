# The simplest build of the lever: no depth loss at all (or a small rise with depth), launch angle by depth, height and type fitted straight to MLB's cells, then the level.   arith3.py ARM:SEED[,SEED] OUT.json [today's heightLA]
import json; sys_argv = __import__('sys').argv; OUT, H0 = sys_argv[2], float(sys_argv[3]); from arith2 import *
KN = np.array([10., 18, 24, 30, 36, 42, 52]); hat = lambda x: np.column_stack([np.interp(x, KN, np.eye(7)[k]) for k in range(7)])
HB = np.linspace(-1.2, 1.2, 9)
def cellx(d): return d['t'] * 1000 + (np.digitize(d['h'], HB)) * 10 + np.digitize(d['dep'], DE[1:-1])
CD, CM_ = cellx(D), cellx(M); u = np.unique(np.r_[CD, CM_]); iD, iM = np.searchsorted(u, CD), np.searchsorted(u, CM_); nD, nM = np.bincount(iD, minlength=len(u)), np.bincount(iM, minlength=len(u)); ok = (nD > 40) & (nM > 100); mean = lambda i, v, n: np.bincount(i, v, minlength=len(u)) / np.maximum(n, 1)
rest = D['la'] - np.interp(D['dep'], *LAT) - H0 * D['h']; B_ = np.column_stack([hat(D['dep']), D['h'], np.eye(8)[D['t']]]); Bc = np.column_stack([mean(iD, B_[:, k], nD) for k in range(16)]); y = mean(iM, M['la'], nM) - mean(iD, rest, nD); Wc = np.sqrt(np.where(ok, nM, 0)); q = np.linalg.lstsq(np.vstack([Bc * Wc[:, None], 1e3 * np.r_[np.ones(7), np.zeros(9)][None]]), np.r_[y * Wc, 0], rcond=None)[0]; e0 = (mean(iD, D['la'], nD) - mean(iM, M['la'], nM)); e1 = Bc @ q - y; g_ = lambda e: abs(e[ok]) @ nM[ok] / nM[ok].sum()
print('\nlaunch angle by type, height and depth, off MLB: %.2f degrees as played, %.2f with the numbers fitted: by depth (at %s) %s; height %.1f a foot; by type (less today\'s lift) %s' % (g_(e0), g_(e1), KN.astype(int), q[:7].round(1), q[7], ' '.join('%+.1f' % x for x in q[8:])))
LA = np.clip(rest + B_ @ q, -80, 89)
import arith2; base = play
def newplay(d, shift=0, **kw): ev, _ = base(d, **kw); return ev, np.clip(LA + shift, -80, 89)
arith2.play = newplay
fl = lambda d, ev, la: ' '.join('%.1f' % (100 * (ev[z] >= 100).mean()) for z in [(la >= 25) & (la < 50) & (d['dep'] >= a) & (d['dep'] < b) for a, b in ((-20, 24), (24, 28), (28, 32), (32, 38), (38, 90))])
print('fly balls (25 to 50) hit 100+, % by depth (to 24, 28, 32, 38, more): MLB', fl(M, M['ev'], M['la']), '; as played', fl(D, D['ev'], D['la']))
def go(n, **kw): tell(n, kw); print('  flies 100+ by depth', fl(D, *newplay(D, **kw)))
one = np.ones(7); up = 1 + .004 * (np.clip(AT, 20, 38) - 30); go('no depth loss, off centre as today', dep=one); go('no depth loss, 30 % in inches', dep=one, inch=.3); go('no depth loss, faster out front (0.4 % an inch), 30 % in inches', dep=up, inch=.3); go('the same, no timing loss', dep=up, inch=.3, time=0); go('no depth loss, 30 % in inches, level +1.5 %', dep=one, inch=.3, lvl=1.015); go('the same, launch 1 up', dep=one, inch=.3, lvl=1.015, shift=1)
json.dump(dict(q=q.tolist(), at=KN.tolist()), open(OUT, 'w'))
