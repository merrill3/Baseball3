# Question 5: swings on the first pitch and by count, and whiffs by place: seasons beside MLB 2024-25 (and 2025-26).   python3 missed.py PIT_DIR PACK.npz ARM ...  (seasons 104 to 109)
import sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); from lib import *
P, M = sys.argv[1], mlb(sys.argv[2], (2024, 2025)); arms = sys.argv[3:]; e = lambda d: np.maximum(d['a'], d['bb_'])
def arm(a):
    fs = [f'{P}/{a}-{s}.pit' for s in range(104, 110) if os.path.exists(f'{P}/{a}-{s}.pit')]; d = pit(fs); d['wh'] = np.concatenate([(np.fromfile(f, DT)['f'] & 2) > 0 for f in fs]); return d
A = {a: arm(a) for a in arms} | {'MLB': M}
print('swings %, by count: all | in the zone | off it'); print(' ' * 8 + ''.join(f'{c:>18s}' for c in CNT))
for n, d in A.items(): z = e(d) <= 0; print(f'{n:8s}' + ''.join(f"{100 * d['sw'][m].mean():7.1f}{100 * d['sw'][m & z].mean():6.1f}{100 * d['sw'][m & ~z].mean():5.1f}" for i in range(12) for m in [d['c'] == i]))
print('whiffs a swing, %, within 0.3 ft: off two edges, off one, just inside a corner; off two edges 0.3 to 0.8 ft, off one 0.3 to 0.8 ft | by type off two less off one')
for n, d in A.items():
    G = regions(d); two = (d['a'] > 0) & (d['bb_'] > 0); f = lambda m: 100 * d['wh'][m & d['sw']].sum() / max(1, (m & d['sw']).sum()); r = [f(G['off2']), f(G['off1']), f(G['inc']), f(two & (e(d) > .3) & (e(d) <= .8)), f(~two & (e(d) > .3) & (e(d) <= .8))]
    print(f'{n:8s}' + ' '.join(f'{x:6.1f}' for x in r) + ' | ' + ' '.join(f"{T[t]} {f(G['off2'] & (d['t'] == t)) - f(G['off1'] & (d['t'] == t)):+.0f}" for t in range(8)))
print('share of swings just off two edges, %:', ' '.join(f"{n} {100 * (regions(d)['off2'] & d['sw']).sum() / d['sw'].sum():.2f}" for n, d in A.items()), '; off two edges, any distance:', ' '.join(f"{n} {100 * ((d['a'] > 0) & (d['bb_'] > 0) & d['sw']).sum() / d['sw'].sum():.2f}" for n, d in A.items()))
