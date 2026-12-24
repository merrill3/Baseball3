# The run values' miss from MLB with the pitches in the zone and off it apart, so that two faults can't cancel (weights: the use of each type).   SCR=SCRATCH python3 halves.py       reads out/p4-rv.txt; use from seed 305
import re; from com import *
L = {l[:9].strip(): [tuple(map(float, x)) for x in re.findall(r'([+-]\d\.\d\d)/([+-]\d\.\d\d)/([+-]\d\.\d\d)', l)] for l in open(H + '/out/p4-rv.txt') if '/' in l}; n = np.bincount(eng('point', [305])['t'], minlength=8); n = n / n.sum()
for k in ('all', 'on it', 'off it'): v = np.array(L[k]); print(f'{k:7s} average miss: today %.3f, the point %.3f' % tuple((n * abs(v[:, j] - v[:, 0])).sum() for j in (1, 2)), ' four-seamers less MLB: today %+.2f, point %+.2f' % (v[0, 1] - v[0, 0], v[0, 2] - v[0, 0]))
