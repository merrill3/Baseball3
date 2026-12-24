# Question 2: MLB's walks (no intentional ones), first-pitch strikes and strikeouts by year, for a set of years that goes with the umpires'.   python3 -I years.py MLB.npz
import sys, numpy as np
z = np.load(sys.argv[1]); y, ev, b, s, sw, cs, ok, hb = (z[k] for k in ('y','ev','b','s','sw','cs','ok','hb')); tr = z['trunc']
for Y in ([2021],[2022],[2023],[2024],[2025],[2026],[2024,2025],[2025,2026],[2021,2022,2023,2024,2025]):
    m = np.isin(y, Y); e = (ev > 0) & m & ~tr; n = (e & (ev != 2)).sum(); f = m & (b == 0) & (s == 0) & ok; print(('%d' % Y[0] if len(Y) == 1 else f'{Y[0]}-{Y[-1]}').ljust(10), f"walks {100 * (e & (ev == 1)).sum() / n:.2f}  strikeouts {100 * (e & (ev == 3)).sum() / n:.2f}  hit batters {100 * (e & (ev == 4)).sum() / n:.2f}  first-pitch strikes {100 * (sw | cs)[f].mean():.2f}")
