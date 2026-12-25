# The flies at 30 to 50 degrees: share and hits (no homers) by exit speed, and by direction, MLB, MLB's balls through the arm's field (a toss), and the arm's own seasons.   SCR=.. python3 highfly.py ARM SEEDS TOSS.bip
from lib13 import *; A, SD, TS = sys.argv[1:4]; M = mlb('mlb'); X = pd.concat([bip(f'{S}/pit/{A}-{s}.bip') for s in SD.split(',')]); a = toss(TS); M['q'] = np.where(M.L > 0, M.sp, -M.sp); D = [('MLB', M), ('MLB balls, our field', a), ('ours', X)]
E = [0, 60, 68, 72, 76, 80, 84, 88, 95, 130]; print('by exit speed: ' + ' '.join('%9s' % ('%d-%d' % z) for z in zip(E, E[1:])))
for n, d in D:
    f = d[(d.la > 30) & (d.la <= 50)]; c = cuts(f.ev, E); h = np.isin(f.k, (1, 2, 3)); N = np.bincount(c, minlength=9); print('%-22s' % n + ' '.join('%4.1f:%4.0f' % (100 * N[i] / len(d), 1000 * h[c == i].mean()) for i in range(9)) + '   all %.0f, hits in 1,000 balls %.2f' % (1000 * h.mean(), 1000 * h.sum() / len(d)))
W = [-45, -30, -15, 0, 15, 30, 45.01]; print('by direction (as recorded), balls of 68 to 95 mph: share within, hits')
for n, d in D:
    f = d[(d.la > 30) & (d.la <= 50) & (d.ev >= 68) & (d.ev < 95)]; s = f.sp.clip(-45, 45); c = cuts(s, W); h = np.isin(f.k, (1, 2, 3)); print('%-22s' % n + ' '.join('%5.1f:%4.0f' % (100 * (c == i).mean(), 1000 * h[c == i].mean()) for i in range(6)))
