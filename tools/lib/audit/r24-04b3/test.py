# The tests of the tools, before any result.   python3 test.py PACK.npz PIT_DIR ARM ...
# a: a side's own counts through the chain give its own walks, strikeouts, first-pitch strikes and wOBA. b: so do its fitted tables on its own pitches. c (MLB): what setting bunts and automatic calls aside costs.
from lib3 import *; from concurrent.futures import ProcessPoolExecutor
np.set_printoptions(precision=2, suppress=True, floatmode='fixed'); pk, pit, arms = sys.argv[1], sys.argv[2], sys.argv[3:]
def job(a):
    n, y = a; d = mlb(pk, y, False) if y else engine([f'{pit}/{n}-{s}.pit' for s in range(104, 110) if os.path.exists(f'{pit}/{n}-{s}.pit')]); r = real(d); c, v = chain(*tally(d), each=True); o = [f"{n:12s} {len(d['c'])} pitches. Walks %, strikeouts %, first-pitch strikes %, wOBA x 1000: real {r}", f"    a. its own counts through the chain: {c - r}   largest miss on wOBA after a count {np.abs(v - after(d)).max():.1f} (thousandths)"]
    if y: d = {k: x[d['plain']] for k, x in d.items()}; c2 = chain(*tally(d)); o.append(f"    c. without bunts, pitchouts, automatic calls, unknown places: {c2 - c}")
    else: c2 = c
    w = Swap({'x': (cells(d), tables(d))}); o.append(f"    b. its tables on its own pitches, less its own counts: {w.go(one('x')) - c2}   cells {len(w.x['x'][0][2])}"); return '\n'.join(o)
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as p:
        for x in p.map(job, [('MLB 2021-25', range(2021, 2026)), ('MLB 2024-25', (2024, 2025)), ('MLB 2025', (2025,))] + [(a, None) for a in arms]): print(x, flush=True)
