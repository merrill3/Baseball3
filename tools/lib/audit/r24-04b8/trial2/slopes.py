# What 1 % less reach does to contact: the first trial's six rounds and this trial's, each less today on the same seeds, regressed on the change of reach (log, %).   python3 slopes.py [ARMS of this trial]
import json, os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); T = ['FF','SI','FC','SL','ST','CU','CH','FS']; R0 = dict(FF=1.0504, SI=1.3196, FC=1.1059, SL=.9861, ST=1.1009, CU=1.0395, CH=1.0593, FS=.9949); rows = []
def add(name, d, arm, seeds, pt):
    a, b = [[json.load(open(f'{dd}/{n}-{s}.json')) for s in seeds] for dd, n in ((d, arm), (H + '/out/seasons', 'today'))]; L = json.load(open(pt)); x = np.array([100 * np.log(L[f'TYPE.{t}.reach'] / R0[t]) for t in T]); m = lambda f: np.mean([f(j) - f(k) for j, k in zip(a, b)]); use = np.mean([[k['types'][t]['bip'] for t in T] for k in b], 0); use = use / use.sum()
    rows.append((name, len(seeds), x, float(x @ use), m(lambda j: j['line']['babip']), m(lambda j: j['line']['league.runs']), [m(lambda j: j['types'][t]['rv100']) for t in T], [m(lambda j: j['types'][t]['whiff']) for t in T]))
for k in range(1, 7): add(f'old r{k}', H + '/../out/seasons', f'r{k}', range(104, 110), f'{H}/../out/points/r{k}.json')
for a in sys.argv[1:]: add(a, H + '/out/seasons', a, range(104, 116), f'{H}/out/points/{a}.json')
for r in rows: print(f'{r[0]:7s} reach {r[3]:+5.1f} %  BABIP {r[4]:+.4f}  runs {r[5]:+.3f} | run value', ' '.join('%s %+.2f (%+.1f%%)' % x for x in zip(T, r[6], r[2])))
w = np.sqrt([r[1] for r in rows]); X = np.array([[1, r[3]] for r in rows]); fit = lambda X, y: np.linalg.lstsq(X * w[:, None], np.array(y) * w, rcond=None)[0]
print('BABIP: with no change %+.4f, a 1 %% of reach %+.5f' % tuple(fit(X, [r[4] for r in rows]))); print('runs:  %+.3f, %+.4f' % tuple(fit(X, [r[5] for r in rows])))
for i, t in enumerate(T): print(t, 'run value %+.3f, a 1 %% of its reach %+.4f' % tuple(fit(np.array([[1, r[2][i]] for r in rows]), [r[6][i] for r in rows])))
