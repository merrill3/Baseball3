# The umpire's zone with round corners: radius 0.5 ft, and the edge and blur that go with it (feet), from MLB's taken pitches.   python3 -I umpfit.py MLB.pkl
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from com import *
def dist(d, r): a = abs(d['px']) - W; b = np.where(abs(d['v']) > 1, abs(d['v']) - 1, (abs(d['v']) - 1) * .95); return np.where((a > -r) & (b > -r), np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0)) - r, np.maximum(a, b))
def fit(x, y):
    b = np.array([0., -8.])
    for _ in range(25): p = 1 / (1 + np.exp(-(b[0] + b[1] * x))); w = p * (1 - p); b = b + np.linalg.solve(np.array([[w.sum(), (w * x).sum()], [(w * x).sum(), (w * x * x).sum()]]), np.array([(y - p).sum(), ((y - p) * x).sum()]))
    return -b[0] / b[1], -1 / b[1]
D = mlb(sys.argv[1], range(2021, 2027))
for lab, yr in (('2024-25', (2024, 2025)), ('2021-23', (2021, 2022, 2023)), ('2021-25', range(2021, 2026)), ('2026', (2026,))):
    m = ~D['sw'] & ~D['hb'] & (abs(D['edge']) < .7) & np.isin(D['y'], yr); d = {k: D[k][m] for k in ('px', 'v')}; y = D['cs'][m] * 1.; print(lab, ' '.join(f"radius {r}: edge {fit(dist(d, r), y)[0]:+.3f}, blur {fit(dist(d, r), y)[1]:.3f};" for r in (0, .4, .5, .6)))
