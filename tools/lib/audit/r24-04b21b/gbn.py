# Hits on grounders, where a setting's change comes from: speed and angle of grounders, by type, against the base's own.   SCR=.. python3 gbn.py TAG
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); tag = sys.argv[1]; sys.argv = ['aimn.py', os.environ['SCR'] + '/f1.json', '-']
from aimn import *
d, pr, _ = load(tag); t = d['t']
for nm, q in [('base', d)] + list(d['sets'].items())[:3]:
    b = (q['res'] == 2) & np.isfinite(q['la']); tb, ev, la = t[b], q['ev'][b], q['la'][b]; P = pr[cell(ev, la, q['sp'][b])].sum(1); g = la < 10
    print(nm, 'grounders %.1f%% of balls, mph %.1f, hits %.4f; share by angle (under -40, -40 to -20, -20 to 0, 0 to 10)' % (100 * g.mean(), ev[g].mean(), P[g].mean()), [round(100 * float(((la[g] >= x) & (la[g] < y)).mean()), 1) for x, y in ((-99, -40), (-40, -20), (-20, 0), (0, 10))], 'mph there', [round(float(ev[g & (la >= x) & (la < y)].mean()), 1) for x, y in ((-99, -40), (-40, -20), (-20, 0), (0, 10))])
    print('   by type: hits', ' '.join('%s %.3f' % (T[i], P[g & (tb == i)].mean()) for i in range(8)), ' mph', ' '.join('%.1f' % ev[g & (tb == i)].mean() for i in range(8)))
