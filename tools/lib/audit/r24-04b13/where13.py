# Where the doubles (or hits) of a launch band come from, on MLB's balls: by direction and by where the ball lands, ours beside MLB's, and when and where ours is picked up.   SCR=.. python3 where13.py FILE LOW HIGH
from lib13 import *
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); M = pd.read_pickle(S + '/mlb.pkl'); d = toss(f); m = M.iloc[d.i]; d['mk'] = m.events.map(EV).fillna(0).astype(int).values; d = d[(d.la >= a) & (d.la < b) & (d.k != 4) & (d.mk != 4)]
def tab(t, key, B):
    c = cuts(key, B); print('%-24s %6s | %5s %5s | %5s %5s | %6s %6s %6s' % (t, 'share', 'MLB h', 'ours', 'MLB2B', 'ours', 'pickup', 'feet', 'land'))
    for i in range(len(B) - 1):
        q = d[c == i]
        if len(q) > 60: h = q[q.k.between(1, 3) & (q.r > 0)]; print('%8g to %-12g %6.1f | %5.0f %5.0f | %5.0f %5.0f | %6.2f %6.0f %6.0f' % (B[i], B[i + 1], 100 * len(q) / len(d), 1000 * q.mk.between(1, 3).mean(), 1000 * q.k.between(1, 3).mean(), 1000 * (q.mk == 2).mean(), 1000 * (q.k == 2).mean(), h.t0.mean(), h.r.mean(), h.land.mean()))
tab('direction, 0 center', d.sp, [-45, -40, -35, -30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45]); tab('lands, ft', d.land, [0, 50, 100, 150, 175, 200, 225, 250, 275, 300, 330, 360, 400]); tab('exit speed', d.ev, [0, 60, 70, 80, 85, 90, 95, 100, 105, 110, 130]); tab('seconds to spare in the air', d.am, [-10, -8, -.4, -.2, 0, .2, .4, 9])
