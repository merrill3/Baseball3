# Question 2: why a real swing table gives fewer strikeouts than the swap: whiffs a swing at like places, before and after.   python3 whiffmech.py MLB_DIR PIT_DIR ARM ...
import sys; from lib5 import *
M = mlb(sys.argv[1], (2024, 2025))
for a in sys.argv[3:]:
    d = engine(sys.argv[2], a); sw = d['sw']; q = like(M, d, lambda x: x['miss'], M['sw'], sw); c = d['c'][sw]; g = 100 * (np.bincount(c, d['miss'][sw], 12) - np.bincount(c, q, 12)) / np.bincount(c, minlength=12); r = 100 * np.bincount(c, d['miss'][sw], 12) / np.bincount(c, minlength=12); T = totals(d); p = d['last'].sum()
    print(f'{a:6s} whiffs {100 * d["miss"][sw].mean():.2f}, MLB at the same places {100 * q.mean():.2f}; less MLB by count ' + ' '.join(f'{x:+.1f}' for x in g) + f' | swings a batter {sw.sum() / p:.3f}, with two strikes: swings {100 * sw[d["s"] == 2].mean():.1f} %, whiffs {rate(d["miss"], sw & (d["s"] == 2)):.2f}; strikeouts looking {rate(d["o"] == 1, d["last"] & (d["end"] == 2)):.1f} %, MLB {rate(M["o"] == 1, M["last"] & (M["end"] == 2)):.1f}')
