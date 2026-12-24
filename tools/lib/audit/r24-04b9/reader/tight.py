# The tight lines, engine against today's on the same seeds, seeds the point was chosen on (104-115) apart from the others.   python3 tight.py DIR
import json, sys, statistics as st, random
T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']; M = [34.21, 57.03, 40.24, 43.49, 35.6, 47.47, 51.18, 54.85]
def one(a, s): n, l, w = json.load(open(f'{sys.argv[1]}/{a}-{s}.s8.json'))['k']; t = json.load(open(f'{sys.argv[1]}/{a}-{s}.json'))['types']; return [100 * l / n, 100 * (l + w) / n] + [t[k]['ground'] for k in T]
print('%-34s %8s %18s %20s %s' % ('', 'seasons', 'looking', 'all strikeouts', 'ground balls FF, SI, FC, SL, ST, CU, CH, FS (se of FF)'))
for n, a, b, r in (('point, seeds it was chosen on', 'b4', 'today', range(104, 116)), ('point, the read', 'jbuild', 'jhead', range(329, 353)), ('mend c, seeds of the choice', 'mc', 'today', range(104, 112)), ('mend c, new seeds', 'mc', 'today', range(116, 128)), ('mend a, all', 'ma', 'today', range(104, 120))):
    D = [[x - y for x, y in zip(one(a, s), one(b, s))] for s in r]; m = [st.mean(c) for c in zip(*D)]; e = [st.stdev(c) / len(D) ** .5 for c in zip(*D)]; print('%-34s %8d %+9.3f (%.3f) %+10.3f (%.3f)   ' % (n, len(D), m[0], e[0], m[1], e[1]) + ' '.join('%+.2f' % v for v in m[2:]) + ' (%.2f)' % e[2])
