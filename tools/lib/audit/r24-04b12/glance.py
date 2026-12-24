# Lever P: what costs speed is the ball leaving away from the bat's path, all of it (also the part our launch noise makes for free), with no loss by depth. Fitted to MLB's exit speed by depth and angle, and nothing by type.   glance.py ARM:SEED[,SEED] OUT.json heightLA
import sys; from arith3 import *
PX, PY = [14., 20, 24, 28, 32, 36, 40, 47], [-3.7, 1.1, 4.5, 7.7, 10.6, 13.0, 15.3, 18.1]; pl = np.interp(D['dep'], PX, PY)
def ev_of(p, inch=0): c, pw, loss, p0, lvl, out_ = p; k = 1 - np.minimum(.6, c * np.abs((LA - pl - p0) / 45) ** pw); return np.maximum(20, (base(D, dep=np.ones(7), loss=loss, inch=inch)[0] - D['nev']) * lvl * k * (1 + out_ * (np.clip(D['dep'], 14, 38) - 30)) + D['nev'])
def res(p, inch=0, m=None): ev = ev_of(p, inch); c, n, _ = cells(D, ev, LA); g = (c - MC) * ((n > 80) & OK); g = g - (g * W ** 2).sum(); return np.r_[g * W, 3 * (ev.mean() - m)]
for inch in (0, .3, 1):
    p = least_squares(lambda p: res(p, inch, D['ev'].mean() + .8), [.12, 1.5, .25, 3, 1, .001], bounds=([0, .7, 0, -15, .8, -.01], [.6, 3, .6, 15, 1.3, .02]), diff_step=.01).x; print('\nglance %.3f x (angle off the bat\'s path / 45)^%.2f, offLoss %.3f, path + %.1f, level %.3f, bat faster out front %.4f an inch; share in inches %.1f' % (*p, inch)); arith2.play = lambda d, **k: (ev_of(p, inch), LA); tell('P', {}); print('  flies 100+ by depth', fl(D, ev_of(p, inch), LA))
