# Lever P2: the bat comes up as it goes out front, so a high ball met deep and a low ball met out front are the glancing ones. Only that part (the cross term of the angle off the bat's path, squared) is added to P3's losses.   cross.py ARM:SEED OUT.json heightLA
import sys; from arith4 import *
PX, PY = [14., 20, 24, 28, 32, 36, 40, 47], [-3.7, 1.1, 4.5, 7.7, 10.6, 13.0, 15.3, 18.1]; pl = np.interp(D['dep'], PX, PY) - 9.3
def ev_of(p, inch=.15): c, p0, per, lvl = p; x = (np.clip(LA, -45, 60) - p0) / 45; y = pl / 45; k = np.clip(1 + c * (2 * x * y - y * y), .6, 1.25); return np.maximum(20, (own(D, per, inch=inch)[0] - D['nev']) * lvl * k + D['nev'])
def res(p): ev = ev_of(p); c, n, _ = cells(D, ev, LA); g = (c - MC) * ((n > 80) & OK); g = g - (g * W ** 2).sum(); return np.r_[g * W, 3 * (ev.mean() - D['ev'].mean() - .6), 100 * (p[2] - .003)]
p = least_squares(res, [.3, 8, .003, 1], bounds=([0, -20, 0, .9], [3, 30, .01, 1.1]), diff_step=.01).x; print('\ncross %.3f about %.1f degrees, bat %.4f faster an inch, level %.4f' % tuple(p))
for sh, l in ((0, 1), (1, 1)): arith2.play = lambda d, **k: (ev_of([*p[:3], p[3] * l]), LA + sh); tell('P3 with it, launch %+d' % sh, {}); print('  flies 100+ by depth', fl(D, ev_of(p), LA))
c, n, _ = cells(D, ev_of(p), LA); print('cells less MLB (rows: depth; under 0, to 10, 25, 50, over)'); print((c - MC).reshape(8, 5).round(1)); c, n, _ = cells(D, own(D, .003, inch=.15)[0], LA); print('P3\'s'); print((c - MC).reshape(8, 5).round(1))
