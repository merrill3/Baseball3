# The build's form: no loss by depth; the bat is a little faster the farther out front it meets the ball, measured from where that type is usually met (MLB: +0.3 mph an inch inside a type, and no difference between types).   arith4.py ARM:SEED OUT.json heightLA PER_INCH INCH LEVEL SHIFT  [more fours ..]
import sys; from arith3 import *
OWN = np.array([D['dep'][D['t'] == t].mean() for t in range(8)]); print('\n\nBUILD FORM; usual depth by type', OWN.round(1)); b0 = base
def own(d, per=.004, **kw): ev, la = b0(d, dep=np.ones(7), **kw); return np.maximum(20, (ev - d['nev']) * (1 + per * np.clip(d['dep'] - OWN[d['t']], -14, 8)) + d['nev']), la
v = [float(x) for x in sys.argv[4:]]
for per, inch, lvl, sh in zip(v[::4], v[1::4], v[2::4], v[3::4]): arith2.play = lambda d, **k: (own(d, per, inch=inch, lvl=lvl)[0], np.clip(LA + sh, -80, 89)); tell(f'faster {per} an inch, {inch} in inches, level {lvl}, launch {sh:+}', {}); print('  flies 100+ by depth', fl(D, own(D, per, inch=inch, lvl=lvl)[0], np.clip(LA + sh, -80, 89)))
