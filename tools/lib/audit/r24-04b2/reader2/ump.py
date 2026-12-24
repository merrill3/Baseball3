# Question 5(b), the other half of step 4b3: how far MLB's umpires move the edge by count, feet, on taken pitches near it (2024-25); then a scratch copy whose umpire does the same.   python3 -I ump.py MLB.pkl COPY OUT_COPY
import sys, os, shutil; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
P, C, O = sys.argv[1:4]; d = mlb(P, (2024, 2025)); m = ~d['sw'] & ~d['hb'] & (abs(d['edge']) < .6); x, y, c = d['edge'][m], d['cs'][m] * 1., d['c'][m]
def fit(x, y):                                                     # logistic: chance = 1 / (1 + exp((edge - e0) / w))
    b = np.array([0., -8.])
    for _ in range(25): p = 1 / (1 + np.exp(-(b[0] + b[1] * x))); g = np.array([(y - p).sum(), ((y - p) * x).sum()]); w = p * (1 - p); H = np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]]); b = b + np.linalg.solve(H, g)
    return -b[0] / b[1], -1 / b[1]
F = [fit(x[c == i], y[c == i]) for i in range(12)]; n = np.bincount(c, minlength=12); mean = float((n * [f[0] for f in F]).sum() / n.sum()); s = [round(float(f[0]) - mean, 3) for f in F]
print('where half are called strikes, inches off the recorded edge (+ = wider), by count:', ' '.join(f'{CNT[i]} {12*F[i][0]:+.1f}' for i in range(12)), '| all', round(12 * mean, 2), '| width', round(float(np.mean([f[1] for f in F])), 3))
shutil.copytree(C, O); p = O + '/js/core/pitch.js'; j = open(p).read(); a = 'const d = B3.data.zoneEdge(pitch.x, pitch.z) - frame;'; assert j.count(a) == 1
open(p, 'w').write(j.replace(a, f'const d = B3.data.zoneEdge(pitch.x, pitch.z) - frame - {s}[g.balls * 3 + Math.min(g.strikes, 2)];')); print('the shift put in, feet:', s)
