# Question 3: the step's own chain on the aim's pitches against the seasons since played there (104 and 105, change from today).   python3 chaincheck.py PIT_DIR
import sys, os, json, subprocess, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]
C = "import sys; sys.path.insert(0, sys.argv[1]); a = sys.argv[3:]; sys.argv = ['x', sys.argv[2], '104,105']; from chain import *\nfor p in a: v = np.array([float(x) for x in p.split(',')]); print(*chain(*rates(v)), *gates(v))"
def r(probe, *p): return np.array([[float(x) for x in l.split()] for l in subprocess.run([sys.executable, '-c', C, H + '/..', D, *p], env={**os.environ, 'PROBE': probe, 'PIT': probe}, text=True, capture_output=True, check=True).stdout.splitlines()])
P = {'aim': '0,0,0,0,1', 'join': '0.422,0.012,0.9,0.118,1.247', 'join2': '0.452,0.018,0.872,0.097,1.048'}; t = r('probe', '0,0,0,0,1')[0]; X = r('probe-aim', *P.values()); f = lambda a: np.mean([[j['line'][k] if k != 'fps' else j['count']['fps'] for k in ('league.bb_pct', 'league.k_pct', 'fps')] for s in (104, 105) for j in [json.load(open(f'{D}/{a}-{s}.json'))]], 0); f0 = f('probe'); np.set_printoptions(precision=2, suppress=True)
for a, x in zip(P, X):
    try: s = f(a if a != 'aim' else 'probe-aim') - f0
    except FileNotFoundError: continue
    print(f'{a:6s} walks, strikeouts, first-pitch strikes: chain', x[:3] - t[:3], ' seasons', s, ' gates by arithmetic', x[3:])
